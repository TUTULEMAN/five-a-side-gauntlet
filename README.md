# Five-a-Side Gauntlet

Pick a 5-a-side team from 8 player cards and survive an infinite gauntlet. Boss fight every 5 rounds.

Play: https://tutuleman.github.io/five-a-side-gauntlet/

## Modes
- **Current** - active stars of today, every continent
- **Legends** - retired icons at their peak
- **All-Time** - both pools combined

1,554 cards total (926 current + 628 prime/legend cards, 12 prime twins) from 190 nations, including the partners and rivals the synergy system needs and a 240-player pack from lower-ranked populous football nations: Vietnam, India, Indonesia, Philippines, Thailand, Malaysia, China, Pakistan, Bangladesh, Nigeria, Kenya, Ethiopia, Tanzania, Uganda, Uzbekistan, Angola, Mozambique, DR Congo, Venezuela, Guatemala, Myanmar and Cambodia.

## How it works
- Start screen: pick a mode, enter a leaderboard name, press Play.
- Every round first shows who is coming next: the opponent five as player cards. Boss rounds are flagged.
- Cards show overall and position top-left, nationality flag, club crest, recreated face in the shirt they are known for, name, and six ratings underneath (PAC/SHO/PAS/DRI/DEF/PHY, GK cards DIV/HAN/KIC/REF/SPD/POS). Shine scales with rating: bronze under 65 with no shine, silver 65-74 with a light sheen, gold 75-84, animated shine sweep at 85+, strongest glow and sweep at 90+. Icon-style cream for legends. Ratings are always on show, no hide mode.
- Then 8 slots are dealt in one row (1 GK, 2 DF, 2 MF, 3 FW). Tap a card to pick it; your five appears in the left box, with Kick off under it. Carryover rule: the 5 you pick are replaced next round, and the 3 you did not pick stay in their slots (marked STAYS once your five is set), so leaving a star out is a real trade-off. The translucent layers above the row preview the 5 incoming replacement cards for each of the next 3 rounds, furthest round faintest at the back, boss rounds flagged.
- Press Flip on your cards, or press any opponent card, and it flips over: playstyle (Finesse Shot, Rapid, Trickster, Incisive Pass, Bruiser, Far Reach and more), weak-foot stars, skill-move stars, preferred foot and work rates.
- Playstyle, weak foot and skill moves feed the sim: style mix lifts attack/creativity/defence, skill moves and weak foot raise scoring and assist odds, weak foot improves pass accuracy and penalties, GK styles raise saves.
- Synergies: 344 specific pairs (223 positive, 121 feuds). Brothers and family (Williams, Toure, Bellingham, Haaland father-son), iconic partnerships (Messi-Suarez, Son-Kane, Xavi-Iniesta, Ferdinand-Vidic), and feuds that drag a team down (Icardi-Maxi Lopez, De Bruyne-Courtois, Terry-Bridge, Benzema-Valbuena, Keane-Vieira). New links include the Vietnam engine, Thai combination, Garuda wall and Super Eagles flank. Same-club and same-nation links help too. Active links glow over your five: green arcs for synergies, red cracked lines for feuds, dotted gold/sky for same-club/same-nation. Forming a link pops a SYNERGY/FEUD banner with particles and its own sound; hovering a card previews the links it would form, and unpicked cards that would link pulse with a green or red outline.
- No goalkeeper? Your outfield keeper concedes far more, and with someone stuck back your attack scores less too.
- Matches are simulated: final score, goal timeline with scorers and assists, key passes, pass completion and accuracy, GK saves and clean sheets, and a match MVP. Draws go to penalties.
- Infinite ladder, one loss ends the run. Rounds 5, 10, 15 and on are boss fights against stacked fives, and every round gets harder.
- Menu button (top right, in game): resume, retry the run, leaderboard, or exit to start. No leaderboard clutter at the bottom while playing.
- Accounts: create a local album account (username + PIN, salted SHA-256) on the start screen. Accounts, collection, badges and leaderboard runs live on this device only (localStorage); a static page has no server, so there is no sync or global board yet. Guest play collects nothing.
- Collection: every player in your five at kickoff is added to your album (prime and current versions collect separately). Flip any card and the back shows "Collected xN" or "Not collected yet"; collected cards also get a star stamp on the front. Profile shows searchable collection plus counts.
- Badges: exactly 100 to earn - first signing, collection milestones to complete album, nations to 190, galacticos (88+), ultimate/apex, round 5/10/25/50/100 surpassed, boss wins, goals, clean sheets, synergies/feuds formed, perfect fives, and icon badges (Messi, Ronaldo, Pele, Maradona, Quang Hai...). Unlock toasts pop in game.
- Leaderboard: today, this week, this month, all time. Runs save under your account name when logged in, your rows highlighted. Copy your result to challenge friends.
- Sound and haptics included, mutable: ElevenLabs-generated SFX embedded in the page (card flick, drop, flip, synergy chime, feud sting, kickoff whistle, goal roar, win/lose crowd, boss sting), with WebAudio tone fallback. Regenerate with `elevenlabs-sfx-gen.py` (reads the API key from Max's private key file, never committed).
- Type: Archivo Black display + Inter body, embedded latin subsets (OFL), so the single file works offline.

Single static `index.html`, no build step. Open it in a browser or serve the folder.

Portraits and club crests are original stylised recreations, not photos or official logo artwork.

## Ratings model (recalibrated Dec 25, 2026)
Old ratings were inflated (mean 81, 263 players 90+). All 1,554 cards were
recalculated with a piecewise-linear compression (anchors old->new:
60->58, 70->68, 75->72, 80->76, 84->80, 88->84, 90->86, 92->89, 95->93,
98->98), preserving order, keeping GOATs at 98 and minnows near the floor,
making 88+ elite rare for current players (19 of 926). Script:
ratings-recalibration-dec25.py. Evidence corrections before transform:
Sunil Chhetri (157 caps, 95 India goals) now 78, above Le Cong Vinh
(83 caps, 51 goals) 77; Mokhtar Dahari 79, Kiatisuk 78, and other
SE/South Asia regional icons dropped out of the top-5-league tier.
Match sim (retuned Dec 25 late, Max: underdogs were winning too much):
lambda base 2.9, divisor 11 (was 2.7 / 14.5). Audited with 30,000 random
fives through the real simulate(): +2 rating wins about 68%, +3 about
77%, +5 about 89%; a team 3 weaker still wins about 21%, 5 weaker about
9%. Higher rated is a much stronger favourite, upsets still happen.
Carryover audit: 0 failures over 40 rounds x 3 modes (unpicked 3 stay in
slot, picked 5 replaced by the previewed incoming five, no duplicates
across pool/opponent/upcoming). Best-five minus opponent with carryover:
about +2 to +3.5 in normal rounds, about +1.0 at the round 5/10 bosses,
about 0 at round 15.
Deal curve recalibrated to new scale: bases Current 71 / Legends 78 /
All-Time 73, slope 0.85 then 0.4 after round 10, boss bump +2.0 (was
+3.4 triple-stack), boss opponent target +0.5 (was +1.8), caps per mode
92.5/95.5/94.5. Simulated best-five minus opponent: R1 about +3 to +4.6,
R5 boss about -0.7 to -0.1, R15 boss about -2.4 to -1.4.

## Avatars v4 (Dec 25, 2026)
Preset system expanded append-only: 37 hair colours (natural, grey, dyed with dark roots), 16 finishes (balayage, ombre, frosted tips, money piece, split dye, grey temples...), 12 textures (straight/wavy/curly/coily/locs/braids/twists/slick), 20 beard/moustache shapes (stubble to walrus, chin strap, patchy, mutton chops) with 8 tones incl. salt-and-pepper, iris codes to 12 plus eye detail, brow shapes to 23 plus brow detail, skin undertones and marks. Fallback rolls are deterministic and conditioned on era/pool/skin/style; impossible combos are coerced. Likeness audit applied for 82 current stars and 89 legends/global icons; prime/current twins are era-keyed so prime Messi and current Messi differ. Audit harness: `avatar-swarm-dec25/04-avatar-audit.mjs` (1,554/1,554 render clean). Match start plays one ElevenLabs referee whistle, full time plays two.
