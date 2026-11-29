# GTA-VI-Discord-RPC
 
Shows "Playing on PlayStation/Xbox — Grand Theft Auto VI" on your Discord profile, console-style, with no console or game required.
 
![Screenshot](./Screenshot.png)
 
Uses a field most RPC tools don't expose: `platform` (set to `ps5`, draws the console header instead of a generic game card) 
 
Want Xbox instead? Change `"ps5"` to `"xbox"` in `GTARPC.py`.
 
## Setup
 
1. just run `install_requirements.bat`
2. Get your Discord token: DevTools (F12) → Network tab → reload Discord (CTRL + R) → click any `discord.com/api` request → copy the `authorization` header
3. Paste it into `GTARPC.py` in place of `YOUR TOKEN HERE`
4. `python GTARPC.py`
5. Wait for the PC version of the game to drop :')
## Credits
 
- [hieuxyz-rpc 0.0.3](https://pypi.org/project/hieuxyz-rpc/) which is a part of [hieuxyz-rpc](https://github.com/hieuxyz00/hieuxyz_rpc)
## Disclaimer
 
This logs in with a user token, not a bot which IS against Discord ToS, account risk included. Don't share your token, use an alt if you're worried.
