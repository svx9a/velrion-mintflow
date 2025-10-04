# dry_sweep.py  -- sign-only (prints signed raw tx hex), do NOT broadcast
# pip install web3 eth-account
import os, sys
from web3 import Web3
from eth_account import Account

RPC_URL = os.getenv("RPC_URL") or "https://rpc.ankr.com/eth"
PRIVATE_KEY = os.getenv("PRIVATE_KEY")    # REQUIRED locally
RECEIVER = os.getenv("RECEIVER")          # REQUIRED locally
PRIORITY_FEE_GWEI = float(os.getenv("PRIORITY_FEE_GWEI") or "3.0")
MAX_FEE_MULTIPLIER = float(os.getenv("MAX_FEE_MULTIPLIER") or "2.0")

if not PRIVATE_KEY or not RECEIVER:
    print("ERROR: set PRIVATE_KEY and RECEIVER environment variables in this CMD session.")
    sys.exit(1)

priv = PRIVATE_KEY if PRIVATE_KEY.startswith("0x") else "0x"+PRIVATE_KEY
w3 = Web3(Web3.HTTPProvider(RPC_URL))
acct = Account.from_key(priv)
address = acct.address
print("Derived address:", address)

balance = w3.eth.get_balance(address)
nonce = w3.eth.get_transaction_count(address)
print("Balance (wei):", balance)
print("Nonce:", nonce)
if balance == 0:
    print("Nothing to sweep. Exiting.")
    sys.exit(0)

try:
    latest = w3.eth.get_block('latest')
    base_fee = latest.get('baseFeePerGas', None)
    if base_fee is None:
        raise Exception("No baseFee")
    base_fee = int(base_fee)
    priority = int(Web3.to_wei(PRIORITY_FEE_GWEI, 'gwei'))
    max_fee = int(base_fee * MAX_FEE_MULTIPLIER) + priority
    gas_limit = 21000
    gas_cost = gas_limit * max_fee
    value = balance - gas_cost
    if value <= 0:
        print("Not enough to cover gas with EIP-1559. Exiting.")
        sys.exit(1)
    tx = {
        "type": 2,
        "nonce": nonce,
        "to": Web3.to_checksum_address(RECEIVER),
        "value": value,
        "gas": gas_limit,
        "maxFeePerGas": max_fee,
        "maxPriorityFeePerGas": priority,
        "chainId": w3.eth.chain_id
    }
    print("Prepared EIP-1559 tx.")
except Exception as e:
    print("EIP-1559 failed:", e, "Trying legacy fallback.")
    gas_price = w3.eth.gas_price
    gas_limit = 21000
    gas_cost = gas_limit * gas_price
    value = balance - gas_cost
    if value <= 0:
        print("Not enough to cover gas. Exiting.")
        sys.exit(1)
    tx = {
        "nonce": nonce,
        "to": Web3.to_checksum_address(RECEIVER),
        "value": value,
        "gas": gas_limit,
        "gasPrice": gas_price,
        "chainId": w3.eth.chain_id
    }
    print("Prepared legacy tx.")

print("=== DRY-RUN SUMMARY ===")
print("From:", address)
print("To:", RECEIVER)
print("Amount (wei):", value)
print("Estimated gas (wei):", gas_cost)
# SIGN but do not broadcast
signed = Account.sign_transaction(tx, priv)
print("--- SIGNED RAW TX HEX (DO NOT SHARE PRIVATE KEY) ---")
print(signed.rawTransaction.hex())
print("--- END ---")
