@echo off
echo 🔥 GhostFlame Ritual Initiated

start GhostFlame_Map.pdf
node ghost-listener.js
node ghost-listener-public.js
python sweep_eth.py
notepad search_results.txt
notepad walletscan.txt
notepad "New Text Document (6).txt"

echo ✅ Ritual Complete
pause