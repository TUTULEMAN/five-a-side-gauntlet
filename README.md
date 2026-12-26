# Five-a-Side Gauntlet

Pick a 5-a-side team from 8 FIFA 18-style cards and survive an infinite gauntlet. Boss fight every 5 rounds.

Play: https://tutuleman.github.io/five-a-side-gauntlet/

## Modes
- **Current** - active stars of today, every continent
- **Legends** - retired icons at their peak
- **All-Time** - both pools combined

1,554 cards total (926 current + 628 prime/legend cards, 12 prime twins) from 190 nations, including the partners and rivals the synergy system needs and a 240-player pack from lower-ranked populous football nations: Vietnam, India, Indonesia, Philippines, Thailand, Malaysia, China, Pakistan, Bangladesh, Nigeria, Kenya, Ethiopia, Tanzania, Uganda, Uzbekistan, Angola, Mozambique, DR Congo, Venezuela, Guatemala, Myanmar and Cambodia.

## How it works
- Start screen: pick a mode, enter a leaderboard name, press Play.
- Every round first shows who is coming next: the opponent five as FIFA 18-style cards. Boss rounds are flagged.
- Cards show overall and position top-left, nationality flag, club crest, recreated face in the shirt they are known for, name, and six ratings underneath (PAC/SHO/PAS/DRI/DEF/PHY, GK cards DIV/HAN/KIC/REF/SPD/POS). Shine scales with rating: bronze under 65 with no shine, silver 65-74 with a light sheen, gold 75-84, animated shine sweep at 85+, strongest glow and sweep at 90+. Icon-style cream for legends. Ratings are always on show, no hide mode.
- Then 8 slots are dealt in one row (1 GK, 2 DF, 2 MF, 3 FW). Tap a card to pick it; your five lines up in a row underneath. The next 3 rounds are layered translucent above the current row, furthest round faintest at the back, boss rounds flagged, so you can see who is coming. When you advance, the layers slide down and the next pool turns opaque as the current row disappears.
- Press Flip on your cards, or press any opponent card, and it flips over: playstyle (Finesse Shot, Rapid, Trickster, Incisive Pass, Bruiser, Far Reach and more), weak-foot stars, skill-move stars, preferred foot and work rates.
- Playstyle, weak foot and skill moves feed the sim: style mix lifts attack/creativity/defence, skill moves and weak foot raise scoring and assist odds, weak foot improves pass accuracy and penalties, GK styles raise saves.
- Synergies: 132 specific pairs. Brothers and family (Williams, Toure, Bellingham, Haaland father-son), iconic partnerships (Messi-Suarez, Son-Kane, Xavi-Iniesta, Ferdinand-Vidic), and feuds that drag a team down (Icardi-Maxi Lopez, De Bruyne-Courtois, Terry-Bridge, Benzema-Valbuena, Keane-Vieira). New links include the Vietnam engine, Thai combination, Garuda wall and Super Eagles flank. Same-club and same-nation links help too. Active links glow over your five: green arcs for synergies, red cracked lines for feuds, dotted gold/sky for same-club/same-nation. Forming a link pops a SYNERGY/FEUD banner with particles and its own sound; hovering a card previews the links it would form, and unpicked cards that would link pulse with a green or red outline.
- No goalkeeper? Your outfield keeper concedes far more, and with someone stuck back your attack scores less too.
- Matches are simulated: final score, goal timeline with scorers and assists, key passes, pass completion and accuracy, GK saves and clean sheets, and a match MVP. Draws go to penalties.
- Infinite ladder, one loss ends the run. Rounds 5, 10, 15 and on are boss fights against stacked fives, and every round gets harder.
- Menu button (top right, in game): resume, retry the run, leaderboard, or exit to start. No leaderboard clutter at the bottom while playing.
- Leaderboard: today, this week, this month, all time. Stored on your device (localStorage); a static page has no server, so there is no global board yet. Copy your result to challenge friends.
- Sound and haptics included, mutable: ElevenLabs-generated SFX embedded in the page (card flick, drop, flip, synergy chime, feud sting, kickoff whistle, goal roar, win/lose crowd, boss sting), with WebAudio tone fallback. Regenerate with `elevenlabs-sfx-gen.py` (reads the API key from Max's private key file, never committed).
- Type: Archivo Black display + Inter body, embedded latin subsets (OFL), so the single file works offline.

Single static `index.html`, no build step. Open it in a browser or serve the folder.

Fan-made game. Cards are FIFA 18-inspired; portraits and club crests are original stylised recreations (avatar option system: 16 face shapes, 7 eye shapes, 16 brow types including flat straight, tapered sword, slit and connected-inner, 6 lip types, 6 ear types, 10 smiles including gap-teeth/front-teeth/smirk/serious, 42 hairstyles including two-block, comma hair, waves, sponge twists, box braids and topknots, 19 skin tones with undertone variants, and 8 cheekbone treatments; 338 hand-assigned likeness overrides for recognizable current, legend and new-pack players, including diaspora players assigned individually, on top of audited skin/hair/beard and correlated nation-pool fallback with dedicated Southeast Asian and South Asian pools; club badges detailed for all 548 clubs the players belong to, with double-outline shields, ribbon banners carrying founding years, curved ring text with abbreviation and year on round badges, star rows up to 8, crown slots, two-tone charges and 100+ motif charges (lions, eagles, elephants, dragons, cannons, bound arrows, oak stumps, sailboats, torches, leopards, turtles, rhinos, rabbits, kirins, pandas, coffee beans, corn, monuments, Africa maps, bridges, sharks and angels), plus club aliases so spelling variants resolve to one badge; home jersey colours and patterns audited club by club for all 548 player clubs (stripes, hoops, halves, sash, checker, chevron, cross, diagonal halves and more)), not photos or official logo artwork. Not affiliated with EA, FIFA, any club, league or player.
