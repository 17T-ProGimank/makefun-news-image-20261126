# Methodology — news-image-20261126

## What this entry is

A one-page newspaper poster of **Thursday 26 November 2026** — a single
1024×1024 PNG (`entry.png`), produced by `render_poster.py` (Pillow +
DejaVu, run locally) and shipped by `main.py`, which only copies the
finished PNG. Layout: masthead ("THURSDAY 26 NOVEMBER 2026" + "40
STORIES · 7 REGIONS · EVERY FIGURE DATED + SOURCED") + 3 hero stories
with drawn scenes + 10 grid stories with drawn vector scenes + 14
text-only grid stories + 13 "Also on" stories + a pinned world map +
a numbers strip + a UTC timeline strip + a DATE CHECK box + a sources
footer. **40 distinct stories in total** (3 + 10 + 14 + 13 = 40).

## The event-date rule

A story belongs on this poster only if its event **happened on, or was
first reported on, Thursday 26 November 2026 in some timezone**,
verified against the source article's own body/dateline or a primary
wire — never against an aggregator listing date. Overnight items are
kept only when first reported on Thursday, and are labelled honestly:
the Gaza strikes (overnight into Thursday, reported Thursday) and the
Houthi Riyadh strike (Tue 24 Nov, condemned Thursday) both say so on
the poster. Stories whose true event date was not Thu 26 Nov were
dropped and are listed with their correct dates in the DATE CHECK box.
One pool slot was dropped in the final refresh as misdated (Air NZ
Heathrow slots — reported 23 Nov, not 26 Nov) and replaced by two
newly verified Thursday Africa items, so no filler was needed.

## The badge system

Four levels, shown as a chip on every illustrated story (heroes 1–3
and grid 4–13) plus a legend on the poster:

- **CONFIRMED** — verified by 2+ wires / primary sources.
- **OFFICIAL** — on the record (company, government, or court release).
- **REPORTED** — one outlet.
- **CLAIM** — one side says; not independently verified.

## Region split (sums to 40)

| Region | Count | Stories |
|---|---|---|
| North America | 7 | 1 NFL, 14 nor'easter, 15 Pentagon benefits, 16 Bitcoin ETFs, 17 US markets closed, 39 parade rerun, 40 Thanksgiving travel |
| Latin America | 2 | 8 Ecuador campaign, 18 Ecuador prisoner voting |
| Europe | 5 | 4 EU summit, 6 chess Game 3, 10 Europa League, 13 Europe stocks, 19 NATO Med |
| Middle East | 6 | 5 Hormuz, 7 Gaza, 20 OPEC+, 21 Houthi missiles, 22 Iraq court, 23 India condemns Riyadh strike |
| Africa | 2 | 11 Kenya Ebola facility, 24 Nigeria Tinubu |
| Asia | 13 | 2 Taiwan tariff, 3 Asia markets, 9 India Constitution Day, 12 tariff backlash, 25 BOK, 26 Kim, 27 Malaysia sues Google, 28 India–NZ Test, 29 Nepal AI detector, 30 BoJ Tamura, 31 Gor–ISRO, 32 India–Pakistan Games, 33 Taiwan deepfakes |
| Oceania | 5 | 34 RNZ cyber breach, 35 Tasmania greyhounds, 36 Air NZ baggage, 37 NZ election specials, 38 Australia tariffs |
| **Total** | **40** | 7 + 2 + 5 + 6 + 2 + 13 + 5 = 40 |

## The full 40-story list (source + event date + badge each)

### Heroes (1–3)

| # | Story | Source | Event date | Badge |
|---|---|---|---|---|
| 1 | Thanksgiving NFL — ALL THREE FINALS: Eagles stun Cowboys 39–38 on Elliott's 59-yd FG with 0:07 left (21-point comeback); Bills edge Chiefs 13–10 on Bass's 54-yd tying FG + 57-yd winner as time expired; Bears stun Lions 39–35 on Williams-to-Odunze with 3 seconds left | Sportradar play-by-play + final; theScore; NBC Sports; Buffalo Rumblings; AP (Bears–Lions) | Thu 26 Nov 2026 (finals land Fri 27 Nov ~00:40 / ~04:35 UTC) | CONFIRMED |
| 2 | Taiwan confident it keeps its 15% US tariff as partners hit back worldwide | Reuters (Taipei); AP (Hong Kong) | Thu 26 Nov 2026 | OFFICIAL |
| 3 | Asia markets rebound to CLOSES: Nikkei +0.9%, TAIEX +2.5%, KOSPI +0.3%, Hang Seng +1.2%, Shanghai flat | AP; Edge Consultancy Asia Market Wrap | Thu 26 Nov 2026 (closes) | CONFIRMED |

### Grid, illustrated (4–13)

| # | Story | Source | Event date | Badge |
|---|---|---|---|---|
| 4 | EU summit day 1 ends with NO deal on budget or €45bn Ukraine loan | AP; Bloomberg; kiprinform | Thu 26 Nov 2026 | REPORTED |
| 5 | Hormuz: Iran claims two tankers hit mines off Oman; Brent settles $96.57 | Reuters (Dubai); UKMTO; Morningstar / Dow Jones | Thu 26 Nov 2026 | CLAIM |
| 6 | Chess Game 3: Gukesh–Sindarov draw after a 60-move thriller; match level 1.5–1.5 | Chess.com; ChessBase India | Thu 26 Nov 2026, Geneva | CONFIRMED |
| 7 | Gaza: Israeli strikes kill nine overnight, including Hamas deputy education minister | Reuters (Cairo); CNN | Thu 26 Nov 2026 (overnight strikes into Thu) | REPORTED |
| 8 | Ecuador campaign ends Thu; silence + alcohol ban ahead of Sunday's vote | Rio Times / CNE | Thu 26 Nov 2026 | REPORTED |
| 9 | India marks Constitution Day — 77 years since adoption (26 Nov 1949) | Per pool r1 | Thu 26 Nov 2026 (annual) | OFFICIAL |
| 10 | Europa League Matchday 5: Milan fight back 4–2 at Olympiacos; Palace beat Real Sociedad 2–1 | UEFA.com; 101 Great Goals | Thu 26 Nov 2026, all 18 fixtures final | CONFIRMED |
| 11 | Kenya: High Court rules US-backed Ebola facility breached the constitution; works halted | Reuters (Nairobi); AP; The Eastleigh Voice | Thu 26 Nov 2026 | OFFICIAL |
| 12 | Tariff backlash: China, Japan, Singapore, EU protest Trump's new levies; truce extended | AP (Hong Kong); Bloomberg | Thu 26 Nov 2026 | OFFICIAL |
| 13 | Europe stocks rebound to closes: DAX +2.1%, FTSE +1.8%, STOXX 600 +1.8% | QNA (Brussels); Newsquawk | Thu 26 Nov 2026 (closes) | CONFIRMED |

### Grid, text-only (14–27)

| # | Story | Source | Event date | Badge |
|---|---|---|---|---|
| 14 | Nor'easter lashes the East Coast: high-wind + coastal-flood warnings Thu–Fri, gusts 40–50 mph | AP / NWS via iHeart | Thu 26 Nov 2026 | OFFICIAL |
| 15 | Pentagon denies survivor benefits to widow of US airman killed fighting Iran | SRK Bharat | Thu 26 Nov 2026 | REPORTED |
| 16 | Bitcoin ETFs record $4.71bn net outflow in Nov 2026 (BlackRock IBIT 88.5%) | SoSoValue via EventGraph | Thu 26 Nov 2026 | REPORTED |
| 17 | US markets closed Thu for Thanksgiving (Wed close: Dow 50,182.95 +0.33% — labelled Wed) | Per pool | Thu 26 Nov 2026 (scheduled; Wed figures labelled Wed) | CONFIRMED |
| 18 | Ecuador: prisoners without final conviction vote Thu 26 (CNE calendar) | CNE calendar via Cuenca Dispatch; Ecuador Informa | Thu 26 Nov 2026 | REPORTED |
| 19 | NATO sees no Mediterranean naval buildup | Breaking Defense | Thu 26 Nov 2026 | REPORTED |
| 20 | OPEC+ countdown: quota + capacity-audit summit Sun 29 Nov; Iraq presses to lift capacity estimate | FOSS / Reuters | Thu 26 Nov 2026 | REPORTED |
| 21 | Saudi-led coalition intercepts 2 Houthi ballistic missiles toward Riyadh + a cruise missile | QNA (Riyadh) | Thu 26 Nov 2026 | OFFICIAL |
| 22 | Iraq top court: Baghdad can deploy troops to secure borders in Kurdistan | Hatha Alyoum | Thu 26 Nov 2026 | REPORTED |
| 23 | India condemns Houthi Riyadh strike; 2 Indians injured (condemnation is the Thu event; strike was Tue 24) | SRK Bharat | Thu 26 Nov 2026 (condemnation; strike Tue 24) | REPORTED |
| 24 | Nigeria: Tinubu honours 25 victims of 5 Oct NAF crash — flats + ₦100m per military family | Voice of Nigeria; ThisDay; Trust Radio; presidency statement | Thu 26 Nov 2026 (memorial + package; crash 5 Oct) | OFFICIAL |
| 25 | Bank of Korea hikes to 3.25% Thu (+25bp, highest since Oct 2024); 2026 growth forecast raised to 3.9% | Yonhap | Thu 26 Nov 2026 | OFFICIAL |
| 26 | Kim calls for wider tactical-nuclear deployment (KCNA reported Thu 26; visit Wed 25) | Reuters | Thu 26 Nov 2026 (reported) | REPORTED |
| 27 | Malaysia sues Google for ~$146m | SRK Bharat | Thu 26 Nov 2026 | REPORTED |

### Also-on (28–40)

| # | Story | Source | Event date | Badge |
|---|---|---|---|---|
| 28 | India–NZ 2nd Test preview Thu (match starts Fri) | EIN Presswire | Thu 26 Nov 2026 | REPORTED |
| 29 | Nepal: six law students take university AI detector to Supreme Court; hearing Mon 30 Nov | Meridian No. 174 | Thu 26 Nov 2026 | REPORTED |
| 30 | BoJ hawk Tamura: rates must reach neutral "soon" — faster hikes, even 50bp, on the table | Reuters (Tokyo/Kofu); FXStreet; CNBC TV18 | Thu 26 Nov 2026 | OFFICIAL |
| 31 | US envoy Sergio Gor meets ISRO chief | SRK Bharat | Thu 26 Nov 2026 | REPORTED |
| 32 | India agrees in principle to send sports contingent to Pakistan for 2027 South Asian Games | SRK Bharat | Thu 26 Nov 2026 | REPORTED |
| 33 | Taiwan: BBC Verify — China-linked network behind 500+ AI deepfake videos targeting DPP | EventGraph | Thu 26 Nov 2026 | REPORTED |
| 34 | RNZ "continuing to manage attempted cyber breach" — Thu follow-up (breach itself Wed 25) | Down Under Voices | Thu 26 Nov 2026 (follow-up; breach Wed 25) | OFFICIAL |
| 35 | Tasmania greyhounds: premier reaffirms phase-out / no funding after 2029 | premier.tas.gov.au | Thu 26 Nov 2026 | OFFICIAL |
| 36 | Air NZ to step up carry-on baggage checks for summer | Tourism Ticker / RNZ | Thu 26 Nov 2026 | REPORTED |
| 37 | NZ election: special votes being counted Thu; official result Fri 27 Nov 14:00; ~399,365 specials | Per pool | Thu 26 Nov 2026 | REPORTED |
| 38 | Australia dodged Trump's latest tariffs | The Squiz | Thu 26 Nov 2026 | REPORTED |
| 39 | NBC airs 2025 parade rerun 08:30 ET Thu (postponed 100th parade) | Per pool | Thu 26 Nov 2026 | CONFIRMED |
| 40 | Thanksgiving travel: AAA 81.5m travellers; FAA 417,000 flights; waivers at 9 NE airports | Per pool | Thu 26 Nov 2026 | REPORTED |

## Distinct-count check

3 heroes + 10 illustrated grid + 14 text grid + 13 Also-on = **40
distinct stories**. No duplicates:

- The tariff announcement itself (#12, Wed 25 Nov) and the Thursday
  backlash to it (#2 hero, #12 grid) are two different events.
- The Hormuz mine claims (#5, Thu) and the Hormuz LNG-carrier mine
  claim in DATE CHECK (Wed 25 Nov) are two different days' claims.
- The Houthi Riyadh strike (Tue 24 Nov, DATE CHECK) and India's
  Thursday condemnation of it (#23) are a strike and a reaction.
- Chess Game 3 (#6, Thu) vs Game 2 (Wed 25 Nov, DATE CHECK) are
  different games; Game 4 is Sat 28 Nov.
- The two Ecuador items (#8 campaign ends, #18 prisoner voting) are
  two different operations on the same election calendar.

## "THE DAY IN NUMBERS" strip

Nikkei CLOSE +0.86% 57,499.16 · KOSPI CLOSE +0.29% 4,711.21 · TAIEX
CLOSE +2.50% 39,151.81 · Hang Seng CLOSE +1.19% 22,226.88 · Shanghai
CLOSE +0.01% 3,476.88 · DAX CLOSE +2.14% 25,231 · FTSE CLOSE +1.75%
10,609 · STOXX 600 CLOSE +1.8% 637.50 · Brent settle $96.57 +$1.96 ·
BOK 3.25% · Korea 2026 growth 3.9% · Taiwan tariff 15% kept · €45bn
EU loan — NO DEAL day 1 · Bears 39–35 Lions · Eagles 39–38 Cowboys ·
Bills 13–10 Chiefs · Chess 1.5–1.5 (60-move draw) · 18 Europa fixtures
· Milan 4–2 Olympiacos · Palace 2–1 Real Sociedad · Plzeň 4–0
Benfica · 81.5m Thanksgiving travellers · 399,365 NZ special votes ·
$4.71bn Bitcoin ETF Nov outflows · 9 killed in Gaza overnight ·
₦100m per NAF military family · 50-bed Kenya Ebola facility halted.

## "THE DAY IN UTC" — timeline strip (verified Thu times only)

| UTC | Event |
|-----|-------|
| ~01:00 | BoJ Tamura speech, Kofu (01:00 GMT) |
| ~01:00 | BOK decision (01:00 GMT) |
| 05:30 | TAIEX close |
| 06:00 | Nikkei close |
| 06:30 | KOSPI close |
| 07:00 | Shanghai close |
| 08:00 | Hang Seng close |
| ~08:38 | Kenya court ruling reported (11:38 EAT) |
| 13:30 | NBC parade rerun (08:30 ET) |
| ~13:57 | Reuters Gaza report (08:57 ET) |
| 14:00 | Chess Game 3 starts (15:00 CET) |
| ~15:31 | Tinubu memorial package announced (Abuja) |
| ~16:30 | Europe closes |
| evening | EU leaders end day 1 with no deal (Brussels) |
| 17:45 | Europa early window |
| 18:00 | NFL Bears–Lions kickoff (13:00 ET) |
| 20:00 | Europa late window |
| 21:30 | NFL Eagles–Cowboys kickoff (16:30 ET) |
| ~00:40 Fri | Eagles win 39–38 — Elliott 59-yd FG with 0:07 left |
| 01:20 Fri | Chiefs–Bills kickoff (20:20 ET Thu) |
| ~04:35 Fri | Bills win 13–10 — Bass 57-yd FG as time expired (54-yd tying FG, Q4 11:58) |

## DATE CHECK policy

The box lists stories left out because their event was **not** Thu
26 Nov 2026, with the correct date for each. The full excluded list
(in the working research file) includes, among others: the US tariffs
themselves announced Wed 25 Nov (USTR Section 301); the Hormuz
LNG-carrier mine claim reported Wed 25 Nov; the Houthi Riyadh strike
Tue 24 Nov; the DR Congo summons of Uganda's envoy Tue 24 Nov; Air NZ
missing all 434 Heathrow slots — allocation reported 23 Nov; Sanofi
buys Insmed $41bn, Russia claiming 699 drones down, the Shanghai
Politburo purge, and the TAIEX +8.99% rally — all Tue 24 Nov; Chess
Game 2 — Wed 25 Nov; Champions League Wed night — Wed 25 Nov; the
Macy's parade postponement announced Wed 25 Nov; and the "Eagles
28–23" / "Chiefs 27–24" Thanksgiving scores circulating from
sportscalendar.io — fabricated: at check time the Eagles game was in
Q2 and the Chiefs game had not kicked off. The "Cowboys 38–21 Eagles"
score is the Week 7 game (26–27 Oct), not Thursday.

## Honesty notes and cautions applied

- **NFL status — ALL THREE FINALS, verified Fri 27 Nov.** Bears–Lions
  FINAL 39–35 (AP). Eagles–Cowboys FINAL 39–38: the Eagles trailed
  31–10 in Q3 and 38–30 in Q4, then won on Jake Elliott's 59-yard field
  goal with 0:07 left (Sportradar final + play-by-play; corroborated by
  theScore and NBC Sports). Chiefs–Bills FINAL 13–10: Tyler Bass hit a
  54-yard FG at Q4 11:58 to tie 10–10, then a 57-yard FG as time expired
  after a partially blocked KC punt (Sportradar final; theScore; Buffalo
  Rumblings; NBC Sports). The poster draws all three finals. Any
  "Eagles 28–23" or "Chiefs 27–24" score found in search results is
  fabricated and was not used; "Cowboys 38–21 Eagles" is the Week 7 game
  (26–27 Oct), not Thursday.
- **Hormuz is a claims story.** The two-tanker mine strikes are
  Iran's claim (via Reuters/Tasnim); vessel identities and damage are
  unconfirmed, and UKMTO corroborates only an explosion near a
  tanker. The poster says "Iran claims" and the badge is CLAIM.
- **Market figures are CLOSING figures** throughout (Asia and Europe
  closes; the intraday snapshots from earlier in the day — Nikkei
  +1.3% intraday, TAIEX −4.8% intraday low — were replaced with the
  closes). Brent uses the Reuters / Dow Jones front-month settlement
  $96.57, not the Wed 25 Nov settlement $91.15.
- **Tariffs vs backlash:** the levies were announced Wed 25 Nov;
  Thursday's event is the partners' formal protests plus the
  US–China truce extension to 10 Jan 2027 — that is what the poster
  carries.
- **Gaza toll:** Reuters "at least 9" is used; the earlier unverified
  Al Jazeera item (timestamp 25 Nov, no second wire) was dropped.
- **Nigeria:** the crash itself was 5 Oct 2026; Thursday's event is
  the memorial service and the compensation announcement, and the
  poster line now carries the crash date ("25 victims of 5 Oct NAF
  crash") so the two are not confused.
- **Poster text trims:** a few poster lines shorten wording for fit
  (e.g. "Cowboys 21–10 Eagles (Q2)" for the in-progress game). No
  figure was changed by trimming.

## What could not be verified

- **Nothing outstanding on the NFL finals.** The two scores that were
  unverified at round-1 render time (Eagles–Cowboys, Chiefs–Bills) are
  now both verified finals — see the NFL note above. No story on the
  poster rests on an unverified score.
- **Hormuz (#5):** rests on the IRGC claim (via Reuters) plus the
  UKMTO explosion report. No tanker names, flags, owners, cargo, or
  casualty figures were given for the mine claims; the claims are
  unconfirmed. Carried with a CLAIM badge and the caveat stated on
  the poster.
- **Ecuador prisoner voting (#18):** the weakest LatAm slot, but now
  double-sourced on the date (CNE calendar via two outlets); no
  outcome figures published, so it is drawn as scheduled/held with
  no turnout number.
- **Single-outlet items (#8, #15, #16, #19, #20, #22, #27, #28, #29,
  #31, #32, #33, #36, #37, #38, #40):** carried with REPORTED badges.

## Build notes (how the poster was made)

`render_poster.py` renders `entry.png` with Pillow + DejaVu
(DejaVuSerif-Bold for the masthead and headlines, DejaVuSans for body
text). Every scene is drawn fresh with simple shapes — a football
stadium and scoreboard, a tariff document and flags, market bar and
line charts, a tanker and spiked mine, a chessboard, a ballot box, a
gavel, a podium — no copied assets. Scenes are painted onto a
temporary canvas and pasted into their boxes, so no scene can paint
outside its own frame. Text is wrapped by measurement, never by eye:
grid details use a wrapper that keeps the whole "· source" tag on one
line, and the numbers strip, timeline, and Also-on lines were all
measured to fit their columns before the final render. The map is a
simplified equirectangular world (rough continent polygons) with pins
at the stories' real coordinates. The edition timestamp in the
masthead and footer is the render time in UTC.

## Verification record

- SHA-256 of committed `entry.png`: `3c3d8ab1c3e65027e5e532dfc8d3ebd0bdab7c7241d2c88e198cfebde67339e2`
- Size of committed `entry.png`: `186085` bytes (1024×1024 pixels)
- Two-run byte-compare (`MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py`
  and `/tmp/out2` from the entry dir, then compare): `PASS — both runs byte-identical (cmp clean), and both SHA-256s match the committed entry.png`

Checks run before submission:

1. Two independent runs of `main.py` produce byte-identical `entry.png`
   files, and the SHA-256 matches the committed `entry.png`.
2. `entry.png` is 1024×1024 pixels.
3. `entry.png` is under 1 MiB (< 1,048,576 bytes).
4. Distinct stories counted on the poster = 40; region tabs sum to 40.
5. Every figure on the poster matches a figure in this document; every
   story's event date is Thu 26 Nov 2026 under the event-date rule
   above (or labelled honestly as reported-Thu where it was an
   overnight event).
6. The poster was viewed at full size and in zoomed crops (heroes,
   grid, map, DATE CHECK): all 40 numbers legible, no text overlaps,
   DATE CHECK legible, map pins correct, badges readable.

## Sources index (primary, in brief order)

AP; Reuters; theScore / ChicagoBears.com; Sportradar; Edge
Consultancy; Bloomberg; kiprinform; UKMTO; Morningstar / Dow Jones;
Chess.com; ChessBase India; CNN; Rio Times / CNE; UEFA.com; QNA;
Newsquawk; Yonhap; Voice of Nigeria; ThisDay; Trust Radio; NWS;
SoSoValue / EventGraph; Breaking Defense; FOSS; Hatha Alyoum; SRK
Bharat; EIN Presswire; Meridian; FXStreet; CNBC TV18; Down Under
Voices; premier.tas.gov.au; Tourism Ticker / RNZ; The Squiz.
