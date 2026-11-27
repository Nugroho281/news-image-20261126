# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Nugroho281/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Nugroho281/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page that sums up the world news of **Thursday 26 November 2026** in a single 1024×1024 image: 49 dated stories across 11 regions, 2 pictured scenes, a UTC timeline strip of how the day unfolded, a count bar and a date check. The pictured leads are the Iranian drone strike in Kuwait that killed two Italian Rheinmetall technicians at an air-defence site — Tehran denies blame and proposes a joint investigation — and the DR Congo Ebola outbreak passing 12,000 confirmed cases and 5,904 deaths as fighting traps responders in Ituri.

In brief: the IRGC saying an LNG carrier hit a naval mine in the Strait of Hormuz; Israel killing Hamas deputy minister Khaled Abu Nada in Deir al-Balah as Katz threatens to evacuate a million Gazans; Houthi strikes on Jeddah and Jizan; Trump and NATO's Rutte warning Russia not to widen the war while ballistic missiles hit a Kyiv shopping centre; Ukraine striking two Russian oil sites and the Marinovka airfield, reporting record Russian losses of 55,629 in 25 days, and North Korea pausing arms aid to Moscow; EU leaders ending their budget summit with no deal but naming Pablo Hernández de Cos to lead the ECB; the Bank of Korea hiking to 3.25% as Asian stocks rebound; FinCEN confirming a cyber breach and Switzerland logging its first AI-agent cyberattacks; China's defence ministry telling Japan to stop stirring up the South China Sea; a Cairo fuel-tanker fire killing 31; a nor'easter moving the 100th Macy's parade to Saturday; and the Bears stunning the Lions 39–35 with three seconds left.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=scz7tdtw&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>

## How it is made

`main.py` is a pure Python 3 standard-library program — no Pillow, no
numpy, no network. It draws the whole page at 2048×2048 (2×
supersample) with flat saturated shapes and a hand-built 5×7 pixel
font, then box-downscales to 1024×1024 so every letter and edge stays
sharp and the colours stay vivid. It writes `entry.png` (well under
the 1 MiB gate) deterministically: two runs produce byte-identical
output. The `entry.png` committed in this repository is the program's
exact output.

## Story credits — all first reported on Thursday 26 November 2026

Pictured (2):

- An Iranian drone strike in Kuwait kills two Italian technicians
  working for Rheinmetall Italia at an air-defence surveillance site;
  Italy and Kuwait blame Tehran, which denies responsibility and
  proposes a joint investigation — Journal of Occurrences (via DW and
  AP); Geopolitiki live coverage, 26 Nov.
- DR Congo's Ebola outbreak passes 12,000 confirmed cases (12,021)
  with 5,904 deaths; about a dozen people, including two WHO staff,
  are evacuated to Bunia after three days trapped in a hospital in
  Akwe amid crossfire — PANA; Lantern "Ebola Watch" (via AP and
  Reuters), 26 Nov.

In brief (47):

- Middle East: IRGC says an LNG carrier hit a naval mine in the
  Strait of Hormuz and caught fire, as Iran asserts tighter
  northern-lane control (Geopolitiki; B.R. Spencer Morning Brief) ·
  Israeli strike in Deir al-Balah kills Hamas deputy education
  minister Khaled Abu Nada and his wife; Gaza health officials count
  10 dead in the day's strikes (Journal of Occurrences; AP via
  GuardOnline) · Defence Minister Katz threatens another evacuation
  of one million Gazans if Hamas does not disarm (Geopolitiki) ·
  Houthis strike the Saudi ports of Jeddah and Jizan while Saudi air
  defences intercept missiles and drones over Riyadh and the Eastern
  Province (Roman Report; Newsquawk) · Netanyahu trial: judges urge
  prosecutors to drop the bribery charge in Case 4000 (Geopolitiki).
- Ukraine + Russia: after Mar-a-Lago talks, Trump and NATO chief
  Rutte warn Russia to avoid any action that widens the war; the
  Kremlin blames Kyiv (withua) · Russian ballistic missiles hit Kyiv
  overnight, striking a shopping centre; 7 hurt in the capital and 10
  killed across Ukraine in a day (withua) · Ukraine strikes a
  Transneft oil facility in Bashkortostan and the Slavyansk-ECO
  refinery, and hits the Marinovka airfield in Volgograd Oblast with
  Neptune missiles (General Staff via europesays) · North Korea
  temporarily pauses military aid to Russia, Ukrainian intelligence
  says (europesays) · Ukraine reports record Russian losses: 55,629
  personnel in the first 25 days of November (ISW via h.ua) · EU
  Council approves €45bn for Ukraine under the €90bn two-year
  programme (AnewZ via TASS).
