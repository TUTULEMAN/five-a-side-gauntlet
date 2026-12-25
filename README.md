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
- Cards show overall and position top-left, nationality flag, club crest, recreated face in the shirt they are known for, name, and six ratings underneath (PAC/SHO/PAS/DRI/DEF/PHY, GK cards DIV/HAN/KIC/REF/SPD/POS). Gold, silver under 75, icon-style for legends, shiny rare at 90+. Ratings are always on show, no hide mode.
- Then 8 slots are dealt (1 GK, 2 DF, 2 MF, 3 FW). Tap a card to pick it.
- Press Flip on your cards, or press any opponent card, and it flips over: playstyle (Finesse Shot, Rapid, Trickster, Incisive Pass, Bruiser, Far Reach and more), weak-foot stars, skill-move stars, preferred foot and work rates.
- Playstyle, weak foot and skill moves feed the sim: style mix lifts attack/creativity/defence, skill moves and weak foot raise scoring and assist odds, weak foot improves pass accuracy and penalties, GK styles raise saves.
- Synergies: 122 specific pairs. Brothers and family (Williams, Toure, Bellingham, Haaland father-son), iconic partnerships (Messi-Suarez, Son-Kane, Xavi-Iniesta, Ferdinand-Vidic), and feuds that drag a team down (Icardi-Maxi Lopez, De Bruyne-Courtois, Terry-Bridge, Benzema-Valbuena, Keane-Vieira). Same-club and same-nation links help too. Active synergies and feuds are shown by name, never by number.
- No goalkeeper? Your outfield keeper concedes far more, and with someone stuck back your attack scores less too.
- Matches are simulated: final score, goal timeline with scorers and assists, key passes, pass completion and accuracy, GK saves and clean sheets, and a match MVP. Draws go to penalties.
- Infinite ladder, one loss ends the run. Rounds 5, 10, 15 and on are boss fights against stacked fives, and every round gets harder.
- Leaderboard: today, this week, this month, all time. Stored on your device (localStorage); a static page has no server, so there is no global board yet. Copy your result to challenge friends.
- Sound and haptics included, mutable.

Single static `index.html`, no build step. Open it in a browser or serve the folder.

Fan-made game. Cards are FIFA 18-inspired; portraits and club crests are original stylised recreations (audited skin/hair/beard/accessories for recognizable players, correlated nation-pool fallback for the rest; crest colours, shapes, patterns, motifs and abbreviations recreated for all 225 clubs), not photos or official logo artwork. Not affiliated with EA, FIFA, any club, league or player.
