
// ghost-listener.js
// Watcher script to monitor ghost wallets for any activity

const { ethers } = require("ethers");
const fs = require("fs");

// Load addresses from Ghost Flame Map
const ghostWallets = [
  "0x6e1850C3b61Ef02A4a71DBeDc7A35CE3cCEe863C",
  "0x2B9dD7A6b58462f32d2A59c08690E7F12b8d3822",
  "0xBeE2B4f3Ff69F2DA4f348bCaa029ba221BD4096a",
  // Add more manually or parse from PDF for real case
];

// Use a public RPC provider (no API key required)
const provider = new ethers.providers.JsonRpcProvider("https://rpc.ankr.com/eth");

const logFile = "ghost_flame_log.txt";

// Function to check balance and log activity
async function checkActivity() {
  for (let address of ghostWallets) {
    try {
      const balance = await provider.getBalance(address);
      const ethBalance = parseFloat(ethers.utils.formatEther(balance));
      if (ethBalance === 0) continue;

      const txCount = await provider.getTransactionCount(address);
      const logEntry = `${new Date().toISOString()} - ${address} | ETH: ${ethBalance} | Tx Count: ${txCount}\n`;
      fs.appendFileSync(logFile, logEntry);
      console.log(logEntry);
    } catch (err) {
      console.error(`Error checking ${address}:`, err.message);
    }
  }
}

// Poll every hour
setInterval(checkActivity, 60 * 60 * 1000);
checkActivity();
