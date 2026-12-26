#!/usr/bin/env python3
"""Rating recalibration Dec 25 2026.

Model: old ratings were inflated (mean 81, 263 players 90+).
Piecewise-linear compression anchors old->new preserve ordering,
keep GOAT tier (98) and minnows, pull mid/elite down so 88+ is rare.
Individual evidence corrections applied BEFORE transform (old scale).
"""
import re, pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text()
ANCHORS = [(50,50),(55,54),(60,58),(65,63),(70,68),(75,72),(80,76),(82,78),
           (84,80),(85,81),(88,84),(90,86),(92,89),(94,91),(95,93),(96,94),(97,96),(98,98)]
def f(r):
    if r >= 99: return 99
    for (x1,y1),(x2,y2) in zip(ANCHORS, ANCHORS[1:]):
        if x1 <= r <= x2:
            return round(y1 + (y2-y1)*(r-x1)/(x2-x1))
    return r
# Evidence corrections, old scale (see README ratings model)
FIX = {"Le Cong Vinh":81, "Mokhtar Dahari":83, "Kiatisuk Senamuang":82,
 "Le Huynh Duc":80, "Nguyen Hong Son":79, "Pham Van Quyen":77,
 "Bhaichung Bhutia":79, "I M Vijayan":78, "Bambang Pamungkas":80,
 "Safee Sali":78, "Dollah Salleh":78, "Cristian Gonzales":78,
 "Phil Younghusband":77, "Monem Munna":73, "Alfaz Ahmed":73}
# Sunil Chhetri stays 82 old scale -> 78 new, above Cong Vinh 81->77
count = 0
def repl(m):
    global count; count += 1
    name, pos, rating, rest = m.group(1), m.group(2), int(m.group(3)), m.group(4)
    rating = FIX.get(name, rating)
    return f"{name}|{pos}|{f(rating)}|{rest}"
for section in ("CURRENT", "LEGENDS"):
    m = re.search(rf'(const {section}=`)(.*?)(`;)', s, re.S)
    body = re.sub(r'^([^|\n`]+)\|(GK|DF|MF|FW)\|(\d+)\|([^\n`]+)$', repl, m.group(2), flags=re.M)
    s = s[:m.start(2)] + body + s[m.end(2):]
# Attribute overrides: scale values >=80 with same curve; specific SHO fixes
s = s.replace('"Le Cong Vinh":{SHO:87}', '"Le Cong Vinh":{SHO:84}')
s = s.replace('"Sunil Chhetri":{SHO:85}', '"Sunil Chhetri":{SHO:87}')
m = re.search(r'(const OVERRIDES=\{)(.*?)(\};)', s, re.S)
body = re.sub(r':(\d+)', lambda mm: ':' + str(f(int(mm.group(1))) if int(mm.group(1)) >= 80 else int(mm.group(1))), m.group(2))
s = s[:m.start(2)] + body + s[m.end(2):]
# Sim calibration: compressed gaps would inflate upsets; divisor 17 -> 14.5
# Underdog win prob (incl pens ~draw/2): -2:38%, -3:33%, -5:23%, -8:11%, -10:6%
s = s.replace("(my.att-op.def)/17", "(my.att-op.def)/14.5")
s = s.replace("(op.att-my.def)/17", "(op.att-my.def)/14.5")
p.write_text(s)
print("players recalibrated", count)
