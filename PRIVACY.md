# GN Wars: What the War Server Knows About You

The GN Wars admins run the online war map at gnwars.net on a rented server. Here is what the mod pack sends to it, what we keep and for how long.

## Your Install and Career

The mod gives your install a random ID, and your career gets another one inside your save. Neither comes from your hardware or your accounts. Together they tell the server which missions are yours, so treat them like a password and never post `ModSaves\PersistentMapClient\generatedSettings.json` or a save file publicly.

## If You Register

`/register` stores your Discord user ID and display name so your missions count for you and you get your faction roles. Other players see your Discord display name on your company card in shared space.

## Your Missions

For each war mission we keep:
- where you fought, for whom and against whom
- the result and the difficulty
- your reputation, company name and allied factions
- your co-op partner, if you had one
- your pack version, and whether the launcher found your install unmodified
- when you started the game

Company names, factions, planets and results are public on the map, the mission feed and the ladder.

## Your IP Address

The server sees your IP address whenever you connect, but never writes it to disk. Log files show a code in its place. Each mission keeps a keyed fingerprint of it, used only for the mission cooldown. Without the server's key the fingerprint can't be turned back into your address, and it's deleted at each new war.

## Shared Space (On by Default)

Players in the same system see your company, ship, commander name, colours, faction and where your ship is heading. Your faction's in-game channel sees when you're online.
- No other install can use the company name you post missions under.
- Chat is held in server memory for up to 72 hours for moderation. It's never written to disk and is lost when the server restarts.
- Hails reach only the player you hail and are never stored.
- The launcher's Players Online figure counts installs in shared space with a career loaded. It's only a number, and nothing about you is kept for it.

## Co-op

Co-op runs through our relay, so your partner never sees your IP address. The relay passes your game traffic along without storing it and logs only daily totals.

The server holds your invite code, company name and mod list for 30 minutes.

After a co-op mission, and whenever you press F10, the mod uploads a filtered game log with errors, warnings, mod loading and co-op lines.
- Your Windows user name and computer name are removed before it's sent, and IP addresses are replaced with codes.
- It can still contain your game folder path and your pilot and company names.
- We keep the newest 200 logs.
- To stop the automatic uploads, set `"UploadLogs": false` in `Mods\CoopMissions\mod.json`.

F10 also gives you a Log Code. If you enter it in `/bug` on our Discord, that log is attached to your bug report post, which other members of the server can read.

## The Launcher

The launcher checks your files on your own PC. All that travels with your missions is whether they matched, plus your pack version.

## What We Don't Collect

We don't collect:
- your real name, e-mail or Steam ID
- your hardware or serial numbers, Windows account or computer name
- passwords, payment details or screenshots
- any file except the game log described above

There are no ads and no analytics, and nothing is sold.

## Discord and GitHub

The GN Wars bot puts these on our Discord server:
- your faction, as a role on your Discord account
- direct messages to you when your faction changes
- your `/bug` reports, with the log for the Log Code you gave, as forum posts other members can read
- any ladder match the two sides report differently, with both company names, what each side reported and where it was fought, so the admins can rule on it

War news on Discord names factions and planets, never players.

We send nothing to GitHub. You download the pack and the launcher from there, so GitHub sees your IP address when you do. Anything you do on Discord or GitHub falls under their own privacy policies.

## How Long

- Your registration stays until you ask us to delete it.
- Mission history is wiped at each new war. The ladder starts over too, but old ladder matches are kept.
- Server log files are kept for at most 30 days.
- Backups roll over within a week for map and player files and within two days for the database.
- The admins keep archive copies of earlier wars until they delete them.

## Who Sees It

The admins see everything. Other players see only the map, the ladder, Discord, shared space and bug report posts. The company we rent the server from stores the data on its machines but doesn't use it.

## Deleting Your Data

DM an admin and ask us to forget you. Within 30 days we remove your registration, Discord ID, display name and install ID.
- Your past missions stay on the war record under an anonymous ID, with the company name you flew them under.
- If you're banned, the ban stays. We keep a keyed fingerprint of your Discord ID and install ID, used only to stop them registering or posting again. Without the server's key it can't be turned back into either ID, and it's deleted if the ban is lifted.
- Copies in backups are gone within a week.

## Connection Security

The mod, the launcher and co-op only connect to the war server over HTTPS.
