# GN Wars Patch Notes

<!--
How to add a line (the publisher reads this file):
- Each change players will see adds one line under "## Unreleased" in the same commit.
- Group lines by area (### Combat HUD, ### Missions, ### Captain's Quarters, ### Barracks, ### Star Map, ### Co-op, ### Launcher, ### Discord; add an area when needed).
- Start each line with New:, Changed:, Balance: or Fixed:. A fix says plainly what was wrong; a change says what changed and how.
- Dates read month first: March 14, 3025.
- One short line per change, in plain words. No mod or folder names.
- "Mech" never takes an apostrophe. At most one "·" per line.
- Leave out what players never see (builds, logging, clean-up).
Publishing renames "## Unreleased" to "## <version> · <date>" and posts the notes to Discord.
-->

## Unreleased

## 0.5.54 · January 1, 2027

### Player Bases
- New: You can now build Mechs at your base. The Blueprint Shop has a new Mechs section covering 653 Inner Sphere Mechs, each with a Mech Part blueprint and a complete Mech blueprint. Clan Mechs are not included.
- New: To build one, open the Factory tab, buy the blueprint in the Blueprint Shop with your War Account, then press Order under Production. Finished Mechs and Mech Parts go to your Factory Store.
- New: Mech Production Facility, a base upgrade that opens after Advanced Manufacturing. You need it to build complete Mechs, but not Mech Parts.
- New: Mech and Mech Part blueprints need a player rank. Standard Mechs need Master Sergeant or higher. Advanced Mechs, the ones that carry advanced gear, need Captain or higher, and building their Mech Parts needs Advanced Manufacturing.
- New: Blueprint prices from your War Account, and build time per run, by weight class. Standard and Advanced take the same time.
- New: Light: Mech Part 15,000 (Advanced 30,000), 24 hours. Complete Mech 60,000 (Advanced 90,000), 4 days.
- New: Medium: Mech Part 20,000 (Advanced 40,000), 36 hours. Complete Mech 80,000 (Advanced 120,000), 4 days.
- New: Heavy: Mech Part 25,000 (Advanced 50,000), 48 hours. Complete Mech 100,000 (Advanced 150,000), 6 days.
- New: Assault: Mech Part 30,000 (Advanced 60,000), 48 hours. Complete Mech 120,000 (Advanced 180,000), 6 days.
- New: When another player buys a Mech or Mech Part from your Factory Store, 0.1% of the price goes to your War Account.
- Fixed: Using /relink in Discord left your base behind. Your base now moves with you.

### Star Map
- Fixed: The war server could still refuse missions from a save moved to a new PC or a fresh install.

### Combat
- Fixed: C3 and C3i did nothing. Linked units now aim as if they stood where the closest linked unit to the target stands, so long shots lose their range penalty.
- New: C3 Slaves need a working C3 Master on the field, and enemy ECM cuts the link. C3i needs no Master, and ECM cannot cut it.
- Balance: Shut down Mechs can now be seen from 200 m, up from 90 m, and picked up on sensors from 125 m, up from 30 m.

### Mech Bay
- Changed: A Mech's parts now have their own panel under the menu on the left, so you can read the whole loadout.
- Changed: The first repair job now goes to your fastest team instead of always going to Yang.
- Fixed: Repair labels on Mech Bay tiles were cut off, and "Open" showed behind parked Mechs.

### Mech Lab
- Fixed: E-Cooling could be fitted to engine cores too small for it. E-Cooling +1 now needs a 275 core, and each step up needs 25 more, up to 400 for +6. A Mech that breaks this must be refitted before it can deploy.

### Stores
- Changed: Stores no longer sell the C3i Master, because C3i units link to each other without one. Any you own still work. Regular C3 still needs a C3 Master and C3 Slaves.

### Co-op
- Fixed: Your own randomly generated pilots showed Darius's picture in co-op missions.

## 0.5.53 · December 31, 2026

### Star Map
- Fixed: After moving a save to a new PC or a fresh install, the war server refused every mission. Run /relink in Discord once, then play a war mission.

## 0.5.52 · December 31, 2026

### Co-op
- Fixed: A co-op mission could lock up for good when the joining player's game froze for a while. It now waits for the host instead of starting a turn by itself.

## 0.5.51 · December 31, 2026

### Combat HUD
- Changed: The weapon panel shows up to 12 rows at a time. On longer lists the mouse wheel moves one row per notch, or you can drag the new scroll bar.
- Fixed: The weapon panel jumped up and down the screen on Mechs with many weapons.

### Combat
- Fixed: Hatchets, swords, maces, flails, lances, vibroblades, the Beam Saber and the Heat Knife could not be used in melee. Mechs that carry one can now pick the Weapon attack.
- Fixed: The stock Hatchetman HCT-3F and HCT-3X had no hatchet. They now carry one in place of two heat sinks and one ton of ammo.
- Fixed: Fully scanned vehicles could stay labeled "???" on the battlefield.
- Balance: The No Sensors penalty is +3, down from +5. It applies to you and to the enemy.
- Changed: Friendly support lances reach the fight sooner. Until they get close they take near their longest move, and their catch-up speed bonus is 15 points higher.
- Fixed: Enemies and allies shot their own side in the back with lasers, PPCs and guns. They now hold fire or pick another target when a teammate is in the way, as they already did with missiles.

### Co-op
- Fixed: If the host loaded slowly, the joining player could be missing some of the host's Mechs. The joining player now waits up to 5 minutes for the host instead of 1.
- Fixed: Some pilot portraits could come up blank.

### Mech Bay
- Fixed: Arrow IV and Arrow IV Inferno ammo sat under missile ammo. They are now under Artillery ammo with the other Arrow IV types.
- Fixed: AP Gauss and Magshot ammo are now under Gauss ammo.
- Fixed: Vehicle tooltips printed the vehicle's name twice, one over the other.

### Flashpoints
- Fixed: Flashpoints against some story factions, such as Bourbon & BattleMechs, filled the enemy lance with a placeholder Mech. Those lances now use local Mechs of the right weight.

### Discord
- Fixed: After you switched factions, the bot did not always change your Discord role. It now removes the old faction's role and gives you the new one.

## 0.5.50 · December 31, 2026

### Co-op
- Fixed: A co-op mission could lock up with nobody able to act, after a shot destroyed a unit on the guest's game but not on the host's.
- Fixed: Special ammo fired by a co-op guest could do nothing, because each game gave the other player's Mechs random ammo.
- Changed: Both co-op players need this update.

## 0.5.49 · December 31, 2026

### Co-op
- Fixed: A co-op guest could get stuck at the start of a mission, unable to deploy, while the host waited on them. Both players need this update.

## 0.5.48 · December 31, 2026

### Missions
- Fixed: Missions froze for minutes at a time on the turn of an enemy Huitzilopochtli Assault Tank Huey or Harasser Missile Platform Mini-Peggy. Both now take their turns normally.
- Fixed: Once the last defender was down, the game left combat and enemy objective buildings could no longer be targeted. Combat now lasts until those buildings are destroyed. If you leave one standing, you keep moving in combat turns until the mission ends.
- Fixed: Missions with turrets, such as Capture Base, could hang on the loading screen at very high difficulty.
- Balance: Mission difficulty now tops out at 10 skulls, down from 12.5. Contracts you already have above that are lowered to 10 skulls when you launch them.

### Combat
- Fixed: A MechWarrior with 13 Piloting and both Piloting abilities could lock up a mission at the start of a round, so nobody got a turn.

## 0.5.47 · December 28, 2026

### Missions
- Balance: Buildings in objective missions have far less health at higher difficulties. At difficulty 12 and up, a small building drops from 960 to 300, a medium one from 2,010 to 650 and a large one from 2,460 to 800. Buildings in Defend Base missions keep their old health.
- Fixed: Normal missions could draw a one-Mech duel lance as the whole enemy force, or as your employer's lance in a Three-Way Battle. Those lances are now kept for duels.
- Fixed: Since 0.5.46, ComStar and Word of Blake convoys had grown to six vehicles and Clan convoys to five. Convoys are back to their normal size in escort and ambush missions.

### Contracts
- Changed: Contracts are no longer Restricted by your reputation with the employer. You can take any contract on offer, whatever its difficulty.

### Support Lances
- Changed: Friendly support lances now move up beside your lance once enemies are found, about as far from the enemy as you are. They used to stop following at first contact and stay far behind.
- Changed: Slow allies also move faster to catch up. When an allied Mech or vehicle is more than 300 m from its place beside your lance, its move distance is raised until it can cover ground up to 25% faster than your lance. The slower the unit, the bigger the boost, up to 75%. Units that are already that fast get none, and heat and leg damage still slow them down. The boost ends once they catch up.

### Combat
- Balance: Enemy and allied AI units now land critical hits at the same rate as you. They were landing them at one fifth of your rate, so expect to lose more engines, weapons and Mechs once your armor is gone.
- Changed: Enemy and allied AI units no longer fire missiles through their own side. They look for a spot or a target with a clear line, and otherwise hold the missiles and fire everything else.
- Balance: The "No Sensors" penalty no longer shows up at random, for you or the enemy. Without ECM it was about 1 check in 10 and now almost never happens. Heavy ECM still blocks sensors.

### Vision and Sensors
- Balance: Every unit now sees 800 m in daylight, up from 600 m. At dusk, at night and in bad weather vision is still shorter.
- Balance: Vehicle sensors now reach 600 m, up from 225 m and the same as a Mech's. This applies to your vehicles and the enemy's.
- Balance: Turrets now see 800 m at any time of day, before weather. Their sensors reach 500 m, down from 600 m.

### Weapons
- Fixed: Long Tom and Sniper Inferno ammo fired a turn late at a marked spot. It now fires right away at your target, like other artillery ammo, so a direct hit also does the weapon's normal damage.

### Co-op
- Fixed: In co-op, some shots the host called a miss could still do damage on the other player's game, so a Mech could be dead for one player and still fighting for the other. Corrected shots now do the same damage on both.

### Player Bases
- Fixed: A hired DropShip that missed you could keep starting over if you stayed on the move. It now heads for your destination right away, and the timeline shows the days left instead of "Empty".

### War Map
- Balance: The reputation a war contract pays you also adds to the planetary control you win. Up to 45 now counts, up from 30. This rewards hard contracts where you negotiate for reputation instead of C-Bills or salvage: a Capture Base win that pays 45 reputation, at 0 support, now earns 28 control, up from 21. Each point above 30 also earns 10 more war currency. Contracts that pay 30 or less are unchanged.

### Provisions
- Changed: Provisions stock now varies by world and month. Trade Hubs carry about 50% more and capitals 20% to 30% more. Worlds where a supply is scarce stock about twice as much of it as before.
- New: Trade Hubs and capitals also sell large crates at 10% off: Water (50,000 L), Spare Parts (25 t) and Medical Supplies (25 crates).
- New: -10 and +10 buttons for buying and selling provisions.

### Mech Bay
- Fixed: Scrapping Mech parts in Storage sent the list back to the top each time. It now stays where you were.

## 0.5.46 · December 27, 2026

### Support Lances
- New: A support lance is an extra lance that joins a mission. The game rolls for an allied one and an enemy one separately, so you can get either, both or neither. The chance depends on the mission's difficulty, where each half skull is 1 (5 skulls is 10). Duels never get one.
- New: Allied support lances can now join you, one at most. Chance by difficulty: 10% at 1 to 3, 15% at 4 and 5, 20% at 6 and 7, 25% at 8 and 9, 30% at 10 and 11, 35% at 12 and 13, 40% at 14 and 15, 45% at 16 and 17, 50% at 18 and 19, and 55% at 20.
- Balance: Enemy support lances now build up with difficulty. None at 1 and 2, then 10% at 3 and 5% more each level: 25% at 6, 45% at 10, up to 65% at 14 and 15. After that it's 70% at 16 and 17, 75% at 18 and 19, and 80% at 20.
- Balance: A second enemy support lance can only appear from difficulty 15. It rolls after the first one arrives, at the same chance, so you'll meet two in about 42% of missions at difficulty 15 and 64% at 20.

### Missions
- New: Clans now fight in Stars of 5, and ComStar and Word of Blake in Level IIs of 6, instead of lances of 4. It applies from difficulty 3, to enemies and allies alike. To make up for the extra numbers the units tend to be lighter, so the whole force weighs about the same as a normal lance.
- Fixed: Missions around difficulty 10 could draw assault lances meant for difficulty 11 to 20. Those mixed Mech and vehicle lances now appear at the difficulty they were built for.
- Fixed: Most convoys at difficulty 10 were heavy combat vehicles meant for difficulty 11 and up. Difficulty 10 convoys are now trucks and APCs.

### Weapons
- Changed: LRM FASCAM volleys now lay mines around a target they hit. Before, only missiles that missed and struck the ground laid any. Enemy FASCAM works the same way.
- Balance: Augmented FASCAM mines now deal 8 stability damage each, down from 15. One move can set off several, and that alone could knock a Mech down. Their damage hasn't changed.
- Fixed: The PPC Capacitor did nothing. Fitted in the same location as a PPC, it now gives that PPC a Capacitor mode: +25 damage and +25 heat per shot, with a 15% chance to jam. Snub-Nose PPCs gain +15 damage instead.

### Mech Bay
- Fixed: Mechs couldn't be moved between Mech Bay slots or bays once a company had an extra hangar. They drag as they should again.
- Fixed: Vehicle parts could show at the bottom of the Mechs list in Storage and be missing from the Vehicles list. Each list now shows only its own units and parts. Nothing was lost.

### Barracks
- Fixed: The Barracks was slow to open and redrew the whole list each time you clicked a pilot. It opens faster, a pilot's panel opens right away, and a double click no longer closes it again.
- Fixed: Skill names and labels in the Barracks could be cut off. They now show in full.

### Star Map
- Fixed: Some worlds looked active with nobody there. A large star center now only means a player or war company is on the world, and it clears once they fight the war somewhere else. An open star map also brings itself up to date about every 10 minutes.
- Fixed: Searching the star map, for Trade Hub for example, left disputed worlds, contested worlds and worlds with companies lit when they didn't match. Now only matching worlds stay lit.
- Fixed: Empty worlds captured during the war, Aquileia among them, still counted as Uninhabited, so they had no store or Provisions. A world now counts as inhabited once a faction takes it.

### Provisions
- Fixed: One injured pilot could drop Medical Supplies from about 100 days left to about 8. The count assumed treatment would never end; it now stops when each pilot recovers. No supplies were lost.

### Store
- Fixed: Stores sold flamer ammo boxes that no weapon can use, since flamers carry their own ammo. They're gone from every store. Boxes you already own stay in your inventory.
- Fixed: Clan stores could sell the Woodsman WDM-FB, a placeholder Mech that was never meant to be sold. It and its parts are no longer sold.

### Flashpoints
- Fixed: Flashpoints against a story-only enemy, such as the Baumann Group in Of Unknown Origin II, could field a placeholder Mech like the Woodsman WDM-FB. Those slots now use local forces instead.

### Player Ranks
- New: Registered players now earn a rank by fighting in the war. It belongs to your Discord account and covers this war only: it never drops while the war lasts, and everyone starts again at the next one. Everything you've done this war already counts.
- New: Service is the points total behind your rank. A war victory earns 3, plus 1 at difficulty 10 or higher. Winning the mission that captures a world earns 15 more. Every 4 enemy Mechs your company destroys in a mission earns 1, up to 2 a mission. Winning a contract that doesn't count toward the war earns 1, and only your first 5 of those each day count. Duels earn nothing.
- New: Up to Sergeant you only need Service. From Master Sergeant up, a rank also needs the milestones listed below. You climb one rank at a time, and you need everything on a rank's line to reach it.
- New: Your company card shows your rank, what the next one needs and how far along you are. Mission reports tell you when you're promoted or earn a commendation.
- New: Your Discord role follows your rank. Use /rank to see your progress. A daily report lists promotions and commendations.

### Rank Requirements
- New: Everyone starts as Recruit. Private needs 20 Service, Corporal 50 and Sergeant 90.
- New: Master Sergeant needs 140 Service, 10 war victories, 3 worlds fought on.
- New: Warrant Officer needs 200 Service, 25 Mech kills, 2 weeks served.
- New: Lieutenant needs 270 Service, 60 Mech kills, 2 weeks served, 1 choice.
- New: Captain needs 360 Service, 120 Mech kills, 3 weeks served, a win at difficulty 9, 2 choices.
- New: Major needs 450 Service, 200 Mech kills, 4 weeks served, a win at difficulty 11, 1 capture, 2 choices.
- New: Colonel needs 560 Service, 320 Mech kills, 5 weeks served, a win at difficulty 12, 2 captures, 2 choices.
- New: Lieutenant General needs 700 Service, 480 Mech kills, 6 weeks served, a win at difficulty 14, 3 captures, 2 choices.
- New: Major General needs 880 Service, 650 Mech kills, 7 weeks served, a win at difficulty 16, 4 captures, 3 choices.
- New: General needs 1,100 Service, 850 Mech kills, 8 weeks served, a win at difficulty 18, 6 captures, 3 choices.
- New: Choices are goals you pick from a list, so you can climb your own way: captures, worlds held, co-op missions, worlds fought on, a victory streak, control won, or wins against long odds. Your company card and /rank show the numbers for your next rank.
- New: A week counts as served once you win a war mission in it. Up to 16 Mech kills count per mission.

### Commendations
- New: Commendations are awards that add extra Service. Some can be earned more than once in a war.
- New: Iron Wall (10 Service, up to 3 times): win 5 war missions defending the same world, held by your side, while the enemy has at least 10% of it.
- New: Spearhead (10, up to 3 times): win 3 missions where your faction's support is -10 or worse.
- New: Brothers in Arms (10, up to 3 times): fly 10 co-op missions with the same partner.
- New: Hard Duty Ribbon (15): win 10 war missions at difficulty 12 or higher.
- New: Far Ranger (10): win war missions on worlds of 5 different climates.
- New: Steady Service (10): serve 4 weeks in a row.
- New: Every One Home (10, up to 2 times): win 5 missions at difficulty 10 or higher without your side losing a Mech.
- New: Headhunter (10, up to 2 times): destroy 10 Mechs with head shots, up to 3 counted per mission.
- New: Death From Above (10): destroy 5 Mechs with Death From Above, up to 2 counted per mission.
- New: Giant Killer (5, up to 3 times): destroy an assault Mech with a light Mech at difficulty 6 or higher. One a day counts.

## 0.5.45 · December 25, 2026

### Company Bases
- Changed: Civilian DropShips are real ships from the civilian traffic. Hiring one takes the nearest free ship that can carry your cargo off its route, and it takes as long to reach you as the same trip would take your Argo.
- New: Your hired DropShip jumps into your system and flies in from the jump point, so it shows in the In System list under its own name and everyone in the system sees it.
- New: It comes alongside your Argo on the rendezvous day, stays 36 hours to transfer the cargo, then flies back out to the jump point.
- New: The timeline counts down to the rendezvous, then to the day the DropShip leaves.
- Fixed: A hired civilian DropShip could turn up beside the Argo the moment it was hired, or show twice.
- Fixed: Base notices now pause the game clock while they are open.

### Star Map
- Fixed: The Argo shook when the camera followed another ship near it.

## 0.5.44 · December 25, 2026

### Combat
- New: Torsos move like a pilot is at the controls. While a Mech walks, sprints or jumps, its torso eases back to centre. When the move ends it turns to its last target if that target is still alive, seen and in its firing arc, otherwise to the nearest seen enemy in the arc. After firing it stays on its target until it moves again. Melee and death from above still face forward. Looks only: nothing about hits or rules changes.
- New: Weapons kick the torso when they fire. Guns on the right side twist it right and guns on the left twist it left, then it springs back; quick shots stack. Big guns kick hardest (an AC/20 or Gauss rifle more than an AC/2), arm-mounted guns more than torso guns, each missile a little, and energy weapons not at all. Centre torso and head weapons don't twist it. Looks only.
- New: Yang has been up to his devilish tricks. Your own vehicles can now roll out with surprise ammo, as enemy units do. At the start of a mission each of their ammo boxes has a 45% chance to hold another ammo of the same kind and weight. Your vehicles get their own ammo back after the mission. Not in co-op missions.

### Combat HUD
- Changed: The faction emblem on unit cards sits in the same spot on every card again, at 80% brightness. The automatic fit left some emblems faint and hard to see, and full strength was too bright.
- Changed: The status marks under unit cards (sight, sensor lock, ECM, Narc, TAG, stealth and the rest) are bigger and easier to read. They line up from the left with no gaps, so a lone mark no longer sits part way along the card.
- New: Hold Alt and point at a status mark under a unit card to see what it means. The tip opens after 0.2 seconds. The sight and sensor lock marks also say when you don't have them and what that costs your attacks.
- New: New icons for the sight mark (an eye) and the sensor lock mark (a radar).

### Weapons
- Fixed: The Brigadier machine guns (+1 and +2) fired 10 shots, double the damage of every other machine gun. They now fire 5 shots like the rest.
- Fixed: Narc LRM ammo could only be fired by Narc launchers, though it's sold as LRM ammo. LRM launchers now fire it.
- Balance: Narc LRM hits now stack up to 3 times (+3 to hit). The to-hit bonus used to stack to +10 and the easier-to-detect bonus had no limit. The ammo and box text now describe Narc-homing LRMs.
- Fixed: The Acid SRM text didn't explain why its bonus drops between turns. It now says each hit adds 5% (up to +25%) and each hit's 5% wears off after the target's next 2 activations, so the total falls as older hits expire.

### Mechs
- Fixed: The King Crab KGC-0000 carried its left AC/20 in the Left Torso. It's back in the Left Arm, matching the right. King Crabs you already own keep their saved loadout.
- Fixed: The Command Console description promised controls for a second MechWarrior, which it never had. That line is gone: the Console raises your lance's initiative, as it always did.

### Mech Bay
- Balance: Scrapping a Mech or vehicle part pays a quarter of what it did. A part that paid 300,000 C-Bills now pays 75,000. Whole Mechs and equipment scrap for the same as before.

### Barracks
- Fixed: Pilot service records could read "No of 1 recorded kills" or "1 kills in 1 missions". The long-range line is left out when no kill was long-range, and a single kill or mission now reads correctly.

### Flashpoints
- Fixed: Flashpoints against a story-only enemy, such as the Baumann Group in Of Unknown Origin, showed a false deployment problem warning. The story's own picks are left alone and the warning no longer shows.

### Discord
- Fixed: GN Wars bot commands didn't work in some channels. They now work in every channel the bot can see.

### Company Bases
- New: Away from your base, Transfers now hires civilian DropShips to carry cargo either way, fitted Mechs and provisions included. The smallest ship that fits comes from the nearest inhabited world: a Model 97 (500 t), a Union (1,000 t) or a Dosojin (2,000 t). Cargo for the base stays aboard until its ship comes alongside the Argo, and cargo from the base comes aboard only when its ship reaches you; if you move on, it follows you. Each ship charges a fee, and you can watch it come alongside in the system view. Load the items with the arrows, then press Hire the DropShip.
- New: Pick several items at once in Transfers. Click picks one item, Ctrl-click adds or drops one, and Shift-click picks every item between your last click and this one. The arrows, or the Left and Right keys, then move one of each picked item; hold Shift to move all of each.
- Changed: Nuclear ammunition blueprints are gone from the Blueprint Shop. Any you own are removed and the price you paid goes back into your War Account. Their production lines stop, and nuclear ammo in Factory stores and Warehouses is removed.

### Coming Features
- Mix and Match Mech Assembly: build a Mech from parts of its sister variants (same model and weight), using the CustomSalvage mod. It needs time to be tested before it joins the pack.
- Mech and Mech Part Blueprints for your base's Factory.

## 0.5.43 · December 23, 2026

### UI
- Changed: The gold buttons are gone. GN's screens now use worn switchgear keys: the F9 console, Barracks, Ship Status, the Command Center, the store, the Mech Bay, Provisions, chat tabs and popups. A chat tab's lamp blinks while it has unread lines.

### Command Center
- Fixed: Contracts could be taken while the Argo was travelling, which could leave you stuck after the mission. Out of orbit, the board now shows "You must be in orbit to take contracts." Setting a course to a contract in another system still works.
- Fixed: The board's difficulty skulls were always red and filled only to 5. They now match the contract's details.
- Changed: With employers that give reputation, pay now takes exactly what salvage and reputation leave, so moving the sliders back and forth no longer wins or loses a little pay.

### Star Map
- Fixed: Clicking Travel with the 3D system view up could hide the whole interface, timeline and menu included, until you reloaded. The Argo's departure now always finishes and the interface comes back.
- Fixed: 63 faction-held worlds, Shaun among them, were marked Uninhabited and had no store. They now count as inhabited: a small store with the basics, scarce Provisions, and the contracts an inhabited world gets.

### Provisions
- New: Setting a course or taking a travel contract warns you when a supply will run out before you arrive, with Open Store, Travel Anyway and Cancel. (Suggested by Hydragyros)
- New: Career start setting Medical Use, from 25% to 150%, on top of Provisions Use. It sets how fast the company uses medical supplies; most of it goes on treating injured pilots. Careers already running stay at Normal. (Suggested by Darklon)

### Company
- Changed: Hiring halls offer support staff by planet population: 2 Medical and 2 Engineering staff on small worlds, 3 on medium and 5 on large, with one more Vehicle Crew than that. Worlds with a hiring hall add 2 of each. (Suggested by GreenSnapper)

### Company Bases
- Fixed: The Factory Store tab didn't show for other players at a planet with a base Factory. It's now always in the store, greyed where no base on the planet has a Factory.
- Fixed: The shuttle could be sent during a mission. Send it once the mission is over; a trip that lands during a mission unloads after it.

### Mech Bay
- Fixed: Vehicles kept destroyed weapons and parts after repairs. Repair now replaces destroyed parts at full part price, and the button is always on the vehicle's card, greyed when there's nothing to repair.
- Fixed: Parts of six Mechs couldn't be scrapped: Cestus CTS-6YD, Falcon FLC-4NF, Hatamoto-Kaze HTM-27V, Panther PNT-9R, Shadow Hawk SHD-2D and Stalker STK-4P. They now scrap and pay like any other.

### Combat HUD
- Fixed: Lance cards showed the wrong initiative number. They now show the same number as the game and dim once the unit has acted.

### Co-op
- Changed: Both commanders must be in orbit at the same system to drop together. A guest still flying in gets the brief on arrival, and the host can't deploy until then.

### Balance
- Balance: The stock LRM 10 takes 2 slots again, like every other LRM 10. (Suggested by Darklon)

## 0.5.42 · December 22, 2026

### Discord
- New: War Record: right-click any member, open Apps, then War Record to see their company's record as a card: lifetime earnings, missions, allies, highest and average difficulty, and their last mission. Only you see it, and it never shows anyone's balance.
- New: /status tells you whether the war server is up and when the next turn is.
- New: /faction shows a faction's planets and how many it won or lost last turn, its battles, its top threat, companies active today and its leader. Faction names fill in as you type.
- New: /base shows your base: what's built and building, factory lines, repairs and refits, shipments on the way and what's in storage.
- New: Faction chat now reaches Discord. Each faction's Discord channel and its chat in the game share their lines both ways: lines from the game show in the channel under the company's name and faction logo, and registered members can answer from Discord. Messages from members who haven't registered stay in Discord.
- Changed: /world now always shows the planet's full readout, lists the companies present (or None) and shows the planet's picture. Planet names fill in as you type and no longer need the right capitals, in /world and the planet lord commands.
- Changed: /factionstats now answers in the channel where only you can see it, instead of by DM. It lists the leader, the members and every world, with each world's lord. It no longer fails for large factions or when your DMs are closed.
- Changed: Removed what was never filled in: /checktreasury, the Ambassador, Special Operative and Council lines in /factionstats, and Faction Influence in /stats.
- Changed: Bot commands now work in any channel on the server.
- Fixed: Slower commands could time out and answer nothing at all. Every command now answers, and private answers stay private.
- Fixed: Some players' names were blank on the war map and in bot replies. Names now come from your name on this server, and blank ones have been filled in.

### Company Bases
- Balance: The Warehouse now holds 2,500 t, up from 500 t.

### HPG Chat
- New: Lines sent from your faction's Discord channel show a small Discord icon in place of the faction emblem.

### Mech Bay
- Fixed: Stored vehicles and Battle Armour never showed in Mech Bay storage, and the Vehicles button left storage for the vehicle bays. In storage, the hangar buttons now show that hangar's stored units.

## 0.5.41 · December 21, 2026

### War Map
- Changed: Each mission type now moves planetary control by its own share of the usual gain. Solo Duel and Duo Duel 30%, Rescue 40%, Simple Battle 65%, Assassinate, Capture Base and Destroy Base 70%, Defend Base and Three Way Battle 90%, Blackout 110%, Ambush Convoy and Capture Escort 115%, Attack Defend and Fire Mission 130%. A planet's climate cap still limits every mission.

### Combat
- Fixed: Enemy AI Mechs ignored their heat limits and kept firing all the way to heat 120, where an ammo explosion was certain. They now stop building heat at about 54, or 66 for pilots with high Guts.
- Balance: Ammo explodes from heat less often. The chance is now 10% at heat 57, 30% at 69, 50% at 84, 80% at 105, 95% at 120, and certain at 135. It used to be 40% at 60, 60% at 90 and certain at 120. Pilot Guts still lowers it.
- Balance: Ammo explosions do far less damage. Each round now explodes for at most 1.5 times its tabletop damage, with heat and stability damage cut by the same share. A full box now does: Machine Gun 3,000 to 600, AC/2 1,125 to 135, SRM 1,000 to 300, LRM 480 to 180, AC/20 500 to 150.

### Co-op
- Fixed: At high ping the guest's game could freeze on an enemy turn, because the enemy's move arrived before the message saying whose turn it was. The turn message now always comes first, and the guest waits for the turn to start before playing the move.
- Fixed: A turn stuck waiting on a lost move is now cleared after 30 seconds instead of freezing the mission.
- Changed: A dropped connection now has 75 seconds to recover before the session ends, up from 25. Short drops pause the game instead of ending it.
- Changed: Joining a co-op game tries again if the first request gets no answer.
- Fixed: Critical hits could land on different components on each player's screen. They now match.
- Fixed: A knockdown or shutdown that one player's game missed stayed different for the rest of the mission. It now catches up at the next activation.
- Fixed: A vehicle or turret could be destroyed on the guest's screen while still fighting on the host's.
- Fixed: When the guest changed a weapon's firing mode or ammo, the host switched it back and fired the old one.
- Fixed: A melee attack by a Mech with no support weapons paused for 6 seconds before finishing.

### Company Bases
- Fixed: The Base tab could come up empty if the Logistics Depot or Mech Repair Facility icon hadn't loaded yet. The tab now opens, but those two icons may still show blank for now.

## 0.5.40 · December 21, 2026

### Provisions
- Changed: The Argo has one storage limit again, the Cargo Hold on the Provisions page. The separate Argo Storage limit from 0.5.38 is gone, so the store, convoy crates and the base shuttle no longer turn items away for lack of room.
- Changed: Mechs and vehicles in storage now take Cargo Hold space at 10% of their tonnage, the same as stored components. Mech parts and the Mechs in your bays don't count. The Provisions page lists stored Mechs on their own row.
- Changed: A full Cargo Hold never blocks a purchase. Whatever doesn't fit is stored off-ship for 1,000 C-Bills a tonne a month.
- Changed: The first provision warning now comes at 30 days left, then 14 and 5. (Suggested by Hydragyros)

### Company Bases
- Changed: The Transfers screen's storage gauge now shows the Cargo Hold.
- Changed: When salvage puts the Cargo Hold over, you can keep it aboard and pay the off-ship fee, ship it to your base, or leave it behind.
- Fixed: Endo-Steel and Ferro-Fibrous were missing from the Blueprint Shop. They're now there as Advanced blueprints, with Light Endo-Steel, Reinforced Structure, Light, Heavy and Hardened Ferro-Fibrous, and Light and Heavy Armor.
- Fixed: Vehicle names showed twice in the base's storage and transfer lists. They now show once.

### Contracts
- Balance: Difficulty now goes up one point for every 7 million C-Bills of average drop value, down from 10 million. A 50 million C-Bill lance moves from difficulty 5 to 7.
- Fixed: Nuclear Arrow IV, Long Tom, Sniper and Thumper ammo could be loaded into enemy units and then turn up in your salvage. Nuclear ammo no longer appears in salvage.

### Combat
- Fixed: Careful Maneuvers could drop into the extra abilities row when a pilot had 3 or more abilities. It now always takes a slot in the ability tray.
- Balance: Plasma Rifle hits now add 14 heat to the target.

### Mech Bay
- Changed: Automatic Mech Assembly now starts Off. A complete set of parts waits in storage until you press Ready on it in the Mech Bay. Careers that already picked a setting keep it; turn it on or off any time in Settings, Difficulty.
- Fixed: Stored vehicles were labelled Mech and drawn as a Mech silhouette. They now say Vehicle or Battle Armour, and vehicles show the vehicle icon.
- Fixed: Storage listed every unit whichever hangar was picked. The Mechs, Vehicles and Battle Armour hangars now each show only their own units.

### Vehicles
- Balance: The Sturmfeur Heavy Tank with two LRM 20s carries 6 tons of LRM ammo, up from 2.

### Co-op
- Fixed: On some networks co-op messages from one player were lost, and the host was told the other player had an old build even when both were up to date. Co-op messages are now smaller, and the warning says no reply came from the other game.

## 0.5.39 · December 20, 2026

### Company Bases
- New: Factory production. Order a blueprint from F9, Factory, Production and a line builds it over and over until you press Remove. 2 lines, 4 with Advanced Manufacturing.
- New: Everything your factory makes goes to a new Factory Store tab in the store on your base's planet. Other companies can buy from it, and you get 1% of what they pay in your War Account.
- New: Repair Bay. Build a Mech Repair Facility, then open Repair Bay in the Base tab to repair or refit Mechs stored at your base. Refits use parts from the base's Warehouse. 2 Mechs at a time, 4 with Facility II.
- New: Argo repairs are 25% faster in orbit over your base, 50% with Mech Repair Facility II.
- New: Base Staff. Drag engineers onto Repair Bay crews on the Base tab's Staff screen, 5 per bay. They ride the next shuttle down (2 days, Argo in orbit). The Repair Bay needs a crew to work. Posted staff are still paid.
- New: Base posts: Base Commander (upkeep -10%), Quartermaster (Warehouse upkeep -15%), Factory Foreman (factory 10% faster) and Chief Engineer (bays 25% faster). Posted MechWarriors can't deploy from the Argo.

### Contracts
- Changed: Company difficulty is now the average value of your last 8 drops instead of the Mechs you own. Duels don't count. Some companies may notice a spike in difficulty.
- Changed: The skull bar shows difficulty past 10 in a new color instead of staying at 5 skulls.

### Mech Bay
- Fixed: Storing a vehicle and making it Ready again doubled its weapons and equipment. Affected vehicles are repaired when the career loads.

### Barracks
- Fixed: The Mech Kills tally cut off rows that didn't fit. It now scrolls.

### Co-op
- Fixed: After enemy reinforcements arrived, the guest could get stuck between rounds while the host showed it was the guest's turn.

## 0.5.38 · December 20, 2026

### Company Bases
Introducing Company Bases, a way to have your own base of operations and a long-term goal for your company. In the current iteration the full tech tree takes almost a full year in game. Your base will have personnel, Mech bays and storage, as well as a factory to produce goods.

*Company Bases are experimental and subject to change.*

- New: Company bases. Found a base on a planet whose owner is Friendly with you from the new Base button under Store, build its upgrades one at a time, and find it marked on the star map.
- New: Build the Command Center for a second build slot, so two upgrades can go up at once.
- New: Your base's upkeep is paid with your monthly bill.
- New: Transfers. Once your base has a Warehouse, a shuttle carries Mechs, parts and gear between the Argo and the base while you're in orbit, up to 300 tons each way on a 2-day trip. Mechs from your bays keep their loadout and damage. Provisions need a Logistics Depot.
- New: Salvage the Argo has no room for can go to your base by civilian DropShip.
- New: You get a notice when a base upgrade finishes, when the shuttle lands and when a salvage delivery arrives.
- New: Your other careers can look at the base, but only the career that founded it can build, send the shuttle or make changes.
- New: You can rename or abandon your base from the Base tab.
- Changed: The Argo has a storage limit by weight, raised by Structure upgrades. The store won't sell you more than the Argo can hold.
- Changed: Leaving or switching factions cancels a faction-only base upgrade under way and refunds half its cost.
- Changed: Planet upgrades are gone, along with their daily income and mission bonus. Bases replace them.

### Trade Hubs
- New: Surplus Vehicles. Trade Hub worlds that aren't capitals have a new Surplus Vehicles tab in the store, selling 20 vehicles at a discount and 30 vehicle parts, 1 to 3 of each.
- New: The Surplus Vehicles stock is different on every visit. It restocks when you arrive and again at the end of each month.
- New: 27 Periphery worlds are now Trade Hubs, with a shipyard, a hiring hall and a black market.

### Combat
- Fixed: Clan Ultra autocannons fired one shot on double fire and none on single fire. The Inner Sphere UAC/20 had the same fault. Double fire now fires 2 shots and single fire 1.
- Balance: Clan Ultra autocannons on single fire make half the heat of double fire.
- Fixed: Mechs moved about 7% farther than they should. Movement now uses the same hex size as melee.
- Balance: Acid ammo no longer loses damage per shot. It deals 50% more damage to armor and normal damage to internal structure.
- Fixed: Blackout contracts failed the moment you deployed with fewer than 2 units. The first objective now needs 1.
- Fixed: When an escort convoy arrived, the lance panel shrank and the convoy's long vehicle names ran into each other.
- Fixed: Friendly units that arrive mid-mission, such as an escort convoy, had their info card drawn at the center of the map instead of over them.

### Mechs
- Fixed: The starting Locust LCT-1V, the Locust LCT-1M and the Bull Shark BSK-M3 were missing heat sinks. A Locust you already own needs 4 Standard heat sinks added in the Mech Bay; they weigh nothing.
- Fixed: The Crimson Langur and the Griffin GRF-4N had no engine.
- Fixed: The Bull Shark BSK-M3 was 2.5 tons overweight. Its armor now matches its design, and both AC/5s have their own ammo.
- Fixed: The Cyclops CP-10-HQ and CP-10-Z were missing their built-in battle computer, and the CP-10-HQ its command module.
- Fixed: The Vindicator VND-1X and Phoenix Hawk PXH-3S had machine guns with no ammo.
- Changed: The Atlas AS7-D-HT, Black Knight BL-6b-KNT, Highlander HGN-732b and Griffin GRF-4N engines use double heat sinks, matching the ones they carry.
- Fixed: In Mech Bay storage, the scrap row ran under the Ready button.

### Store
- Fixed: Some Mechs, such as the Zeus ZEU-X, cost nothing in the store.
- Changed: Mech parts cost 18% of their chassis price.
- Changed: 61 Mechs that were priced far too low now cost about the same per ton as other Inner Sphere or Clan Mechs.
- Changed: Special ammo descriptions now say exactly what each ammo does, with damage changes as percentages.
- Changed: 36 special ammo boxes have clearer names that say which ammo they hold, such as Canister AC/20 Ammo, Dead-Fire LRM Ammo and LB 10-X Cluster Ammo.

### Contracts
- New: A won Convoy Ambush has a 1 in 8 chance of a supply crate holding 4 to 8 components and Mech parts, plus provisions.
- Changed: You can place your own lance at the start of Blackout contracts. (Suggested by Darklon)
- Fixed: When negotiating a contract, dragging the salvage slider within one step changed your pay. The slider now snaps to whole salvage points, and the bar shows one cell per point.
- Fixed: Accepting a travel contract while docked for a DropShip overhaul left the Argo with no route. The game now tells you the Argo is in dock, and a stuck save gets its route back when it loads.
- Fixed: An accepted priority contract dropped off the Command Center after a month change or a reload.

### Company
- New: Eleven new pilots are up for hire: Reese, Dorfler, Ace, Durascus, Indigo, Moscone, Tetra, Vera, Walsh, Deutrona and Vexar.
- New: A DropShip overhaul shows on the timeline with a countdown to the day you leave dock.
- Changed: Life Support grade C no longer lowers morale. Morale recovers by 1 each month toward 28 (by 2 when below 11) in any month without running out of food or water.
- Fixed: A finished DropShip overhaul showed 35 months of service life after the next month change. It now reads 36 until a full month has passed.
- Fixed: The "has returned to duty" message could repeat many times while traveling.
- Changed: Abandoned worlds and worlds with no population have no Hiring Hall.
- Fixed: With the GN Company Sim off, the Mech Bay 2 and Mech Bay 3 upgrades promised extra repair teams. Those careers repair one Mech at a time in Yang's bay, and the descriptions now say only what the upgrades do.

### F9 Console
- New: The F9 console has a Blueprint Shop, paid from your War Account, and a Your Blueprints list of the ones you own.
- Fixed: Buttons no longer cut their labels short.
- Fixed: The mouse wheel now scrolls lists of clickable rows, such as the Base and Blueprint lists.

### Star Map
- Fixed: The Argo jumped back and forth in the system view while time ran.

### HPG Chat
- Fixed: After a server restart, chat stopped working until you restarted the game. It now reconnects within about 90 seconds and says so in every tab.

### Co-op
- Fixed: On some connections co-op went silent and the game blamed an old build. Co-op now sends smaller packets, and the popup says the other game isn't answering.

### Discord
- New: #hpg-war-reporting posts a Daily Dispatch at 12:00 UTC and a Frontline Report every 2 hours, covering the last 24 hours of battles.
- Changed: The planet upgrade, blueprint and factory commands are gone. All of that happens in the game now.

### Launcher
- Changed: Collect Logs gathers one more log file, so bug reports carry more detail.

## 0.5.37 · December 18, 2026

### Combat
- Fixed: Called Shot gave its accuracy bonus but did not let you pick a location unless the target was knocked down or shut down. You can now pick any location except the head.

## 0.5.36 · December 18, 2026

### Star Map
- Fixed: On the Command Center, a local contract showed the travel time of the last travel contract you selected. The Travel line now shows In System for local contracts and each travel contract's own days.

## 0.5.35 · December 18, 2026

### Launcher
- Fixed: Most of the 0.5.34 changes were missing from the update, among them the Argo upgrade queue, the Weapons Order arrows, DropShip classes, the store card grid, enemy lance variety, vehicle storage and the Command Center contract names. This update delivers everything listed in the 0.5.34 notes.

## 0.5.34 · December 18, 2026

### Combat
- Fixed: The 3D wireframe of a unit sometimes showed hovercraft and some other vehicles lying on their side.
- Fixed: Clan armor now includes CASE, as its description says. Clan Ferro-Fibrous and Clan standard armor contain ammo explosions in every location.
- Fixed: MMLs can fire indirectly in LRM mode, and the Clan Arrow IV can fire indirectly. SRM mode stays direct fire only.
- Fixed: MRMs could fire indirectly.
- Changed: Clan LRMs can fire indirectly.
- Balance: FASCAM minefields are larger and hit harder. LRM FASCAM mines cover twice the area, deal 6 damage and 10 stability damage; Augmented deal 10 and 15; artillery FASCAM deals 20 and 20. (Suggested by S-thorup)
- New: While you place and turn a Mech, the facing arc shows the edges of your firing arc and a band at each weapon's maximum range, with its name and range. This is experimental.
- Changed: After firing, a Mech keeps its torso turned toward what it shot at instead of swinging back to center to feel more immersive.
- Fixed: 22 Mech variants, among them the Mongoose MON-66, Catapult CPLT-C4C and Victor VTR-11D, had no armor on parts of their rear torso. Their torso armor is split between front and rear again, with the same total.

### Missions
- New: In Capture Escort contracts you now control the convoy. In co-op the convoy stays under AI control for now.
- Fixed: Duels could fill lance slots past the contract's unit limit.
- Changed: Enemy forces are more varied. A mission never fields the same Mech twice, and at most two of one chassis, where the faction has the units.
- Changed: Every type of Endo-Steel and Ferro-Fibrous, Clan ones included, can now be salvaged.
- Fixed: The Hornet HNT-151, Thorn THE-S and Valkyrie VLK-QA and VLK-QF were marked as short-range Mechs, so enemy lances picked them for close-range slots.

### Mech Bay
- Fixed: A Mech could carry two ECMs. A Mech now carries at most one each of ECM, active probe, C3 Slave, MASC, Triple-Strength Myomer, Supercharger and Forced Cooler. The Electronic Warfare Suite counts as both ECM and a probe.
- Changed: Ammo in the Mech Lab now has the same color as the weapon that fires it.
- Fixed: A refit could list one part twice and move it to the wrong place, such as 3 lower leg actuators in one leg and none in the other. Mechs damaged this way are repaired when the career loads.
- Fixed: Life Support upgrades (Gunnery, Guts, Piloting and Tactics, A and B) accidentally slot into the cockpit.
- New: Vehicles can be put in storage and made Ready again, keeping their loadout and damage. Scrapping a stored vehicle returns its parts, like scrapping an active one. (Suggested by GreenSnapper)
- Changed: The Weapons Order window has up and down arrows on each weapon, so you can move it one place per click instead of dragging.
- Fixed: The stock Commando COM-2D was overweight. It carried a Large Laser where its design has a Medium Laser, and now matches the design.
- Fixed: Naga II OmniMechs listed their built-in engine, gyro and Endo-Steel under part names that don't exist.

### Captain's Quarters
- Fixed: Company Leadership cut the Drop Bay bonuses off with "...". The text column is wider, so every bonus shows in full.

### Engineering
- New: Argo upgrades can be queued. While one is building, the upgrade popup adds to a queue, including upgrades that need one already queued. Each starts on its own when the one before it finishes and is charged when work starts, so taking one off the queue costs nothing. A ticker across the top of the upgrade screen lists the queue. (Suggested by GreenSnapper)
- Fixed: With a pilot whose quirk lowers Argo upgrade prices, cancelling an upgrade or buying one while another was building threw an error, left the new upgrade unstarted and kept the price lowered until the game restarted.

### Barracks
- Fixed: Commander Customization showed two voice pickers. Pronoun is back to He, She and They, and the Voice row sets the voice.

### Star Map
- Fixed: Blue flickering in Shared Space that got worse after every mission. A company that jumps out now plays its jump once and is gone.
- Fixed: Civilian DropShips did not come back to the system view after a mission.
- New: Other companies and civilian traffic in Shared Space can now fly different DropShip classes (Union, Overlord, Fortress, Broadsword, Dosojin and Model 97), with drives that fire while under way.
- Changed: Civilian ship icons and info cards are 25% larger.
- Changed: The planet card on the Navigation map now opens on the left side of the screen. You can still drag it anywhere.
- Fixed: On the Command Center, contracts that need travel now show the faction icon over the jump count and the difficulty over the travel time.
- Fixed: Contracts that need travel did not show their destination on the Command Center. The destination now sits on its own line above the icon and difficulty.
- Changed: On the Command Center, the destination and travel time of a contract that needs travel sit just above or below its marker, joined to it by a short line, so it's clear which contract they belong to.

### Settings
- Fixed: Text piled on top of itself on the Difficulty tab of the in-career Settings menu. It now uses the same layout as New Career, and settings that can only be chosen at career start show as Locked for This Career.

### New Career
- Changed: Every career start now has 5 or 6 possible starting planets in its own faction's space.
- Changed: The Luckner and duplicate Steiner career starts are removed.

### Store
- Fixed: The provisions entries on the Argo timeline (Food Depleted and the others) had no icon. Each now shows its supply's icon.
- Changed: The store is back to its card grid from before the last update. Discount Dan's Bargains is gone for now.
- Changed: Only uninhabited worlds have no store. Worlds with a token population now have a small store selling basic ammo, weapons and gear, and Provisions with scarce stock.
- New: Artillery FASCAM is sold where artillery ammo is sold.

### Launcher
- New: Added the community asset bundle for aerospace units and DropShips. The first update downloads it and refreshes the Tanks and Miscellaneous bundles once (about 3 GB). Launcher 2.0.1 is required. Thanks to BloodyDoves and the CAB for these assets.
- New: If BattleTech is installed in more than one place, the launcher asks which copy you play and keeps GN Wars up to date in that one.

## 0.5.33 · December 16, 2026

### Store
- New: The store has a new look: four reels to browse (Mechs, Weapons, Ammo and Equipment), and Discount Dan's Bargains with seven discounted items, restocked every month.
- Changed: Worlds with no population have no store, so the Store button is greyed out there. Pirate worlds with a Black Market keep it.
- Fixed: The store's Mech panel showed the first Mech's equipment on top of the selected Mech's after the first visit to the store.

### Mech Lab
- Fixed: Many items only showed under the All filter, including the most common ammo, support weapons, Gauss, Rotary ACs, MMLs, melee weapons, actuators, targeting computers and heat sink kits. The filter buttons now find them.

### Mech Bay
- New: Automatic Mech Assembly career setting. Turn it off to keep complete sets of Mech parts in storage and build them with Ready when you choose. It can be changed mid-career. (Suggested by GreenSnapper)
- Fixed: Pressing Ready on a complete set of stored Mech parts did nothing. It now builds the Mech.
- Fixed: Scrapping a vehicle added its built-in parts (engine, tracks, armor and the like) to your Mech Lab inventory, where they could be fitted to Mechs. Only its removable equipment comes back now.
- Fixed: A vehicle put in storage came back from Ready as an empty hull. Stored vehicles now keep their whole loadout.

### Provisions
- New: The timeline shows how long each supply will last: Food Depleted, Water Depleted, Spare Parts Depleted and Medical Supplies Depleted, each with its own crate icon.
- Changed: Prices Here now lists the climate and each planet trait that moves prices, with its percentage, plus each supply's total discount or markup.
- Changed: The Provisions panels line up at the top, and the right panel matches the height of the list.

### Captain's Quarters
- Changed: The month-end financial report's Done button now sits at the bottom center, like the game's own dialogs. (Suggested by GreenSnapper)

### Star Map
- New: The planet panel on the star map can be dragged anywhere on screen by clicking and holding it. (Suggested by Drakz)
- Changed: In the system view, the main world's orbit is pale green so it's easy to pick out.
- Changed: Contracts in other systems on the Command Center show the employer's crest, destination and skulls, with jumps and days of travel underneath. (Suggested by Kevin G)
- Fixed: Planets slowly ran out of contracts. Every planet's contracts now refill at the end of each month.
- Fixed: Pressing Enter to send a chat message no longer opens the deploy window on a priority contract.
- Fixed: In the system view, the main world always shows its name. Next to large gas giants it could be left unnamed.

### Career
- Fixed: Coming back from a mission in debt could end the career before you could sell any salvage. You can now sell first, as in the base game.

### Combat
- Balance: SRM ammo now explodes for 10 damage per missile when hit, up from 8, the same as one SRM shot.

### Combat HUD
- Fixed: The pilot panel in missions could lose its console backing.

### Missions
- Fixed: Units carrying a Light, Medium or Heavy Rifle were refused at deployment and never appeared.
- Fixed: The Panther PNT-9RALA and Hatamoto-Kaze HTM-27V could be picked for enemy lances but never spawned.
- Fixed: The Streak SRM 4 and 6, both Kali Yama UAC/20s, the Fluid Gun, the Light TAG and the Taser are recognized correctly when salvaged or bought.
- Fixed: Choosing the Deep Periphery background no longer records you as from the Rimward Periphery.

### Launcher
- Changed: Collect Logs also packs the game's ModTek folder, so one zip carries every game log.

### Discord
- Changed: On split-control planets, the war report puts each faction's emblem and share over its part of the bar, so the shares no longer run off the edge.
- Fixed: The HPG War Report now posts every 30 minutes, including quiet half hours.
- Fixed: Joining St. Ives now gives you the St. Ives role on Discord.

## 0.5.32 · December 14, 2026

### Co-op
- Fixed: Pressing Eject froze the other player's game. An eject now happens on both machines.
- Fixed: After an eject, the other player's game could stall for up to 30 seconds before carrying on.
- Fixed: A unit's turn could end on one machine but not the other, leaving the round stuck.
- Fixed: The Launch Contract button did not invite your co-op partner. It now sends the invite, the same as picking the contract in the Command Center.
- Fixed: Your partner's pilots showed blank faces in the roster, the lance briefing and the mission.
- Fixed: Every co-op mission warned that the two rosters held different units.
- Fixed: The install check warned about mods that are switched off.
- Fixed: The guest's game filled its log with the same spawn point line every frame.
- Fixed: The mission HUD stayed unarranged until the guest's first unit took its turn.
- Changed: The diagnostic log key (F10) sends at most one log a minute and tells you how long to wait. Pressing it while a log is still sending says so.

### Combat HUD
- Fixed: On ultrawide screens the combat log and its LOG button ran off the right edge.
- Changed: The Withdraw button sits level with the LOG and CHAT buttons.
- Fixed: The co-op chat window was open when a mission started. It now starts closed, and new lines still show in the small window under the combat log.

### Mech Bay
- New: Scrap several stored Mech parts at once: pick the count with − and +, then confirm once.
- Fixed: Long chassis names ran off the edge of the stored chassis card. They now shrink to fit.
- Changed: Vehicle loadouts can no longer be refit. The Vehicles Editable option is off for everyone, since GN vehicles are built to fixed loadouts.
- Fixed: Mechs carrying Industrial TSM could not fire, which caused a long pause in missions.

### Store
- Fixed: Opening the store before the lance screen could break the store's Mech panel.

### Discord
- Fixed: A registered player who was missing the Recruit role only got it when the bot restarted. They now get it straight away.

## 0.5.31 · December 13, 2026

### Missions
- Fixed: The lance screen froze before a mission, and no Mech could be dragged into a slot, if you owned a J. Edgar Light Hover Tank (Cell).
- Fixed: The Sniper cannon on the Deathstrike turret had the same fault, which could cause errors in missions with that turret.

### Combat HUD
- Fixed: In co-op the mission HUD could stay unarranged for the first rounds, with the weapon panel over the lance cards. It now sets itself up as soon as deployment ends.
- Fixed: On ultrawide screens the mission HUD spread across the whole width. It now sits together in the middle, as on a 16:9 screen.

### Co-op
- Changed: Co-op chat now shows your company name.
- Fixed: The co-op chat window drifted away from the combat log on some screens. It now stays under it.

### War Map
- Changed: Winning on a planet your faction already holds alone now fortifies it by half the mission's gain, up from a tenth.
- Changed: How long a player is shown as active on the War Map increased from 60 to 240 minutes.

### Vehicles
- Fixed: Vehicles with missing turret armor have been given 85% of their front armor. Vehicles you already own need to be stored and readied again to get it.

## 0.5.30 · December 13, 2026

### Linux
- Fixed: On Linux, missions broke a few seconds after loading and the combat screen filled with errors.

### Missions
- Fixed: Hovercraft could not enter forest. They move through it like wheeled vehicles again.
- Fixed: After a mission, the system view could open looking straight into the star. It now returns to ship view, facing away from the star.

### Mech Bay
- Fixed: Stored vehicles such as the Mobile HQ could not be scrapped. Scrapping now removes them and pays out.
- Fixed: The Nova showed a Supernova picture and the Nova Cat showed a Nova. Each now shows its own picture.

## 0.5.29 · December 13, 2026

### Co-op
- Fixed: The guest's turn could freeze with no unit able to move. The guest now follows the host's initiative and phase every turn.
- Fixed: A mission could start with the guest in turn-based combat while the host was still in free movement.
- Fixed: The guest had a hidden 60-second turn timer that ended its unit's move. Co-op has no turn timer now.

## 0.5.28 · December 13, 2026

### Combat HUD
- Fixed: ECM and sensor icons stay under the unit card when it opens.

### Ammo
- Balance: AC AP: -10% Damage, 20% Structure Damage.
- Balance: AC HEAP: -20% Damage, 35% Structure Damage, Double Heat.
- Changed: AC Zeus: x2 Damage vs VTOLs, x0.75 Damage vs others.
- Changed: ATM ER: +30% Range.
- Changed: ATM HE: +25% Damage.
- Changed: iATM ER: +35% Range.
- Changed: iATM HE: +35% Damage.
- Changed: MRM Apollo: +1 Cluster, -1 Accuracy.
- Changed: AX SRM: x1.5 Armor Damage, no Structure Damage, Acid debuff.
- Changed: SRM Artemis V: ignores 1 Evasive, tighter Cluster.
- Changed: SRM Tandem: x0.5 Armor Damage, x1.5 Structure Damage.
- Balance: MG Incendiary Tracer: 2 Damage, +2 Heat Damage.
- Fixed: Listen-Kill LRM and SRM are no longer always stopped by AMS.
- Fixed: LRM Dead-Fire medium range.
- Fixed: LRM Narc no longer does negative damage.
- Fixed: Long Tom Suppressant damage reduction.
- Fixed: Thumper Air-Burst AOE Heat.
- Changed: Special ammo bins list their effects.

## 0.5.27 · December 13, 2026

### Loading
- Fixed: Loading a save or starting a new career could hang forever on Linux.

### Career Start
- Changed: The GundTECH career start is gone.

### Stores
- Changed: Stores on Clan-owned worlds need Liked standing again, and Clan prices are back to normal.

### Weapons
- Changed: Listen-Kill LRM and SRM ammo now also improves accuracy by 1, on top of ignoring 1 Evasive charge.
- Balance: Ultra AC ammo now costs 2.25 times as much as AC ammo of the same size.

## 0.5.26 · December 13, 2026

### Linux
- Fixed: Started through Steam with Proton, the game could stop after loading reached 100% and never show the main menu.

### Star Map
- Fixed: Time ran three times faster than the chosen travel pace after loading a career with mission time still to add while someone was in the Med Bay.
- Fixed: The 3D system view switched off after a mission if a nearby ship was jumping when the mission loaded.

### Stores
- Changed: Stores on Clan-owned worlds now sell to companies at Indifferent standing or better, not only Liked. Clans charge 35% more for everything they sell.

### Mech Lab
- Fixed: The Panther PNT-9R and Shadow Hawk SHD-2H could show "MISSING Hand Held" and refuse to save.

### Vehicles
- Fixed: Hovercraft paid full movement costs on water, ice, forest and other rough ground. They now use their own lower costs.
- Fixed: The armored Mobile HQ and Swiftwind spawned with more armor than they should have.

### Combat HUD
- Changed: The LOG and CHAT buttons are smaller, closer to the size of the game's own buttons.

## 0.5.25 · December 12, 2026

### Star Map
- New: Civilian Union Class DropShips travel between worlds on a fixed timetable. Each one has a row in the In System list and stays a minute at the main world to dock, unload cargo and prepare to depart.
- New: Double-click a Union in the list or the view to view it with the camera.
- Changed: Ship name tags stay close to their world when you zoom out, and the tag for a group of ships grows upward instead of covering the world.
- Changed: The travel pace buttons sit under the timeline's play button, on a framed plate, for better accessibility.
- Changed: Systems with two names show only the first, and long names end in "…".
- Fixed: The planet card kept its old height after the pace buttons and trip time moved out, leaving empty space at the bottom. It is now only as tall as what it shows.
- Fixed: Worlds flickered to their night side when the camera turned up close.
- Fixed: The Argo's orbit line jittered when zoomed in.
- Fixed: The lock-on reticle looked blocky up close.
- Fixed: Memory slowly grew as other ships came, went and jumped.

### HPG Network
- New: Right-click a company in another system to open its card.
- New: A Chat tab in the F9 console during missions.
- New: Chat tabs light up gold when they have unread messages.
- New: The In System, Online and Allied lists scroll with the mouse wheel.
- Changed: An NPC company with five or more ships shows as one row, such as "ComStar Forces ×8".

### Combat HUD
- Changed: The combat log's button now reads LOG.

### Missions
- Fixed: The portrait you click to pick your deployment spot showed Darius with the callsign "ROT IN HELL". It now shows the Leopard and reads "DEPLOY".

### Weapons
- Balance: The PPC makes 26 heat instead of 30.

### Pilots
- Fixed: Keep Moving! let a Mech run up to 900 m. It now gives +50% run distance and -50% walk distance.
- Fixed: The pilot Kraken and the Deimos showed each other's portraits.

### Menus
- Fixed: Arrows, close buttons and minus signs showed as empty squares in the Barracks, planet board, Refit and service record.

### Co-op
- Fixed: The party list showed an empty square instead of each player's color bar.
- New: In co-op missions, a CHAT button beside LOG opens a chat window under the combat log for the two commanders.

## 0.5.24 · December 12, 2026

### Linux Hotfix
- Fixed: On Linux, many Mechs, pilots, turrets and parts did not load.

## 0.5.23 · December 12, 2026

### Combat
- Fixed: The MAD-GN's custom beam saber animation.

### Combat HUD
- Changed: On unit cards with a faction logo, the logo is smaller and the unit name stays on one line.
- Changed: The extra ability buttons opened by the abilities button now sit in a row above the lance cards.
- Changed: When a unit's card is closed, its target marks (sensors, ECM, tagged, Narced and others) sit in one row under its name.

### Weapons
- Changed: The GN Vulcan, GN Vulcan Tau, Beam Spray Gun and Standard Bazooka use new firing sounds.

### Mech Bay
- Fixed: A Mech mixing standard heat sinks with a double heat sink kit wasn't marked invalid. Now it is.
- Fixed: The stock Hammer HMR-3M carried a double heat sink kit with standard heat sinks. It now uses standard heat sinks throughout.
- Fixed: The stock Bullshark BSK-MAZ had double heat sinks without the double heat sink kit. It now has the kit.

### Missions
- Fixed: Mercenary and pirate factions with no Mechs of their own, such as the Razorback Mercs, could join a battle as the third party and field random Mechs. They are no longer picked.

### Barracks
- Fixed: 15 pilots had an Inconspicuous, Technician or Ex-ComStar perk that did nothing. These perks now work, including on pilots you have already hired.
- Fixed: Perk descriptions now match what each perk really does.
- Fixed: Some perks showed the wrong good or bad color, and LAM Specialist had none.
- Fixed: Spelling of the Aurigan and Goliath Scorpion background tags.

### Timeline
- Fixed: Tasks listed out of order when one finished partway through a day. An injury healing in 1D 8H showed below a financial report due in 2D.
- Fixed: Units whose picture was renamed showed a blank icon on the timeline.

### Shared Space
- New: HPG Network chat. A new tab in the system view's chat reaches every company online, wherever they are, and its list shows who is online and where.
- Fixed: Breaking an alliance didn't take you out of that faction's chat channel until you reconnected. Now you leave it at once.

### Star Map
- Fixed: A planet's Administrator showed the company name instead of the player's Discord name.
- Fixed: The install check warning showed for installs the server had already cleared.

### Discord
- Changed: The HyperPulse war report now posts every 30 minutes instead of every 15.
- New: Registered players get the Recruit role. Players who registered earlier get it too.

## 0.5.22 · December 11, 2026

### Combat HUD
- Changed: The combat HUD is smaller (82% of its old size) and rearranged. The panels along the bottom line up, and when you field more than four units the panels beside the lance move over to make room.
- Changed: Unit names over units always show at full size, so you no longer need to hold Alt. Long names wrap to two lines.
- Changed: Unit names are white for your units, light blue for allies and red for enemies. The pilot name and glow on the unit card match.
- New: Careful Maneuvers pilot ability. Move up to 60 m, ignoring terrain, pathing limits and mines. It's free. Use it to get stuck units moving. Units that drop in mid-mission and units in a reloaded save have it too.
- Fixed: The Vision and Sensors icon was missing.
- Fixed: Nine target marks showed nothing: sensors offline, sensor contact, visual contact, tagged, Narced, stealth, mimetic, ECM shield and probe pinged. They now have icons.

### Missions
- Fixed: Contracts at difficulty 11 to 20 got the same enemy lances as difficulty 10. They now get their own, stronger lances.

### Captain's Quarters
- Changed: Text in the Crew, Finances, Medical, Maintenance, Review and Bill tabs is bigger and easier to read.
- Changed: Crew counts now read "1 Crewmember" or "5 Crewmembers".
- New: Unassign All button in Engineering.
- New: Engineer tiles show the engineer's trait. Hover to see their specialties.
- Changed: Every Mech part now has a specialty. Limb actuators fall under Myomer & Actuators, heat sinks under Fusion & Drives, and fire control, targeting and head parts under Electronics & Power.
- Fixed: Dragging an engineer back to the roster didn't take them off duty. Now it does.
- Fixed: Engineers who weren't on a Mech Bay team still sped up repairs with their specialty. Only team members count now.

### Barracks
- Changed: A pilot's abilities and attributes are each one column you can scroll, side by side. Personal traits such as blood type have a white corner mark.
- Changed: The left side of the service record is one column you can scroll.
- Changed: The service record shows faction logos instead of faction names. Hover a logo to see the name.
- Changed: Dates read month first, like March 14, 3025.
- New: Decorations button. It opens a window with the pilot's medals and ribbons.

### Star Map
- Fixed: Some faction crests on the orbital board were blank.

### Co-op
- Fixed: Your partner's pilots had no portraits in missions.
- Fixed: Some of your partner's units showed the wrong pilot, with the wrong portrait, skills and traits.
- Fixed: Errors at mission start when your partner's units loaded too early.

### Launcher
- Fixed: Some worlds on the launcher's war map showed the wrong faction's influence.
- Fixed: Mods taken out of the pack could keep loading. What an update replaces or removes is now kept outside the Mods folder.

### Discord
- New: Star League Rank Roles. They will sync with the server in a future update.
- Changed: The HyperPulse war report is now one picture every 15 minutes instead of a wall of text. It includes player results.

## 0.5.21 · December 10, 2026

### New
- The MAD-GN fights with its beam saber. From range it lifts off, draws, flies straight in, cuts and boosts back. Next to its target it cuts on the spot. (WIP)
- Press F10 in game to upload your log and get a 6-character Log Code. Post it with /bug on the GN Wars Discord and your report gets the log attached.
- The launcher shows how many players are online.
- PRIVACY.md explains what the war server knows about you and how to have it deleted. The launcher has a Privacy button that opens it.
- The launcher has a Patch Notes tab with the notes for every release.
- The ship status window has an Engineering tab. Drag an engineer onto a Mech Bay team, a ship system or the upgrade crew; the duty sliders on the Crew tab place everyone else.
### Changed
- Acid AC/20 ammo is for sale wherever Acid AC/10 ammo is sold (3 rounds per ton). It shows as "Acid" when you switch ammo in a mission.
- The war map, co-op and the launcher connect to the war server over HTTPS.
- The launcher comes as a zip. Extract it and run the launcher from its folder, with the files that came with it kept beside it.
- Hails in shared space reach only the company you hail.
- Co-op needs a career loaded. It can no longer be started from the main menu.
- Co-op log uploads no longer include your computer's name.
- Enemy AI is back to the game's own behaviour.
- New careers no longer start with Clan, unarmed or non-combat vehicles, and the Luckner start draws Inner Sphere vehicles like the others.
- There is one St. Ives start instead of two.
- The Tacticon B2000 Battle Computer and the Robinson drive train no longer appear in stores or salvage.
- The events that added pilots to the hiring hall or barracks are gone.
- A new war wipes the PvP and Solaris record on company cards and in /record, along with the ladder.
- Engineer specialty and trait descriptions, on the Crew tab and in the Barracks, now say what each one does, with figures.
- The Mech Bay 2 and Mech Bay 3 upgrades say how many Mech Bay teams they make room for.
- A Mech Bay team holds five people at most, and each member's skill and traits add to its speed.
- Local chat shows only what is said while you are in the system. Arriving no longer shows older lines.
- Faction channels show the last 24 hours of chat.
- Chat times are in Terran Standard Time (TST), the same for every player. Hover a time to see what TST means.
- Chat lines no longer carry a LOCAL, HAIL or TRAFFIC tag.
### Balance
- Drop costs are 425 C-Bills per ton of each unit you drop (was 500). The share based on each unit's value is unchanged.
- Missilery Suite: missiles get +50% clustering, as its text says (was about 17 times).
- Command Module: critical chance ×1.5 (was ×2.5).
- CQC Suite: melee attacks against it are 2 harder to hit (was 10, close to immune).
- A Narc'd unit is 1 easier to hit with missiles, instead of a damage bonus that did nothing.
- Gyros: the Compact Gyro has no stability drawback, and the Ultra Light Gyro takes 15% more stability damage and goes Unsteady 20 sooner.
- Armor specialists save more spare parts as they rank up: 3% at Novice, 5% at Qualified, 8% at Veteran and 15% at Master (was 15% at every rank).
- Improviser: when spare parts run out, their team gets a third week at an eighth of its speed before stopping (it used to never drop below half speed).
- Command Console: +3 Resolve for the whole lance on every action that builds Resolve (it gave nothing before).
- Small Cockpit: the first critical hit halves sensor and spotting range and lets heat injure the pilot, and the second kills the pilot (the first used to).
- A destroyed life support lets heat damage injure the pilot, as described.
- GN Condenser: 15% failure chance per turn (it was certain to fail).
- GN Particle Tank Tau Flight Mode: walk ×1.9 and run 2.85 times normal walk (was walk ×2.85 with a slower run).
- Sniper Mode on the GN Sniper Optics stops the Mech running, and Foot Locks cut running to a crawl, as intended.
- Ballistic FCS: the recoil reduction works.
- GN torso cockpit: head protection and bleeding immunity work.
- Zeus AC ammo loses its anti-air effects, which never worked.
### Fixed
- Aea and other tropical worlds show their climate instead of ERROR_TAG.
- Refit and work order times come from the Mech Bay forecast (an armour refit showed 97 days).
- The UNDERWEIGHT warning in the Mech Lab no longer overlaps other text.
- The Mech Bay cost setting changes missile install costs too.
- Pilot portraits stay on screen and clickable after you press Escape.
- Narc, iNarc, LRM Narc, Taser and Fluid ammo mark the target when they hit.
- The Weapon Mount, Enhanced Weapon Mount, Cooling Circuit, Compact Gyro and GN Particle Tank load again after you buy or salvage them.
- The MAD-GN and the GN-000 family use their own model's hardpoints.
- The GN Saber's Weapon melee option is no longer greyed out by a missing hand actuator.
- The Heavy Metal crate you get on day one no longer holds unfinished 99-ton LB-X autocannons, COILs or Infernos. Its LB-X packs now give the real LB-X with cluster ammo.
- The same 99-ton LB-X placeholders no longer turn up in loot or in starting background gear.
- Removed unfinished and unused parts: the placeholder sensors, the Permet System, and the Launcher and Aile Striker Packs with the parts that came with them.
- The side-torso blocks of XL engines and the linked halves of other parts (hand-held weapon grips, GN Field emitters and the like) no longer show up as separate salvage. The engines and main parts still drop.
- The Omni Gyro built into OmniMechs no longer drops as salvage.
- Salvage gives only the parts that were on the Mech. Equipment is never swapped for a random rare part, and a weapon can only come back as a maker variant of the same weapon.
- The Argo shows in the 3D system view again, with a stand-in model if its own can't load.
- The GN Bazooka's hand grip shows as GN Bazooka instead of HandHeld Rail Rifle, and survives a save and reload.
- Forty vehicle icons and the Coyotl portrait sit in the middle of their cards instead of low or high.
- Vehicles in the Mech Bay no longer show Heat Sinks, Slots or other Mech refit warnings. They still show damage and missing weapons or ammo.
- Store cards show the price you actually pay, with your reputation discount, matching the Buy window.
- Coming back to a system or reconnecting no longer repeats old chat lines.
- Arrival and departure notices no longer push chat out of a busy system.

## 0.5.20 · December 9, 2026

### New
- Co-op missions now come with the pack, so two careers can fly one mission together. No separate download is needed.
- Faction stores change their weapons and equipment every month. Inner Sphere and Periphery stores share their uncommon and rare gear, and Clan stores share theirs.
- Every vehicle has its own icon, including new ones for the Bandit hovercraft, Wheeled APC, Kokou and Mobile HQ.
- New line-art Mech portraits, including new Marauder and Marauder II portraits.
- The Leadership page shows what each post gives your company.
- Pilots who were with the company on day one are called founders in their service records.
- Redesigned unit cards in missions, with the faction emblem behind each card.
### Changed
- Enemy lances open with a light Mech and get heavier as difficulty rises to 10.
- Above difficulty 10, enemy lances keep getting heavier, up to four assault Mechs at 19 and 20.
- Variants of the BattleMaster, Cerberus, Hellion, Highlander, Longbow, Longshot and Mercury now share one 3D model each.
- The Mech Bay and unit panels show the same icon as the lance cards.
- Half ammo bins have their own names and are sold in stores.
- Starting C-Bills can be set to 2.0M, 1.75M, 1.5M, 1.25M or 750k.
- In co-op, the host now decides all damage, hits are matched by weapon, and enemy details come from the best sensor lock of any friendly unit.
- On the war map, a contract's third party must own or border the system, or be a mercenary company or pirates.
### Balance
- Mech Bay slot 5 now costs 350,000 C-Bills (7,500 upkeep, was 750,000 and 15,000), and slot 6 costs 750,000 (15,000 upkeep, was 2,250,000 and 30,000).
- Ammo boxes cost about 10 times a full refill, or 15 times for MG, rifle, Narc, rocket and plasma ammo.
- Nuke SRM ammo boxes weigh 1 t.
- Engine Cooling 3 and 4 are uncommon, 5 and 6 are advanced.
- Vehicles carry exactly one bin of ammo for each weapon that uses ammo. The Mars carries two Clan Streak SRM-6s.
### Fixed
- Weapons, upgrades, burning terrain and the ECM status show their icons again.
- The Naga II and Cronus CNS-3M show their own icons. The Copperhead, Tai-sho and Deimos use the icon of the Mech they are built on until they have art.
- The Hunchback HBK-4G-Gauss and Cronus CNS-3M use the hardpoints of their model.
- The Silver Bullet Gauss uses Heavy Gauss ammo.
- The Alsvin and Arvakr APCs appear for the same factions as other vehicles.
- The deployment window keeps its buttons when the report is long.
## 0.5.19 · December 3, 2026

### Fixed
- The Customize Company screen shows its Reset and Save buttons again, so a new company name can be saved.
- Opening the system view no longer marks the install as modified, so war missions count again.
## 0.5.18 · December 3, 2026

### New
- Shared Space is on. The system view shows chat and the other companies in the same system, with their plates.
## 0.5.17 · December 3, 2026

<!-- 0.5.17 covers six weeks of work (18 Oct to 3 Dec, 30 commits). Highlights only. -->

### New
- Company management adds provisions, crew, ship maintenance, a medical round and leadership posts. Turn it on or off with the GN Company Sim career setting.
- New career setting Starting Crew (Lean, Standard or Full).
- Every star system shows a planet picture that matches its climate, and capitals such as Terra, New Avalon and Luthien have their own.
- Stores are redesigned, with a black market, faction tabs for 41 factions and stock that depends on the world.
- SLDF rank insignia in the pilot service record.
- Melee weapons and shields work. The Sword, Mace, Vibroblades, Flail, Lance, Hatchet and Claws each have their own effect, and shields cut damage taken.
- The Partial Wing is a real part, with 125% jump range and extra heat sinking.
### Changed
- New damage and heat values for 120 weapons.
- Every part is tagged Standard, Uncommon, Advanced, Clan or GN, and stores stock by those tags.
- Star systems have new tags, capitals and trade hubs. Circinus is the only pirate capital.
- Careers load faster and the star map opens faster.
- Light, Tuned Light and Periphery XL engines can be salvaged and sold like the XL engine.
### Fixed
- GN Core's own fonts show on every install (before, only the author's install had them).
- Two in five Aurigan starts hung on the loading screen.
- Crit effects for actuators, gyro, engine, sensors and life support work again, and part bonus lines are back.
- Pilot quirks that did nothing now work, and every quirk describes its real effect.
- Players without a DLC no longer get GN Mechs and vehicles built on that DLC's models.
- The Supercharger, Forced Cooling System and Tuned Light Engine can be engaged and work as described.
- The Turkina TRK-B's targeting computer moves out of the head, and the Jenner JR7-D loses a duplicate engine core.