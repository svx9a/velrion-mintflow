@echo off
echo 🔍 Searching for wallet data...

echo [Private Key Files] > search_results.txt
dir /s /b "C:\*private key*" >> search_results.txt

echo [Seed Phrase Files] >> search_results.txt
dir /s /b "C:\*seed phrase*" >> search_results.txt

echo [Keystore Files] >> search_results.txt
dir /s /b "C:\*keystore*" >> search_results.txt

echo [wallet.dat Files] >> search_results.txt
dir /s /b "C:\*wallet.dat*" >> search_results.txt

echo [Ethereum-style Addresses] >> search_results.txt
dir /s /b "C:\0x*" >> search_results.txt

echo ✅ Search complete. Results saved to search_results.txt
pause