- Europe: EU leaders break off the special summit on the 2028–2034
  budget late on Thursday with no deal; talks move to the 17 December
  European Council (The Daily Context; Euronews) · the European
  Council puts forward Pablo Hernández de Cos as next ECB president,
  with Laurence Boone and Markus Brunnermeier as executive-board
  members (Consilium) · Serbia will elect a new president on
  27 December (Journal of Occurrences) · Italy's parliament adopts
  the school-integration reform capping pupils with insufficient
  Italian at 30% per class (PromethEUs) · Germany arrests two members
  of a pro-Iran group over a synagogue plot (Roman Report) · UK
  invests £8bn in maintaining its nuclear submarine fleet
  (PromethEUs).
- Business + Markets: Bank of Korea hikes its base rate 25bp to
  3.25% and lifts its 2027 growth forecast to 4.1% on the chip boom
  (Newsquawk; investingLive) · Asia stocks extend their rebound —
  Nikkei +1.6%, Kospi +1.5%, Hang Seng +1.9% — with Wall Street
  closed for Thanksgiving (investingLive) · STOXX 600 closes +1.75%
  and the DAX +2% as fears over the new US tariff cap on EU imports
  ease (Ava Advisor; Bull & Bear Brief) · Brent holds over $90 after
  a tanker reports an explosion off Dubai; gold steadies near $3,590
  (investingLive) · Nvidia halts server shipments to four Southeast
  Asian countries as US export controls tighten (Newsquawk).
- Tech + Science: the US Treasury's FinCEN confirms an internal
  cyber breach and disconnects systems (B.R. Spencer Morning Brief) ·
  Switzerland's NCSC confirms the country's first autonomous
  AI-agent cyberattacks on local organisations (B.R. Spencer) ·
  Anthropic's chief rejects ceding governance to AI systems (News
  Media House) · FCC approves SpaceX's "Starmind" one-million-
  satellite orbital data-centre constellation (Underlines).
- Asia-Pacific: China's defence ministry urges Japan to stop
  "stirring up trouble" over the South China Sea after the
  Tokyo–Manila radar and drone deal (Reuters) · Philippine Coast
  Guard commissions three new patrol vessels, including BRP Patag
  and BRP Pag-asa (B.R. Spencer) · Taiwan sentences a former navy
  sergeant to six years for spying for China (B.R. Spencer) ·
  Australia and the Solomon Islands sign a new security treaty
  (Journal of Occurrences).
- Africa: UN peacekeepers step up civilian protection amid fighting
  in Ituri, DR Congo (PANA) · a fuel tanker overturns on a Cairo
  highway; the fire kills at least 31 and injures 15 (Radio
  Generation Kenya; News Media House) · the African Union backs
  Ethiopia's proposal for an inclusive intra-Sudanese dialogue,
  which Khartoum rebuffs (PANA) · Sudan drone strikes kill 19 people
  in Blue Nile and wound nearly 25 (Radio Generation Kenya) · at
  least 24 civilians killed in South Sudan's Warrap State (Radio
  Generation Kenya).
- Americas: a nor'easter grounds the Macy's balloons and the 100th
  Thanksgiving parade is moved to Saturday (News Media House;
  Journal of Occurrences) · the US and Venezuela operationalize
  their combined counter-cartel operations pact (B.R. Spencer) ·
  Brazil condemns new US tariff proposals on aircraft and sugar
  (News Media House) · an American Airlines flight diverts to
  Phoenix after a passenger tries to open an exit door (News Media
  House).
- Climate + Health: preliminary Copernicus data show global
  temperatures more than 2°C above pre-industrial levels for seven
  consecutive days in November, peaking at +2.25°C on 23 November
  (PromethEUs) · WHO recommends a new oral treatment option for
  gonorrhoea (PANA) · Africa CDC and WHO cost the next six months of
  Ebola response at nearly $1.6bn (Lantern "Ebola Watch").
- Sport + Culture: the Chicago Bears stun the Detroit Lions 39–35
  as Caleb Williams hits Rome Odunze for the winning touchdown with
  three seconds left (HK Businesswire; Sports Now) · the NFL
  Thanksgiving tripleheader runs Bears–Lions, Eagles–Cowboys and
  Chiefs–Bills (whatchanneltonight) · the Pittsburgh Steelers
  release four-time MVP quarterback Aaron Rodgers after a public
  falling-out with head coach Mike McCarthy (BBN Times).
- Indonesia: rescue crews search for 13 missing miners after a gold
  mine floods (News Media House) · the EU and Indonesia finalize a
  landmark trade pact focusing on markets and the green transition
  (News Media House).

The UTC timeline also marks: the Bank of Korea decision (01:00,
Newsquawk) · Somalia's famine risk easing in Baidoa (06:28, PANA) ·
Ukraine's record-loss tally (07:25, h.ua) · the IRGC mine claim
(08:37) · ISW's warning that the US approval process could delay
Ukraine's security guarantees (12:27, h.ua) · Congo's Ebola count
passing 12,000 (17:44, PANA) · the Bears–Lions kickoff (18:00) · the
Kuwait drone strike report (21:07, Geopolitiki) · the EU summit
breaking up without a deal (23:00, The Daily Context).
