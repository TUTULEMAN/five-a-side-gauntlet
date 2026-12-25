# Five-a-Side Gauntlet

Pick a 5-a-side team from 8 FIFA 18-style cards and survive an infinite gauntlet. Boss fight every 5 rounds.

Play: https://tutuleman.github.io/five-a-side-gauntlet/

## Modes
- **Current** - active stars of today, every continent
- **Legends** - retired icons at their peak
- **All-Time** - both pools combined

1,012 players total, including the partners and rivals the synergy system needs.

## How it works
- Start screen: pick a mode, enter a leaderboard name, press Play.
- Every round first shows who is coming next: the opponent five as FIFA 18-style cards. Boss rounds are flagged.
- Cards show overall and position top-left, nationality flag, club crest, recreated face in the shirt they are known for, name, and six ratings underneath (PAC/SHO/PAS/DRI/DEF/PHY, GK cards DIV/HAN/KIC/REF/SPD/POS). Shine scales with rating: bronze under 65 with no shine, silver 65-74 with a light sheen, gold 75-84, animated shine sweep at 85+, strongest glow and sweep at 90+. Icon-style cream for legends. Ratings are always on show, no hide mode.
- Then 8 slots are dealt in one row (1 GK, 2 DF, 2 MF, 3 FW). Tap a card to pick it; your five lines up in a row underneath. The next round's 8 sit translucent on top of the current row, and when you advance they slide down and turn opaque as the current row disappears.
- Press Flip on your cards, or press any opponent card, and it flips over: playstyle (Finesse Shot, Rapid, Trickster, Incisive Pass, Bruiser, Far Reach and more), weak-foot stars, skill-move stars, preferred foot and work rates.
- Playstyle, weak foot and skill moves feed the sim: style mix lifts attack/creativity/defence, skill moves and weak foot raise scoring and assist odds, weak foot improves pass accuracy and penalties, GK styles raise saves.
- Synergies: 122 specific pairs. Brothers and family (Williams, Toure, Bellingham, Haaland father-son), iconic partnerships (Messi-Suarez, Son-Kane, Xavi-Iniesta, Ferdinand-Vidic), and feuds that drag a team down (Icardi-Maxi Lopez, De Bruyne-Courtois, Terry-Bridge, Benzema-Valbuena, Keane-Vieira). Same-club and same-nation links help too. Active synergies and feuds are shown by name, never by number.
- No goalkeeper? Your outfield keeper concedes far more, and with someone stuck back your attack scores less too.
- Matches are simulated: final score, goal timeline with scorers and assists, key passes, pass completion and accuracy, GK saves and clean sheets, and a match MVP. Draws go to penalties.
- Infinite ladder, one loss ends the run. Rounds 5, 10, 15 and on are boss fights against stacked fives, and every round gets harder.
- Menu button (top right, in game): resume, retry the run, leaderboard, or exit to start. No leaderboard clutter at the bottom while playing.
- Leaderboard: today, this week, this month, all time. Stored on your device (localStorage); a static page has no server, so there is no global board yet. Copy your result to challenge friends.
- Sound and haptics included, mutable.

Single static `index.html`, no build step. Open it in a browser or serve the folder.

Fan-made game. Cards are FIFA 18-inspired; portraits and club crests are original stylised recreations (avatar option system: 8 face shapes, 7 eye shapes, 7 brow types, 6 lip types, 6 ear types, 10 smiles including gap-teeth/front-teeth/smirk/serious, 26 hairstyles; 201 hand-assigned likeness overrides for recognizable current and legend players on top of audited skin/hair/beard, correlated nation-pool fallback for the rest; club badges detailed for all 225 clubs with double-outline shields, ribbon banners, founding years, star rows, crown slots, ring badges, monogram charges and 60+ distinct motif charges (lions, eagles, elephants, dragons, cannons, bound arrows, oak stumps and more), with 168 club tuples corrected against real badge colours/shapes/patterns; home jersey colours and patterns audited club by club for all 225 clubs (stripes, hoops, halves, sash, checker, chevron, cross, diagonal halves and more)), not photos or official logo artwork. Not affiliated with EA, FIFA, any club, league or player.
