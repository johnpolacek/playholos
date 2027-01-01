# Holos · Research

Last updated: January 1, 2027.

Every source the game rests on, grouped by the question it answers. Each entry says what it found, why it matters to Holos, and where the design uses it. The rules are in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md). The atlas’s own data sources (ephemeris, star catalogs, galaxies) are in the [README’s scientific scope](README.md#scientific-scope) and the `data/*/README.md` files.

**Keeping it current.** Every Q&A round adds the sources it used. A newer result never deletes an older one: the older entry is marked *superseded* and points to the newer. The watch list at the end holds results the design is waiting on.

**Status.** *Published*: peer reviewed. *Preprint*: posted, not yet reviewed. *Preliminary*: a talk or press release, no paper yet. *Study*: an engineering concept, not a demonstration. *Reference*: a compiled secondary source. Check the primary before relying on a number.

## Hearing technology by radio

- **[Loeb and Zaldarriaga 2007](https://arxiv.org/abs/astro-ph/0610377)** · Published, JCAP.
  - Earth’s strongest steady leakage is military radar: about ten early-warning transmitters near 400 MHz, about 2×10⁸ W each, a hundred times more along the beam. A month’s stare hears it to about 23 pc with a small low-frequency array and about 200 pc with the SKA. A long listen recovers the planet’s day and orbit from the shifting pitch.
  - Matters: physics lets every neighbor within 50 ly hear Earth, and what it hears is enough to aim at.
  - Used: v2 [Earth’s loud past](HOLOS_GAME_CONCEPT.md#earths-loud-past). v1 “Why Earth hears none of it today”.
- **Saide, Garrett and colleagues, airport and military radar** · Preliminary, [RAS National Astronomy Meeting, July 2025](https://ras.ac.uk/news-and-press/research-highlights/how-airports-heathrow-and-gatwick-could-help-aliens-spot-earth) ([summary](https://www.sci.news/astronomy/civilian-military-radar-leakage-alien-civilizations-14055.html)).
  - Airport radars worldwide add up to about 2×10¹⁵ W. A dish like Green Bank’s could hear them to about 200 ly. Military radars sweep past an observer like a lighthouse, peaking near 10¹⁴ W, and look clearly artificial. Modeled from Barnard’s Star, HD 48948, HD 40307, AU Microscopii, HD 216520 and LHS 475.
  - Matters: a brief survey observation of Sol may be enough to hear Earth. It raised v2’s sample odds.
  - Used: v2 Earth’s loud past. On the watch list: the full paper sets the observing times.
  - Rechecked 2026-11-07: still not posted. Garrett’s four 2026 arXiv papers don’t include it, and arXiv 2605.10212 still cites it as in preparation.
- **[Saide, Garrett and Heeralall-Issur 2023](https://academic.oup.com/mnras/article/522/2/2393/7028804)** · Published, MNRAS.
  - Cell towers leak about 4 GW at peak, periodic and direction dependent. A Green Bank-class dish could not hear it within 10 ly.
  - Matters: broadband leakage alone doesn’t give a world away. Basis for v1’s faint hum.
  - Its authors dispute that Earth is going radio quiet on its own: strong broadcast towers fade, but phones, radars and satellites replace them ([SETI Institute summary](https://www.seti.org/news/can-et-detect-us/)).
  - Used: v2 Earth’s loud past. v1 “A world’s hum can be heard”. v2 [Quieting Earth’s radars](HOLOS_GAME_CONCEPT.md#quieting-earths-radars): a fade is the Will’s choice, not the default path.
- **[Sheikh et al. 2025, Earth detecting Earth](https://arxiv.org/abs/2502.02614)** · Published, AJ.
  - Earth’s detectable signatures, seen with present-day Earth instruments, span 13 orders of magnitude. Planetary radar reaches a thousand times farther than the best non-radio signature.
  - Matters: radio, not heat or air, is how worlds like Earth are found first.
  - Used: v2 Earth’s loud past. v1 “Why Earth hears none of it today”.
- **[Space-Based Infrared System](https://www.ssc.spaceforce.mil/Newsroom/Article/3124862/sbirs-geo-6-launch-closes-out-two-decades-of-progress-in-missile-warning-tracki)** · US Space Force release, 2022.
  - Six infrared satellites in high orbit, with others, detect and track missile launches anywhere on Earth by their heat. A successor, Next-Gen OPIR, is being built.
  - Matters: Earth’s loudest radars watch for the same launches. Warning by heat from orbit gives a Mind a way to retire them. That they could be retired is this project’s inference, not the source’s.
  - Used: v2 [Quieting Earth’s radars](HOLOS_GAME_CONCEPT.md#quieting-earths-radars).
- **[Forgan and Nichol 2010, a failure of serendipity](https://arxiv.org/abs/1007.0850)** · Published, International Journal of Astrobiology.
  - Two human-like civilizations placed at random in the galaxy overhear each other about one time in ten million.
  - Matters: why the game needs its one “what if”, many neighbors in the same century.
  - Used: v1 “Why the sky stays quiet”.
- **[Price et al. 2020, Breakthrough Listen, 1,327 nearby stars](https://arxiv.org/abs/1906.07750)** · Published, AJ.
  - About 15 minutes per star, 1.1 to 3.45 GHz, searching for narrow drifting tones. *Superseded 2026-10-31, see below:* rules out steady narrowband transmitters above about 2×10¹⁰ to 3×10¹¹ W at the neighbors’ distances.
  - Corrected 2026-10-31, abstract and HTML read: “no evidence of putative radio transmitters above 2.1×10¹² W, and 9.1×10¹² W for Green Bank and Parkes observations, respectively”, 1,138 stars at Green Bank and 189 at Parkes. A search summary ties these to the sample's 50 pc edge, so nearer stars are limited proportionally lower, as distance squared. Used: the radio chart on the research page, game/lib/about/haystack.ts.
  - Matters: what Earth’s null results exclude about the neighbors. They search for tones, so they barely limit pulsed radar.
  - Used: v1 “Why Earth hears none of it today”. v2 open question 4.
- **[Wright, Kanodia and Lubar 2018, how much SETI has been done](https://arxiv.org/abs/1809.07252)** · Published, AJ 156, 260. Abstract read 2026-10-17.
  - Models everywhere a radio signal could hide as an eight-dimensional “cosmic haystack”, then adds up what several large searches covered. The share searched is like a large hot tub, or a small swimming pool, against Earth’s oceans.
  - Its point: bright beacons could be common and still unfound, so the Fermi paradox can’t lean on radio silence.
  - Matters: Earth’s quiet sky says very little about its neighbors. It fits [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears): before 2028, Earth caught about 1 knock in 100.
  - Used: not yet in the design. Cited when explaining the quiet sky to players.
- **[Garrett 2026, isolating broad-band radio technosignatures (BRaTs)](https://academic.oup.com/mnras/article/549/3/stag991/8697603)** · Published, MNRAS 549(3), stag991, online May 28, 2026. Preprint [arXiv 2605.10212](https://arxiv.org/abs/2605.10212).
  - Merged 2026-11-07: this log had the paper and its preprint as two entries. They are one work. The OUP page and the arXiv comment, “MNRAS submitted and accepted”, agree.
  - Broadband surveys followed by interferometric source discrimination. Its roughly 100 pc reach assumes emissions far stronger than Earth’s today.
  - Matters: the model for surveying, then investigating. It does not validate v1’s receiver ranges.
  - Used: v1 “Survey, then investigate”, deep-field receiver.
  - Narrowband searches may file a civilization’s broadband leakage as noise. Wide-field surveys, then interferometric follow-up, could find leakage from a Kardashev Type I civilization to about 100 pc, judged by brightness temperature, polarization, spectral structure, scintillation and position on a nearby star.
  - Matters: Type I leakage is vastly louder than a world like Earth’s, so this doesn’t reach v2’s faint neighbors. It supports v2’s finding that their tones, not their broad hum, are what carries.
  - Used: v2 [the project audit](HOLOS_PROJECT_AUDIT.md#calculations), a world’s hum.
  - From a search summary: Garrett sums the phone and radar simulations to about 400 W/Hz at L-band.
- **[Hu et al. 2026, FAST on the five nearest stars it can see](https://arxiv.org/abs/2601.14630)** · Preprint, submitted to ApJ. Abstract read 2026-11-07.
  - Groombridge 34 A and B, Ross 248, 61 Cygni B and Ross 128. No periodic beacons above about 7 to 9 × 10⁹ W EIRP, for kHz-wide signals repeating every 1.1 to 300 s.
  - Matters: Groombridge 34 A and B were targets Price et al. 2020 never observed. Now they have been listened to.
  - Used: not yet. The research page’s star map (checked.json) and the haystack chart could add them.
  - Rechecked 2026-12-01: still v1, submitted to ApJ, no journal.
- **[Croft 2026, a wideband search of 210,191 nearby stars with VLASS](https://arxiv.org/abs/2611.31943)** · Preprint, November 24, 2026, submitted to AAS Journals. Abstract read 2026-12-01.
  - Every Gaia DR3 main-sequence star within 100 pc, in VLA Sky Survey epochs from 2017 to 2026, 2 to 4 GHz, broad steady radio. 51 matches against 1.5 by chance, all known natural emitters but one, which sits near LSPM J1943+5337 and not on the star.
  - A median limit of 4 × 10⁸ W/Hz a star. Fewer than 1.5 in 10,000 sunlike stars, and fewer than 5.5 in 10,000 red dwarfs, hold a steady transmitter above 10⁹ W/Hz.
  - Matters: the first wide limit on broad hum at every neighbor. Our neighbors’ hum is far below it, so the quiet holds.
  - Used: not yet. The haystack chart could add it.
- **[Garrett 2026, the ionospheric cut-off as a technosignature](https://arxiv.org/abs/2611.26025)** · Preprint, November 19, 2026, accepted by MNRAS, no journal reference yet. Abstract read 2026-12-01.
  - Leakage from a planet’s surface fades below its air’s plasma frequency, about 5 to 40 MHz for warm rocky worlds, up to about 100 MHz at most. The cut-off swings 40 to 50% over each orbit, which nature would find hard to copy.
  - Matters: a test that tells a world’s hum from a star’s.
  - Used, 2026-12-03: in HOLOS_GAME_CONCEPT.md, under the Far-Side Array, as how it would tell a world’s hum is made. Not built, since no mind in the game hums.
  - Published since, checked 2027-01-01: MNRAS 554(2), stag2244, online November 23, 2026, [doi 10.1093/mnras/stag2244](https://doi.org/10.1093/mnras/stag2244). Journal page read by the agent. The numbers above hold.
- **Still not posted, 2026-12-01:** Saide, Garrett and Heeralall-Issur’s radar paper. **Still preprints:** Garrett’s Slysh haloes, Curtis et al.’s Ĝ V, Hephaistos III and IV, Garrett 2610.21645, and Wow! II, each by its arXiv page as the agent read it. No new JWST or ALMA look at the other Hephaistos candidates.
- **Narrowband candidates and nulls, 2026** · Mixed. Checked 2026-11-07.
  - FAST’s K2-155 candidate at 1148.4 MHz is published in AJ, August 27, 2026. Its team judges it probably Earth interference. Read through press ([EarthSky](https://earthsky.org/space/alien-radio-signal-k2-155-d-fast-seti/)).
  - K2-18 b with the VLA’s COSMIC and MeerKAT: nothing found. AJ, March 2026, [arXiv 2602.09553](https://arxiv.org/abs/2602.09553), search summary.
  - TRAPPIST-1 with FAST: nothing found, revised July 2026, search summary.
  - Matters: no confirmed signal as of November 2026. The about page’s “66 years without one confirmed signal” stands.
  - Rechecked 2026-12-01: still no confirmed signal. The K2-155 paper is AJ 172, 180, per an arXiv listing seen by the agent, not opened. No follow-up found.
- **Breakthrough Listen’s scale, 2026** · Preprints. Abstracts read 2026-11-07.
  - [Czech et al., arXiv 2607.23651](https://arxiv.org/abs/2607.23651): BLUSE at MeerKAT has run more than 1.2 million coherent-beam pointings since 2022. No limits in the abstract.
  - [MacMahon and Czech, arXiv 2610.07482](https://arxiv.org/abs/2610.07482), “The First Decade of Breakthrough Listen”: a review of the instruments. No new limits.
  - Matters: the haystack is growing fast, but Price et al. 2020 is still the nearby-star limit.
- **[Gerrard and Sheikh 2026, ATA anti-solar point survey](https://arxiv.org/abs/2610.07065)** · Preliminary, IAC 2026. Abstract read.
  - About 12% of the planned sky observed. 25 spectrograms show narrowband drifting signals at the anti-solar point, and their 10 coordinates will be re-observed. The full survey runs for years.
  - Matters: a real Schelling-point search, listening where Earth would cross its star for a neighbor.
  - Used: not yet. Bears on v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears). On the watch list.
  - Rechecked 2026-12-01: still v1, an IAC talk. Its survey design and pilot are now published as [Sheikh, Hort, Cabrales et al. 2026](https://arxiv.org/abs/2611.17376), AJ 172(6), 288, [doi 10.3847/1538-3881/aeaa59](https://doi.org/10.3847/1538-3881/aeaa59), abstract read. Three pilot nights in summer 2023, 1 to 2.4 GHz: no narrowband signal fixed on the sky, limits 115 to 936 Jy. No paper on the re-observations yet.
- **[CHIME/FRB first catalog, 2021](https://arxiv.org/abs/2106.04352)** · Published, ApJS.
  - About 800 fast radio bursts per sky per day above its threshold.
  - Matters: the sky is never silent. A watch on everything hears far galaxies first.
  - Used: v1 “The sky is never silent”.
- **[Project Ozma, 1960](https://www.seti.org/research/seti-101/project-ozma/)** · History.
  - The first modern search: Tau Ceti and Epsilon Eridani, six hours a day, April to July 1960, at 21 cm.
  - Matters: a young listener stares longest at its nearest Sun-like stars. Basis for v2’s character-weighted odds.
  - Used: v2 Earth’s loud past. The about page: 66 years of listening by 2026, without one confirmed signal.
- **[List of interstellar radio messages](https://en.wikipedia.org/wiki/List_of_interstellar_radio_messages)** · Reference.
  - Earth’s aimed messages from 1974 on, with targets and arrival dates. Within 50 ly: Altair, Gliese 49, Gliese 208, 55 Cancri, HD 10307, 47 Ursae Majoris, Gliese 581, Teegarden’s Star, TZ Arietis, Kappa¹ Ceti, Gliese 526, Luyten’s Star.
  - Matters: Earth’s real knocks. Each lasted hours, so being heard needs a listener watching Sol at that moment.
  - Used: v2 Earth’s loud past.
- **[SIMBAD](https://simbad.cds.unistra.fr/simbad/)** · Catalog.
  - Positions for Teegarden’s Star (RA 02h53m) and HD 10307 (RA 01h41m), the two message targets missing from the atlas’s star list.
  - Matters: every star Earth knocked on sits where it really is.
  - Used: the game’s “Where things stand” sky map (`game/scripts/sky.mjs`). The other ten targets, and the 536 stars within 50 ly, come from the atlas’s HYG and Gaia list. Its message beams and reply windows are `calcs/knocks.py`’s sends, in `game/lib/game/knocks.ts`.
- **Earth’s aimed messages, checked 2026-10-13** · Mixed. Agent, from [Zaitsev 2006](https://arxiv.org/abs/physics/0610031), the senders’ own pages and accounts, and [LEMMiNO’s history of interstellar messages, 2025](https://www.lemmi.no/p/shouting-at-stars), which I read for the 2009, 2012 and 2013 sends.
  - *Message to Altair,* August 15, 1983, from the Stanford dish, one hour. Its power is not in any source found.
  - *Teen Age Message,* 2001, Evpatoria: six sessions, 366 minutes in all, about 100 kW on average, about an hour a star. Only 47 Ursae Majoris is within 50 ly.
  - *A Message From Earth,* October 9, 2008, Evpatoria, four and a half hours, to Gliese 581. *Hello From Earth,* August 28, 2009, Canberra’s 70 m dish, two hours. Neither gave its power or frequency.
    - Checked 2026-10-16: the [Wireless Institute of Australia, 2009](https://www.wia.org.au/newsevents/news/2009/20090817-1/index.php) says Hello From Earth’s power and frequency were not disclosed. Press gave 302 GW along the beam ([Wilson da Silva](https://www.wilsondasilva.com/post/earth-sends-25-000-messages-to-aliens)). A blog gives 18 kW at 7.145 GHz. My arithmetic: a 70 m dish at that frequency turns 18 kW into about 3 × 10¹¹ W, so the two agree.
    - Message to Altair: a 46 m dish at 70.8 cm, per [Wikipedia](https://en.wikipedia.org/wiki/Message_to_Altair). Still no power.
  - *RuBisCo Stars,* the night of November 7 to 8, 2009, Arecibo: TZ Arietis, then Teegarden’s Star, then Kappa¹ Ceti, in about 70 minutes, a quarter of an hour each. Wikipedia’s dates are two days late.
  - *The 2012 reply to the Wow! signal,* Arecibo. Its director then, Robert Kerr, told LEMMiNO the transmitter overheated and broke down soon after it began, and that perhaps one message got out. He could not recall which star it was pointed at. The targets were HD 54351, 37 Geminorum and 55 Cancri, in that order.
  - *Lone Signal,* from June 17, 2013, for about two months, to Gliese 526: a 3 kW transmitter on a 30 m dish. That is hundreds of times weaker along its beam than Evpatoria’s sends. This project’s arithmetic.
  - *Sónar Calling GJ 273b,* October 16 to 18, 2017 and May 2018: 1.5 MW pulses near 930 MHz from a 32 m dish.
  - Matters: a knock lasts from a quarter of an hour to a few hours, and one of Earth’s was a failure.
  - Used: [calcs/knocks.py](calcs/knocks.py). The 2012 reply is dropped, since nothing shows 55 Cancri was lit. RuBisCo Stars’ date moved by two days.
- **[Cosmic Call](https://en.wikipedia.org/wiki/Cosmic_Call)** · Reference, with [Zaitsev’s review of messaging](https://arxiv.org/abs/physics/0610031).
  - Sent in 1999 and 2003 from the 70 m dish at Evpatoria: about 150 kW at 5.01 GHz. The 1999 sessions ran about four hours a star.
  - A 70 m dish at that frequency concentrates 150 kW into about 10¹² W along the beam. That last step is this project’s arithmetic.
  - Matters: how strong and how long a knock is. A neighbor’s knock is taken to be like Earth’s.
  - Used: v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears), calcs/seed.py.
- **How much of a message can be read, checked 2026-10-13.** For the question of what a first voice gives the player to do.
  - **[Busch and Reddick 2011, testing message designs](https://arxiv.org/abs/0911.3976)** · Published, in Vakoch’s Communication With Extraterrestrial Intelligence. I read the abstract. A blind test: one author coded a 75-kilobit message, the other deciphered it, and the reading was accurate. A message built to be read can be read.
    - From a search summary, not read: the same paper says neither the Arecibo message nor Cosmic Call was ever tested this way.
  - **[A Sign in Space, ESA 2024](https://blogs.esa.int/to-mars-and-back/?p=745)** · Agency blog, 23 October 2024. Read on the page. A made-up alien message, sent from a Mars orbiter in May 2023.
    - About 5,000 volunteers pulled the message out of the raw signal in 10 days.
    - Its content was decoded on 7 June 2024, a year later, by two people: five amino acids, drawn as a diagram.
    - What it means is still open. The artist: they “found the ingredients of the recipe, but now it is time to interpret it”.
  - Matters: reading a message has three layers. That it was sent, and how: at once. What it holds: fast if it was built to be read, a year if not. What it means: a judgment, and still open after the rest is done.
  - Used: v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears), and the second mock’s voice report.
- **[IAA SETI committee, position paper on sending communications](https://setileague.org/iaaseti/position.htm)** · Read on the page, 2026-10-13. For the question of what an answer may hold.
  - It quotes Principle 8 of the 1989 Declaration of Principles: “No response to a signal or other evidence of extraterrestrial intelligence should be sent until appropriate international consultations have taken place.”
  - From a search summary, not read: a revision in 2025 keeps that rule. It is a statement of principles, not law.
  - Checked 2026-11-07, from press only ([Gizmodo](https://gizmodo.com/scientists-just-updated-the-rules-for-what-happens-when-we-find-aliens-2000769422)): the IAA Board adopted the revised declaration in June 2026. It keeps the rule of no reply without international consultation, and now covers all technosignatures, not just radio. The full text at iaaspace.org is not read.
  - **[Garrett 2026, decoding a message with content](https://arxiv.org/abs/2610.21645)** · Preprint, submitted to Acta Astronautica. Abstract read. Companies with enough compute could decode a rich signal without disclosing it, which strains the declaration’s openness. Bears on what a message holds and the Will’s approval step.
    - Published since, checked 2027-01-01: Acta Astronautica 252, 1126 to 1131, March 2027, [doi 10.1016/j.actaastro.2026.12.007](https://doi.org/10.1016/j.actaastro.2026.12.007). Crossref record only, the journal page refused.
  - Matters: Earth’s own standing rule is that no reply goes out unasked. In the game the Will is who is asked, which is v1’s approval step.
  - Used: v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears).
- **Holding many stars at once, checked 2026-10-14.** For the question of how one deep-field receiver shares its watch among the sweep’s marked worlds.
  - **[van Haarlem et al. 2013, LOFAR](https://arxiv.org/abs/1305.3550)** · Published, A&A 556, A2. Abstract read.
    - Digital beam-forming gives rapid repointing and “the potential for multiple simultaneous observations”.
  - **[Moldón et al. 2015, LOFAR long baseline calibrator survey](https://arxiv.org/abs/1411.2743)** · Published, A&A 574, A73. Abstract read.
    - It observed “30 different sources in each of the 12 sets of pointings per hour”, with LOFAR’s multi-beaming.
  - **[Czech et al. 2021, Breakthrough Listen MeerKAT target selection](https://arxiv.org/abs/2103.16250)** · Published, PASP. Abstract read.
    - The survey forms and processes “64 coherent beams simultaneously”, anywhere within the field of view, alongside other projects.
  - From search summaries, not read at source: the SKA can run up to 16 subarrays at once, and SKA-Low plans 16 to 24 station beams. In LOFAR, the bandwidth is shared among the beams.
  - Matters: a receiver can hold more than one star. A dish array split into parts gives each a share of the area, so each hears less far: reach falls as the square root of the number of parts.
  - This project’s arithmetic: a 15 m dish at 1.4 GHz sees about a degree of sky, so a dish array’s simultaneous beams can’t reach scattered stars. MeerKAT’s 64 beams lie inside its view. LOFAR’s fixed antennas see the whole sky.
  - Used: v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears), settled 2026-10-14: the receiver is split. `calcs/signs.py receiver`, and the third mock’s Hael row.
- **[Sónar Calling GJ 273b](https://www.scientificamerican.com/article/interstellar-message-beamed-to-nearby-exoplanet)** · News, Scientific American, 2017 ([Space.com](https://www.space.com/38803-meti-signal-beamed-habitable-alien-planet.html)).
  - Sent to Luyten’s Star on October 16 to 18, 2017, from the EISCAT dish in Tromsø, Norway, near 930 MHz: a science and maths tutorial and 33 short pieces of music. A second batch followed in 2018.
  - Matters: it sets Earth’s first reply window in play, Year 2.3.
  - Used: the v2 mock’s window screen at minute 11.
- **What our messages hold, checked 2026-10-18** · Mixed. Two agents, each fact read at its source. For the Build tab, where each message opens on what it holds, why we sent it, and from where.
  - *Message to Altair,* 1983. Made by Masaki Morimoto and Hisashi Hirabayashi of the Tokyo Astronomical Observatory for Weekly Shōnen Jump’s 15th anniversary, to give “dreams to children” ([Asahi](https://www.asahi.com/ajw/articles/14985246), [Kobe Shimbun](https://www.kobe-np.co.jp/news/society/202308/0016684520.shtml)). Sent on Tanabata by the old calendar, from the 46 m Stanford dish, 03:00 to 04:00 UTC: a spoken greeting made from 48,972 readers’ letters, then 13 pictures of 71 × 71 bits ([LEMMiNO](https://lemmi.no/p/shouting-at-stars)). The pictures: numbers, elements, the Solar System, DNA, life from early organisms to mammals, and last the formula for ethanol with “乾盃”, cheers ([Sankei, archived](https://web.archive.org/web/20080517080737/http://sankei.jp.msn.com/culture/academic/080512/acd0805120804006-n1.htm)). The letters are buried in a canister by the dish. Altair was “a famous star that everyone knows” (LEMMiNO). Zaitsev 2006 doesn’t count this send.
  - *Teen Age Message,* 2001. Teens from Moscow, Kaluga, Voronezh and Zheleznogorsk chose the music, words and stars. Moscow’s Education Department paid for the dish. Professional thereminists played, not the teens ([IRE RAS, the concert](http://www.cplire.ru/html/ra&sr/irm/Theremin-concert.html)). Each session: a tone, a theremin concert (the finale of Beethoven’s 9th, Vivaldi, “The Swan”, Vocalise, Summertime, Kalinka-Malinka and more), then greetings in Russian and English and an image glossary ([TAM page, 2002](https://web.archive.org/web/2002/http://www.seti.housenet.org/tamapp/tamapp_intro.html)). Zaitsev: music is the “language of emotions” ([IRE RAS](http://www.cplire.ru/html/ra&sr/irm/teen-age-message.html)). Named “Hello, Galaxy!” for 40 years since Gagarin (LEMMiNO). Arecibo turned it down in 2000 as possibly “a dangerous affair”. 47 Ursae Majoris got it on September 3 ([Zaitsev 2006](https://arxiv.org/abs/physics/0610031)).
  - *Cosmic Call 2,* 2003. Team Encounter’s “people’s space program”, led by Zaitsev and Richard Braastad, the idea of its president Charles Chafer. A science part of 53 minutes a star: the Dutil–Dumas Interstellar Rosetta Stone, the 1974 Arecibo message, a bilingual image glossary. Then paid personal messages, 220 MB from 50-plus countries: Bowie’s “Starman”, drawings by Ukrainian children, flags of 282 states ([IRE RAS, Cosmic Call 2003](http://www.cplire.ru/html/ra&sr/irm/CosmicCall-2003/index.html)). Chafer called it “a sort of ‘we’re coming’ announcement” for a solar sail that never flew ([Smithsonian, archived](https://web.archive.org/web/2017/http://www.smithsonianmag.com/science-nature/how-couple-guys-built-most-ambitious-alien-outreach-project-ever-180960473/)). Senders voted “Starman” over “Ziggy Stardust”, 161 to 147 (LEMMiNO). The company folded in 2004 ([Wikipedia](https://en.wikipedia.org/wiki/Cosmic_Call)).
  - *A Message From Earth,* 2008. Oli Madgett of RDF Digital with Bebo, picked by web vote ([Bebo press, archived](http://web.archive.org/web/20100530135246/http://www.bebo.com/Press.jsp?PressPageId=7554880862)). RDF paid $40,000 for 4.5 hours of the RT-70 ([Universe Today](https://www.universetoday.com/19335/messages-from-earth-beamed-to-alien-world)). 501 notes, photos and drawings, over half a million taking part ([Telegraph, archived](https://web.archive.org/web/20081011142445/http://www.telegraph.co.uk/news/newstopics/howaboutthat/3166709/Messages-from-Earth-sent-to-distant-planet-by-Bebo.html)). Gliese 581c is now thought likely too hot for life ([Wikipedia](https://en.wikipedia.org/wiki/Gliese_581c)).
  - *Hello From Earth,* 2009. Cosmos magazine’s National Science Week project, sent at midday on August 28 from DSS-43 at Tidbinbilla, two hours ([Cosmos release](https://www.wilsondasilva.com/post/australians-twitter-to-outer-space), [send-et page](https://www.wilsondasilva.com/post/send-et-a-text-message-from-earth)). JPL encoded the text file ([iTWire](https://itwire.com/science-news/space/earth-to-gliese-581d-anyone-there)). 25,880 messages of up to 160 characters, from 195 countries per Wikipedia or 199 per Cosmos. Gliese 581d may not exist: “the planetary signal in fact originates from stellar activity”, per later studies, though disputed ([Wikipedia](https://en.wikipedia.org/wiki/Gliese_581d)).
  - *RuBisCo Stars,* 2009. Joe Davis’s own account: the gene for RuBisCo’s large subunit, 1,434 bases at two bits each, each base spoken as a phrase, “I”, “amthe”, “knowyourself”, “riddleoflife” ([Centauri Dreams](https://www.centauri-dreams.org/?p=10283), [follow-up](https://centauri-dreams.org/?p=10346)). Arecibo’s encoder was broken, so it went out from his iPhone recording, near the 1974 message’s anniversary. MIT: aimed as much at people, “there are intelligent beings on Earth we can’t communicate with” ([MIT News](https://news.mit.edu/2009/sketch-rubisco)). Unfunded.
  - *Lone Signal,* 2013. From the Jamesburg dish, built in 1968 for Apollo 11 ([Wikipedia](https://en.wikipedia.org/wiki/Jamesburg_Earth_Station), [EarthSky](https://earthsky.org/space/got-something-to-say-to-an-alien-lone-signal-wants-to-beam-your-message/)). A hailing beam of primes, then Michael Busch’s message on Earth’s place, the periodic table and hydrogen. A public beam of 144-character texts, 4 credits for $0.99 ([Scientific American](https://www.scientificamerican.com/article/new-project-will-send-message-into-space)). “It’s never been the case that anyone on the face of the Earth can commune with the cosmos” ([Cal Academy](https://blog.calacademy.org/explore-science/earth-to-gliese-526)). Ran about June to August 2013 ([Wikipedia](https://en.wikipedia.org/wiki/Lone_Signal)).
  - *Sónar Calling GJ 273b,* 2017 and 2018. Primes to 193, then a tutorial on counting, arithmetic, geometry, radio waves and time, sent three times so a reader can trust two of three ([Scientific American blog](https://www.scientificamerican.com/blog/observations/new-keys-to-help-extraterrestrials-unlock-our-messages)). Then 10-second pieces by Autechre, Holly Herndon, Jean-Michel Jarre and more ([Sónar Calling](https://www.sonarcalling.com/en/artists/)). For Sónar’s 25th year. Vakoch: success comes “if, 25 years from now, there’s someone who remembers to look” (Scientific American, above). The site lists 38 artists over both years, not the 33 pieces reported in 2017.
  - Matters: each message is a real people’s choice of what to say, and why. Most were sent for an anniversary, a festival, a magazine or a sale, not by any world body.
  - Used: `game/lib/game/knocks.ts` SENDS, opened from a message row in the Build tab.
- **[PANOSETI](https://oirlab.ucsd.edu/PANOinstr.html), checked 2026-10-18** · Instrument. Project page and [Wright et al. 2022](https://arxiv.org/pdf/2210.01356.pdf), through a search summary.
  - An all-sky optical SETI watch for laser pulses from nanoseconds to seconds, timed to 1 ns. Domes of 0.46 m Fresnel-lens telescopes, each patch of sky seen from two sites at once to rule out air-shower flashes. Prototypes at Lick, two sites 677 m apart.
  - Matters: a laser knock can be a billionth of a second long, so catching one takes a watch built for it.
  - Used: the Build tour, the Mind’s line on the deep flash watch, 2026-10-18. What the deep flash watch sees, 2026-10-20: below.
- **[Howard et al. 2004, Search for Nanosecond Optical Pulses from Nearby Solar-Type Stars](https://collaborate.princeton.edu/en/publications/search-for-nanosecond-optical-pulses-from-nearby-solar-type-stars/), checked 2026-10-20** · Paper, ApJ 613:1270, abstract through a search summary.
  - With Earth’s technology of 2000, a directed laser pulse can outshine the Sun’s broadband visible light by four orders of magnitude. Their search watched about 13,000 Sun-like stars.
  - Matters: a flash aimed at Earth from a neighbor 50 ly away is bright enough to see, so what limits a flash watch is where and when it looks, not how far.
  - Used: `calcs/seed.py` LASER and FLASH_SEEN, which senders knock by laser and how often the deep flash watch sees it, 2026-10-20.
- **[Abeysekara et al. 2016, Optical SETI Observations of the Anomalous Star KIC 8462852](https://arxiv.org/pdf/1512.02388), checked 2026-10-20** · Paper, VERITAS, through a search summary.
  - Notes that several papers describe megajoule pulsed lasers outshining their own star at up to about 1000 ly.
  - Matters: the same reach, from an independent team, twenty times our neighbors’ distance.
  - Used: as above.
- **[Wright et al. 2018, Panoramic optical and near-infrared SETI instrument: overall specifications and science program](https://arxiv.org/pdf/1808.05772), checked 2026-10-20** · Paper, through a search summary, with [PANOSETI’s instrument page](https://oirlab.ucsd.edu/PANOinstr.html).
  - One site sees about 8,445 square degrees at once, 20.47% of the sky, at night. It needs about 20 photons a pulse in visible light.
  - Matters: a dome sees a fifth of the sky, at night, under clear sky, so it sees an hours-long laser knock only some of the time.
  - Used: FLASH_SEEN in `calcs/seed.py`, a sample of 0.3 a send, 2026-10-20.

## Sending messages

For sending in play: what a message costs, how far it can be read, and how long it takes. Checked 2026-10-26. The sums are in [calcs/messages.py](calcs/messages.py).

- **[Messerschmitt 2014, design for minimum energy in starship and interstellar communication](https://arxiv.org/abs/1402.1215)** · Published, Acta Astronautica, [doi 10.1016/j.actaastro.2014.11.007](https://doi.org/10.1016/j.actaastro.2014.11.007). Status corrected 2026-11-07 from the arXiv record. Read on ar5iv.
  - The noise of the sky, the cosmic microwave background at 2.7 K, is the only floor that can’t be designed around. A bit needs at least ln 2, about 0.69, times the noise in one hertz.
  - His own design, which spreads a message over a wide band, gets within twice that floor as the band grows. Real systems, with their own receiver noise and losses, need 10 to 100 times the sky’s ideal.
  - Matters: reading a message has a hard physical cost per bit, so how far it can be read falls with the square of the distance, and big messages cost more.
  - Used: `calcs/messages.py` READ_MARGIN, twice Shannon’s limit, a sample. The receiver’s own noise is in its SEFD.
- **[Ho et al. 2024, algorithmic progress in language models](https://arxiv.org/abs/2403.05812)** · Published, NeurIPS 2024 (Advances in NeurIPS 37), [doi 10.52202/079017-1856](https://doi.org/10.52202/079017-1856), search summary. Status corrected 2026-11-07. I read the abstract, 2026-10-26.
  - The compute needed to reach a set performance halved about every 8 months. The 95% interval is 5 to 14 months.
  - To recheck, 2026-11-07: the published abstract gives a 90% interval of about 2 to 22 months, by a search summary. Which interval and version this entry quotes is open. See To check.
  - **[Epoch AI, trends](https://epoch.ai/data/trends)** · Data, updated February 5, 2026, search summary. Efficiency now doubles about every 4.6 to 6.0 months, faster than the paper’s 8. A January 2026 analysis ([software progress](https://epoch.ai/topics/software-progress)) finds reasoning models a Transformer-sized gain on some benchmarks.
    - Matters: if the pace is faster, a gift of the same size is fewer months of our own progress. GIFT_STEPS rests on the 8 months.
  - Matters: better methods are worth as much as more chips, and that can be measured. It gives a yardstick for what another mind’s knowledge could be worth to ours.
  - Used: `game/lib/sim/messages.ts` GIFT_STEPS. A gift of every book is worth 3.4 times our thought, about 14 months of our own progress at this pace. An encyclopedia is 2.3 times, a collection 1.5. A sample, since no one knows what an alien mind’s methods would do for ours.
- **[Arecibo message, 1974](https://en.wikipedia.org/wiki/Arecibo_message)** · Reference.
  - 1,679 bits, a picture 23 by 73, sent at 2,380 MHz with 450 kW from the 305 m dish: about 2×10¹³ W along the beam.
  - Matters: what one great dish could do in 1974. It sets the strength of Earth’s aimed sends at Year 0, 10¹³ W, a sample.
  - Used: `calcs/messages.py` AIMED_W, ten times this, a sample, and the smallest size in its table.
- **[Goldstone Solar System Radar](https://en.wikipedia.org/wiki/Goldstone_Solar_System_Radar)** · Reference, with [JPL’s IPN progress report 42-210](https://tda.jpl.nasa.gov/progress_report/42-210/210C.pdf) through a search summary.
  - The 70 m DSS-14 dish sends about 450 kW at 8,560 MHz, from two 250 kW klystrons. Rated 500 kW. Since Arecibo fell in 2020, Earth’s only high-power planetary radar.
  - This project’s arithmetic: a 70 m dish at that frequency turns 450 kW into about 10¹³ W along the beam, Arecibo’s level.
  - Matters: Earth’s strongest aimed beam today is still about 1974’s. A 2040 Earth with a Mind is taken to do ten times better with dishes it has, beamed together, a sample, and a build can raise it.
  - Used: `calcs/messages.py` AIMED_W.
- **[Size of Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Size_of_Wikipedia)** · Reference, read 2026-10-26.
  - On 3 September 2026, the current version of every article was about 26.80 GB compressed, without media.
  - Matters: a real measure of “what we know”, for how long sending our knowledge takes.
  - Used: `calcs/messages.py` SIZES.
- **[Google Books, “Books of the world, stand up and be counted”](https://booksearch.blogspot.com/2010/08/books-of-world-stand-up-and-be-counted.html)** · Company blog, August 2010.
  - Counts 129,864,880 books in the world.
  - Matters: a ceiling on sending everything. At a sample half a megabyte of text a book, it takes thousands of Years at our neighbors’ distances.
  - Used: `calcs/messages.py` SIZES. The half megabyte is this project’s sample.
- Cosmic Call 2’s 220 MB, above in [Hearing technology by radio](#hearing-technology-by-radio), and a human genome’s 3.1 billion bases at two bits each fill out the sizes.

## Earth to Year 0: forecasts

- **[Metaculus, date of the first general AI system](https://www.metaculus.com/questions/5121/date-of-artificial-general-intelligence/)** · Forecast, community median ([summary](https://aitoolsreview.co.uk/insights/agi-timeline-predictions-2026)).
  - Median 5 January 2031, range April 2028 to April 2037, from about 1,900 forecasters, read on the page 2026-10-10. It was January 2033 in early 2026 and about 2070 in 2020.
  - Matters: the forecasters’ date for Earth’s Mind waking.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[Grace et al., 2024 Expert Survey on Progress in AI](https://aiimpacts.org/wp-content/uploads/2026/09/ESPAI2024.pdf)** · Survey of 1,580 AI researchers, published September 2026.
  - High-level machine intelligence: 10% by 2027, 50% by 2042, down from 2047 in the [2023 survey](https://arxiv.org/abs/2401.02843). Full automation of labor: 50% by 2098.
  - Matters: the researchers’ date for Earth’s Mind waking. They run about a decade behind the forecasters.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[Epoch AI, AI chip stock](https://epoch.ai/data/ai-data-centers)** · Data ([summary](https://the-decoder.com/global-ai-compute-hits-15-million-h100-equivalents-epoch-ai-finds/)).
  - About 27.6 million H100-equivalents sold by June 2026, roughly 3×10²² operations a second. The stock grows about 3.4× a year. 15 million of them draw over 10 GW.
  - Newer, 2026-12-01: [Epoch AI, “New global AI computing capacity is doubling every 9 months”](https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling), October 29, 2026, page read. New capacity added each quarter doubles every 9.1 months (8.4 to 10.0), 2.5× a year. Additions rose from 0.83 million H100-equivalents in early 2024 to 6.33 million in the second quarter of 2026. The whole stock grew 2.6× from mid-2025 to mid-2026, down from 3.5× the year before. So the 3.4× above is the earlier year’s pace, not 2026’s. It counts sales, not chips still running, and leaves out Intel, Meta, Microsoft, Cerebras and Groq.
    - Corrected in [Build times](HOLOS_GAME_CONCEPT.md#build-times): our two fab lines give 2.25× a Year, still under the pace seen in 2025 and 2026. No game number changes.
    - Not swapped: Epoch’s [chip sales hub](https://epoch.ai/data/ai-chip-sales), updated November 24, 2026, gives no total stock. A sum of its sales from 2022, about 31.6 million by mid-2026, is the agent’s, not Epoch’s, and counts no retirements. 27.6 million stands.
  - Matters: where Earth’s compute starts, and how fast it can grow before power binds.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[McKinsey 2019, Modular construction: from projects to products](https://www.mckinsey.com/capabilities/operations/our-insights/modular-construction-from-projects-to-products)** · Report.
  - Building from factory-made modules can cut a project’s schedule by 20 to 50%, and its cost by up to 20%. The study covers buildings.
  - Matters: a real basis for a project that makes ground builds faster.
  - Used: v2 [Build times](HOLOS_GAME_CONCEPT.md#build-times), factory-built works.
- **[NASA, in-Space Assembled Telescope study, 2019](https://ntrs.nasa.gov/citations/20190001286)** · Study, for the 2020 decadal survey.
  - Assembly in space is a workable way to build observatories. It removes the limit of one rocket’s fairing, scales up, and looks like the only way past 15 m mirrors. No schedule saving is quantified in what was read.
  - Matters: an orbital yard makes larger works possible. That it also makes them faster is this project’s speculation.
  - Used: v2 Build times, the orbital yard.
- **Flagship telescope build times** · History ([Hubble](https://en.wikipedia.org/wiki/Hubble_Space_Telescope), [Webb](https://en.wikipedia.org/wiki/James_Webb_Space_Telescope)).
  - Hubble: Congress approved its first funding for 1978. Its mirror was begun in 1979. Its intended launch was 1983. It launched on April 24, 1990: 12 years.
  - Webb: first designs in 1996, prime contract in 2003, construction complete in November 2016, launched December 25, 2021: 18 years from the contract.
  - Matters: the standard time for a telescope of this class, about 18 Years. Webb is the nearer match in size.
  - Used: v2 Build times. Reread 2026-10-11. An earlier note gave Hubble 13 years and Webb 17 from a 2004 construction start, from memory. The pages don’t give that start.
- **TSMC’s Arizona fabs** · News ([Data Center Dynamics](https://www.datacenterdynamics.com/en/news/covid-and-labor-shortages-lead-to-construction-delays-at-tsmcs-arizona-chip-fab/), [New Electronics](https://www.newelectronics.co.uk/content/news/tsmc-looks-to-compress-arizona-fab-construction-into-just-two-years)).
  - The first fab broke ground in June 2021 and made 4 nm chips from late 2024, about three and a half years. The second began in April 2025 and aims at about two.
  - Matters: how fast chip supply can be added. A leading-edge fab takes 2 to 4 years.
  - Used: v2 [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute), the chip fab project. And the Taiwan branches in calcs/branches.py, which take 3 to 4.
- **ASML’s tool output** · Company plans ([Bits&Chips](https://bits-chips.com/article/asml-hints-at-60-billion-euros-in-sales-by-2030/), [Gigazine, February 2026](https://gigazine.net/gsc_news/en/20260225-asml-chip-advance)).
  - ASML is the only maker of the EUV machines that print the finest chips. Its plan is capacity for 90 of them a year by 2025 to 2026, and 20 of the newer High-NA kind by 2027 to 2028.
  - Each machine should print about 330 wafers an hour by 2030, up from 220 in 2026.
  - *Shipments, checked 2026-10-31 by search summary, not the annual report:* press reports put EUV shipments at about 44 to 48 in 2024 and 48 to 55 in 2025, about half the planned 90. About 65 are planned for 2026 and 80 to 85 for 2027 ([Tom’s Hardware](https://www.tomshardware.com/tech-industry/semiconductors/asml-projects-usd71-billion-in-revenue-by-2030-as-demand-for-euv-lithography-machines-intensifies-due-to-ai-boom-china-sales-lag-behind-while-company-cashes-in-on-high-end-twinscan-systems), [Crypto Briefing](https://cryptobriefing.com/asml-65-euv-machines-ai-chip-supply/), [TrendForce](https://trendforce.com/news/?p=11094)). Sources disagree by a few units. Check against ASML’s annual report.
    - Used: audit 3.10. No number in the game depends on it.
  - Matters: what limits a crash build of chip fabs. Buildings take 2 to 4 years, and the tools come from one firm.
  - Used: v2 [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute), the chip fab project’s 3 Years and its one extra line.
- **Liberty ships** · History ([Thompson, summarized at the University of Houston](https://uh.edu/~odonnell/econ2370/ships.html), [Richmond Shipyards](https://en.wikipedia.org/wiki/Richmond_Shipyards)).
  - The first ships in each yard took over six months from keel to delivery. By late 1943, thirty days. Sixteen yards delivered 2,699 ships in four years. Labor productivity rose about 40% a year.
  - Kaiser began his first Richmond yard in December 1940 and laid its first keel in April 1941.
  - Matters: a yard stands up in months, and the speed comes over two to three years of repeating one design.
  - Used: v2 [Build times](HOLOS_GAME_CONCEPT.md#build-times), factory-built works: 3 Years. Its cut of a third sits in McKinsey’s range, since ground works differ from one another more than ships did.
- **Building stations in orbit** · History ([ESA, Building the ISS](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station/Building_the_International_Space_Station3), [Tiangong](https://en.wikipedia.org/wiki/Tiangong_space_station)).
  - The ISS weighs almost 400 t. Its first part flew on November 20, 1998, and assembly took more than 40 missions, to 2011.
  - Tiangong is about 100 t. Three modules flew on April 29, 2021, July 24, 2022 and October 31, 2022.
  - Matters: with heavy lift, mass reaches orbit in months. The ISS’s 13 years were the Shuttle’s pace. Design and fitting out set the time.
  - Used: v2 Build times, the orbital yard: 1 kt and 5 Years, a sample between the two.
  - Checked 2026-10-13, agent: NASA’s own page says construction was completed in 2011.
- **Assembly in space against launching whole** · Study. [Mukherjee et al. 2019, the iSAT study](https://assets.science.nasa.gov/content/dam/science/astro/programs/exep/technology/in-space-assembly/files/iSAT_Study_Decadal_Survey_Whitepaper_Final.pdf) and its [conference paper](https://assets.science.nasa.gov/content/dam/science/astro/programs/exep/technology/in-space-assembly/files/Mukherjee_et_al._2019_IAC-19_A7_1_5_x49711.pdf). Read by an agent. I read the lines quoted here.
  - Past 15 m, assembly in space “appears as the only feasible approach”. At 15 m or less it may cost less, but the two estimates sit within each other’s uncertainty.
  - On time it says only that launching in phases may remove delays on the critical path. No number.
  - A 2017 study for the US government found launch drives about 12% of a satellite’s dry mass, and tests before launch about 3% of its schedule.
  - Matters: the orbital yard’s cut of a quarter off build times in orbit has no study behind it. It stays the game’s own guess, and is labelled so.
  - Used: v2 Build times.
- **How long big radio arrays take** · History and plans ([CHIME](https://en.wikipedia.org/wiki/Canadian_Hydrogen_Intensity_Mapping_Experiment), [DSA-2000 in Physics Today](https://physicstoday.aip.org/news/a-radio-telescope-array-takes-shape-with-private-funds), [DSA-2000 talk, 2025](https://indico.astron.nl/event/411/contributions/3730/), [SKA](https://en.wikipedia.org/wiki/Square_Kilometre_Array)).
  - CHIME: built from 2015 to August 2017. 8,000 m², 1,024 receivers.
  - DSA-2000: 2,000 dishes of 5 m over 285 km², about $200 million. Construction planned from 2026, first light in 2027. Its funding was not final in September 2025.
  - Checked 2026-10-13, agent: an August 2025 paper by the project has first light in 2027 and its survey from 2028. The project’s site now calls it the Deep Synoptic Array, with 1,650 dishes of 6.15 m.
  - SKA: construction began on December 5, 2022. SKA-Low’s 131,000 antennas are not expected complete until about 2030.
  - Matters: a large ground array takes 2 to 8 years. The big ones are slowed by count and by many partners.
  - Used: v2 [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears), the all-sky watch: 6 Years for 1.28 million small elements at two sites.
- **[IEA, Energy and AI, 2025](https://iea.blob.core.windows.net/assets/de9dea13-b07d-42c5-a398-d1b3ae17d866/EnergyandAI.pdf)** · Report.
  - Data centers used about 415 TWh in 2024 and reach about 945 TWh by 2030 and 1,200 TWh by 2035 in the base case. Accelerated servers grow about 30% a year.
  - Matters: how much of Earth’s power thinking takes by Year 0.
  - Confirmed 2026-11-07, press only: IEA’s “Key Questions on Energy and AI”, April 2026, says data center demand rose about 17% in 2025 and AI-focused centers about 50%. It still gives about 945 TWh by 2030 ([Rigzone](https://www.rigzone.com/news/data_center_electricity_use_surges-20-apr-2026-183486-article/)). IEA’s own text not read.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[Energy Institute, Statistical Review of World Energy 2025](https://www.energyinst.org/exploring-energy/resources/news-centre/media-releases/a-year-of-record-highs-in-an-energy-hungry-world,-reveals-ei-statistical-review)** · Data.
  - World primary energy reached 592 EJ in 2024, about 19 TW, up nearly 2%. Wind and solar grew 16%.
  - Matters: Earth’s grid at Year 0. v1’s 100 TW was five times today’s.
  - Newer edition, 2026-11-07: the [Statistical Review 2026](https://www.energyinst.org/__data/assets/pdf_file/0004/1822009/Statistical-Review-of-World-Energy-2026-Summary-version.pdf), about June 30, 2026, search summary. 2025’s total energy supply was over 600 EJ, up 1.7%, fossil fuels about 86%. EI dropped the substitution method for physical energy content ([OWID](https://ourworldindata.org/primary-energy-measurement-change), read). So 592 EJ for 2024 may not compare directly. Not swapped. See To check.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[Global mass to orbit, 2025](https://www.satellitetoday.com/launch/2026/04/10/brycetech-report-shows-spacex-accounted-for-50-of-launches-in-2025/)** · Data, BryceTech ([Starship](https://en.wikipedia.org/wiki/SpaceX_Starship)).
  - About 3,200 t reached orbit in 2025, over 80% of it by SpaceX. Starship’s later blocks aim at 100 to 200 t a flight.
  - Checked 2026-11-07, press and search summaries only ([SpacePolicyOnline](https://spacepolicyonline.com/news/starship-achieves-orbit-for-the-first-time/)): flight 12, May 22, 2026, was V3’s first, suborbital. Flight 14 reached orbit for the first time on September 28, 2026, and deployed 26 Starlink V3 satellites. Neither stage was recovered. V3 lifts about 100 t reusable, per SpaceX’s S-1 as one outlet quotes it. No price is published. A NASA chart at IAC in October 2026 puts the propellant transfer demo in early 2027 ([Wikipedia](https://en.wikipedia.org/wiki/Starship_HLS)).
    - Matters: 100 t a flight is the low end of the range used here. The range stands.
  - Checked 2026-12-01, press ([NewSpace Economy, November 14, 2026](https://newspaceeconomy.ca/2026/11/14/starship-flight-15-historic-spacecraft-catch-successful-satellite-deployment-and-a-lost-booster/), read). Flight 15, November 13, 2026: the ship reached orbit, released 26 Starlink V3 satellites, and was caught by the tower on November 14, the first ship caught back from orbit. The booster called off its catch and was lost in the Gulf. No SpaceX source read. The propellant transfer demo is still early 2027, search summary. Artemis III, the docking test in Earth orbit, is aimed at May to September 2027 ([Aerospace America, October 23, 2026](https://aerospaceamerica.aiaa.org/nasa-eyeing-year-end-tanking-test-and-summer-2027-launch-for-artemis-iii/), read by the agent).
    - Matters: a ship caught whole from orbit is the reuse our cheap lift assumes. The range stands.
  - Matters: v1’s 40 kt a year is about twelve times 2025’s lift, a few hundred Starship flights.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[ESA space environment statistics](https://sdup.esoc.esa.int/discosweb/statistics/)** · Data, read 2026-10-10, updated the day before.
  - More than 17,400 t is in Earth orbit: 13,381 t of payloads, 3,918 t of spent rocket bodies, and little else by mass. Of about 19,440 satellites still up, about 15,900 work.
  - Matters: most mass in orbit is in use. What is spare is spent stages and dead craft, roughly a third today.
  - Used: v2 [Earth’s kit at Year 0](HOLOS_GAME_CONCEPT.md#earths-kit-at-year-0), matter in orbit.
- **[Starlink’s satellites](https://www.eoportal.org/satellite-missions/starlink)** · Reference, eoPortal.
  - Built for about five years, then brought down with their own thrusters to burn up.
  - Matters: what is launched to low orbit doesn’t pile up. In 2040 only about the last five years of lift is still there.
  - Used: matter in orbit, calcs/early_game.py.
- **Earth’s instruments by 2040** · Plans.
  - [ELT](https://www.eso.org/public/announcements/ann25001/): first light March 2029, science from December 2030. [SKA](https://en.wikipedia.org/wiki/Square_Kilometre_Array): science verification from 2029 (Low) and 2031 (Mid). [PLATO](https://www.dlr.de/en/latest/news/2025/plato-mission-to-launch-in-late-2026-onboard-ariane-6): launch December 2026, *superseded 2026-11-07:* early 2027, January by ESA’s archive, March by secondary sources ([ESA](https://www.esa.int/ESA_Multimedia/Videos/2026/03/Plato_s_launch_on_Ariane_6/(lang)), search summary). [Habitable Worlds Observatory](https://en.wikipedia.org/wiki/Habitable_Worlds_Observatory): early 2040s at the soonest.
  - Matters: what Earth sees with at Year 0, and whether it can read a neighbor’s air.
  - Checked 2026-11-07, search summaries: the ELT keeps first light in March 2029. ANDES is in Phase B with no first-light date. Ariel keeps 2029, and its payload passed acoustic tests in May 2026. LIFE has no selection or funding. HWO has no architecture decision, still the 2040s and at least $11 billion. A SpaceNews article, [“Congressional language alters plans for NASA’s HWO”](https://spacenews.com/congressional-language-alters-plans-for-nasas-habitable-worlds-observatory/), could not be read. See To check.
  - **[Roman Space Telescope](https://science.nasa.gov/blogs/roman/2026/09/01/nasa-romans-planet-imager-has-powered-on/)** · Launched August 30, 2026 on Falcon Heavy. Search summaries. The coronagraph powered on September 1. Science commissioning began by October 22. Science operations are expected early 2027.
    - Matters: the first coronagraph in space that can test HWO’s technique. Llop-Sayson et al. say a contrast of 2 × 10⁻⁹ would settle Epsilon Eridani b’s clouds.
    - Used: not yet. On the watch list.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[FAA radar divestiture](https://www.faa.gov/air_traffic/technology/radardivestiture)** · Plan.
  - ADS-B lets the FAA retire overlapping radars through 2035. The rest stay for aircraft without transponders, backup and weather.
  - Matters: Earth’s radars thin but don’t go quiet before Year 0.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it).
- **[UN World Population Prospects 2024](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_wpp_2024_advance_unedited_0.pdf)** · Projection.
  - About 9.18 billion in 2040 in the medium variant, peaking near 10.3 billion in the mid-2080s.
  - Rechecked 2026-11-07: no newer edition. A January 2026 errata touched Togo only. One secondary site says the next revision is July 11, 2027, unconfirmed.
  - Matters: Earth’s people at Year 0, the lives a strike ends.
  - Used: v2 Year 0 and Earth’s road to it. The game’s “Who we are” counts to 9.2 billion (`game/components/people.tsx`).
- **[NASA Black Marble](https://earthobservatory.nasa.gov/features/NightLights)**, via [Solar System Scope’s night map](https://www.solarsystemscope.com/textures/) (CC BY 4.0) · Imagery.
  - Earth’s lights at night, from the Suomi NPP satellite. Where people live and build, seen from space.
  - Matters: the people at Year 0 shown where they really are, not as a number alone.
  - Used: the game’s “Who we are” lights about 6,800 points sampled from the atlas’s night map (`game/scripts/lights.mjs`).
- **[WMO Global Annual to Decadal Climate Update](https://wmo.int/resources/publication-series/wmo-global-annual-decadal-climate-update/wmo-global-annual-decadal-climate-update-2025-2029)** · Forecast.
  - 2024 was the first calendar year above 1.5°C. About a 70% chance the 2025 to 2029 average exceeds it. The Paris goal is a 20-year average, so the long-term crossing comes around 2030.
  - Matters: Earth’s climate at Year 0.
  - Used: v2 Year 0 and Earth’s road to it.
  - Newer edition, 2026-11-07: the 2026 to 2030 update, May 28, 2026, search summary of WMO and Met Office releases ([WMO](https://wmo.int/news/media-centre/new-report-suggests-more-global-temperature-records-ahead)). 75% that the five-year mean exceeds 1.5°C, up from 70%. 91% for at least one year above it. 86% that a year beats 2024. An El Niño is expected in late 2026. The crossing around 2030 stands.
- **Crewed Moon landings** · Plans. [Artemis](https://en.wikipedia.org/wiki/Artemis_program): Artemis III is a docking test in Earth orbit in late 2027, Artemis IV the first landing in early 2028. [China](https://spacenews.com/china-on-track-for-crewed-moon-landing-by-2030-space-official-says/): a crewed landing in 2029 or 2030. [International Lunar Research Station](https://en.wikipedia.org/wiki/International_Lunar_Research_Station): a basic south-pole station by 2035.
  - Matters: where people are off Earth at Year 0. Plans like these usually slip.
  - Used: v2 Year 0 and Earth’s road to it.
  - Checked 2026-11-07, press and search summaries ([AIAA](https://aerospaceamerica.aiaa.org/nasa-eyeing-year-end-tanking-test-and-summer-2027-launch-for-artemis-iii/), [Spaceflight Now](https://spaceflightnow.com/2026/02/27/nasa-announces-major-overhaul-of-artemis-moon-program/)): Artemis II flew April 1, 2026, for about 10 days. Artemis III, the docking test in Earth orbit with both landers, is now summer 2027. Artemis IV, the landing, stays 2028.
  - **[NASA’s Moon Base plan](https://www.astronomy.com/space-exploration/nasas-30b-plan-to-build-a-moon-base/)** · Plan, press, search summary. A south-pole base, with Gateway paused. Phase 1 is 25 launches, 21 landings and 4,000 kg to the surface. Phase 2 runs 2029 to 2032, then permanent presence. Its cost differs by source: $20 billion over 7 years (CBS) or $30 billion over a decade (Astronomy).
    - Matters: a standing base on the Moon is a plan before Year 0, not a fact. Plans like these usually slip.
- **[Metaculus, first humans on Mars](https://www.metaculus.com/questions/3515/date-first-human-lands-on-mars/)** · Forecast.
  - Median January 2046, range February 2038 to October 2060, from 392 forecasters, read on the page 2026-10-10. About 15% for humans sent before 2036, from an earlier summary.
  - Matters: no one on Mars at Year 0 in the most probable path. A seeded branch can send them.
  - Used: v2 Year 0 and Earth’s road to it, open question 1.
- **[Commonwealth Fusion Systems, ARC](https://cfs.energy/technology/arc/)** · Plan ([grid application](https://cfs.energy/news-and-media/commonwealth-fusion-systems-becomes-first-fusion-company-to-apply-to-pjm-interconnection-the-largest-u.s.-wholesale-electricity-market)).
  - A 400 MW plant aimed at the grid in the early 2030s. The grid approval takes four to six years. Net power on a grid has never been shown.
  - Matters: fusion arrives before Year 0 but stays small.
  - Used: v2 Year 0 and Earth’s road to it, open question 1.
- **[Interstellar Probe](https://en.wikipedia.org/wiki/Interstellar_Probe_(spacecraft))** · Study, recommended by the 2024 heliophysics decadal survey.
  - Launch window 2036 to 2042, about 6 to 7 AU a year after a Jupiter flyby.
  - Matters: Earth’s farthest working probe at Year 0. v1’s 900 AU precursor is out of reach by 2040.
  - Used: v2 Year 0 and Earth’s road to it.

- **[Metaculus, first 100 MW fusion plant](https://www.metaculus.com/questions/363/)** · Forecast ([0.1% of world energy](https://www.metaculus.com/questions/9464/nuclear-fusion-power-01-of-global-energy/)).
  - Median July 2041 for a 100 MW fusion plant in service, range March 2034 to July 2053, from 256 forecasters. July 2047 for fusion to supply 0.1% of world energy, range September 2039 to May 2058, from 99. Read on the pages 2026-10-10.
  - Matters: most games have no fusion on the grid at Year 0. It corrected an earlier draft that assumed the 2030s.
  - Used: v2 Year 0 and Earth’s road to it, open question 1.
- **[Metaculus, Chinese invasion of Taiwan](https://www.metaculus.com/questions/11480/china-launches-invasion-of-taiwan/)** · Forecast, read on the page 2026-10-10.
  - A full-scale invasion before 2028, 5%. Before 2030, 15%. Before 2035, 26%. From 974 forecasters. Earlier search summaries, 12% by 2028 and 27 to 33% by 2035, were out of date.
  - Matters: the likeliest major branch before Year 0.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it), the branches.
- **[Metaculus, China blockades Taiwan](https://www.metaculus.com/questions/12309/china-engages-in-a-blockade-against-taiwan/)** · Forecast, read on the page 2026-10-10.
  - A full-scale blockade before 2030, 30%. Before 2035, 46%. From 101 forecasters.
  - Matters: a blockade cuts chip exports without an invasion, and forecasters think it nearly twice as likely.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it), the blockade branch.
- **[Metaculus, no non-test nuclear detonation before 2035](https://www.metaculus.com/questions/3150/no-non-test-nuclear-detonations-before-2035/)** · Forecast, read on the page 2026-10-10 ([by 2050](https://www.metaculus.com/questions/4779/will-a-nuclear-weapon-be-detonated-as-an-act-of-war-by-2050/)).
  - 76% that none is used before 2035, so 24% that one is, from 193 forecasters. 34% for one used in war by 2050, from 532. The two agree.
  - Matters: a branch that would push Earth toward Cautious.
  - Used: v2 [Year 0 and Earth’s road to it](HOLOS_GAME_CONCEPT.md#year-0-and-earths-road-to-it), the branches.

- **[Epoch AI, ML hardware energy efficiency](https://epoch.ai/data-insights/ml-hardware-energy-efficiency)** · Data ([hardware trends](https://epoch.ai/blog/trends-in-machine-learning-hardware)).
  - Leading ML hardware gets about 28 to 40% more energy efficient a year. The H100 peaks near 1.4×10¹² operations a second per watt.
  - Matters: Earth’s compute per watt at Year 0, about 40 to 100 times 2026’s. With about 0.25 TW for thinking, about 10²⁵ operations a second.
- **[Ho, Erdil and Besiroglu 2023, limits of today’s chips](https://arxiv.org/abs/2312.08595)** · Preprint, Epoch AI. I read the abstract, 2026-10-13.
  - Today’s kind of chip can become about 200 times more efficient than 2023’s, and no more: about 4.7×10¹⁵ operations a joule at 4-bit precision. That counts the energy to switch a transistor, to charge its wires, and what leaks.
  - *Checked in the paper’s text, 2026-10-31:* 4.7×10¹⁵ is the geometric mean of a distribution with a standard deviation of about 0.7 orders of magnitude in log space, so about 40 to 1,000 times at one sigma. Used: audit 3.2.
  - Matters: at 28 to 40% a year that ceiling is reached between 2039 and 2044. So at Year 0 chips sit at or near it, with a doubling left at most. That arithmetic is this project’s.
  - Used: v2 [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute), as support for energy setting the ceiling, and for the open question on the grid limit.
- **[Hobbhahn and Besiroglu 2022, predicting GPU performance](https://epoch.ai/blog/predicting-gpu-performance)** · Epoch AI report. Read on the page, 2026-10-13.
  - Chips of today’s kind stop improving between 2027 and 2035, when transistors can shrink no further, near 0.7 nm. The two limits fall at about 2030 and 2033.
  - Its own caution: it assumes no new kind of chip.
  - From a search summary, not read: computing’s efficiency doubled every 1.6 years until 2000, and about every 2.6 since.
  - Used: the same.
- **How far thinking can speed a build, checked 2026-10-13.** For the question of what thought is for. I read each abstract myself, and the text of the first, which I pulled out of its PDF.
  - **[Joumier, Freaner, Bitten and Emmons 2012](https://ntrs.nasa.gov/api/citations/20120009487/downloads/20120009487.pdf)** · Conference slides, ESA, NASA and the Aerospace Corporation. Science missions, from the start of design to launch.
    - NASA: planned 49.6 months, took 64.1, a 31% overrun. ESA: planned 61.6, took 83.6. By size at NASA: small 52, medium 61, large 83.
    - Planetary missions, which can’t miss their launch window, took about 53 at both agencies. The slides: about 53 months “appears to be the minimum schedule that is achievable”, a guide to “an un-compressible lower limit”.
    - Their reading: a clear and urgent goal shared by everyone is one way to hold a schedule.
  - **[Flyvbjerg 2014, megaprojects](https://arxiv.org/abs/1409.0003)** · Published overview. The iron law: over budget, over time, over and over again.
  - **[Cantarelli, Molin and van Wee 2012](https://arxiv.org/abs/1307.2178)** · Published, Transport Policy. Dutch transport projects overrun by 16.5% on average, and most of it arises before building starts.
  - **[Erdil and Besiroglu 2023](https://arxiv.org/abs/2309.11690)** · Preprint, Epoch AI. Whether automating thought could multiply growth tenfold turns on a few open questions, one of them physical bottlenecks in production.
  - From search summaries, not read: Flyvbjerg’s set of 16,000 projects, 8.5% on budget and on time. A scheduling firm treats squeezing a schedule by more than 25% as trouble.
  - From general knowledge, not a source read: Amdahl’s law. Speeding one part of a job helps only as far as the rest allows.
  - Matters: real builds run a third to a half over their best case, and the loss is in planning and rework. That is the part thought can take away. The floor is what even urgent, well-run missions needed.
  - This project’s own: two thirds as the floor for every kind of work, from one data set on space missions. And Amdahl’s form for what lies between.
  - Used: v2 [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute), calcs/early_game.py and the third mock.
- **Real prices for the works, checked 2026-10-13.** For how much thought each work wants.
  - **[The Square Kilometre Array, Oxford physics](https://www.physics.ox.ac.uk/research/group/square-kilometre-array-ska)** · Group page, read. Phase 1 and its first ten years of running “will cost around €1.9 billion”.
  - **[NASA 2024, space-based solar power](https://www.nasa.gov/organizations/otps/space-based-solar-power-report)** · Agency page, read. A system that could start in 2050 would cost more than ground alternatives, with launch and manufacturing the main costs.
    - From a search summary, not read: 12 to 80 times the cost of ground power for each unit of electricity, for two designs of 2 GW.
  - Already logged: LUVOIR-A at 18 to 24 billion dollars over its life, and Starshot’s ground beam director at 8 billion.
  - From a search summary, not read: the 2020 survey’s telescope of about 6 m, now the Habitable Worlds Observatory, at about 11 billion dollars.
  - Not found: a real price for a lunar mass driver, a far-side array at the game’s size, belt mining, or megatonnes of power from orbit.
  - Matters: only works of today’s kind have a price. At today’s prices power from orbit at grid scale would cost thousands of flagships, which says nothing about one built from lunar rock. So megatonne works take samples.
  - This project’s own: one flagship as 0.15 of Year 0’s thought, and every megatonne number.
  - Used: v2 [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute) and calcs/early_game.py.
  - Used: v2 open question 2.
- **[Large space flexible solar arrays, 2025 review](https://www.sciencedirect.com/science/article/pii/S2950104025000161)** · Published ([NASA small-spacecraft power](https://www.nasa.gov/smallsat-institute/sst-soa/power-subsystems/)).
  - Flown roll-out arrays reach about 36 to 218 W/kg, the ISS’s iROSA about 75 W/kg. Thin-film designs target 1 kW/kg.
  - Matters: v1’s orbital solar array implied about 50 kW/kg, 50 to 600 times too light. At 1 kW/kg, 400 kt yields about 0.4 TW.
  - Used: v2 open question 2.

## Other worlds’ starting points

- **[Hippke 2018, spaceflight from super-Earths is difficult](https://arxiv.org/abs/1804.04727)** · Published, International Journal of Astrobiology.
  - Rocket fuel grows exponentially with a world’s surface gravity. 9,000 t of fuel on Earth becomes 55,000 t on a world of 9.7 Earth masses. Chemical rockets work up to about 10 Earth masses. Beyond that, a world needs nuclear propulsion.
  - Matters: a neighbor’s gravity well sets how fast it can reach space, so neighbors don’t start equal to Earth.
  - Used: v2 [The neighbors](HOLOS_GAME_CONCEPT.md#the-neighbors).

- **[Hot Rocks Survey](https://www.stsci.edu/jwst/phase2-public/3730.pdf)** · JWST program 3730, results 2024 to 2026 ([II](https://arxiv.org/abs/2503.19772), [GJ 3929 b](https://arxiv.org/abs/2508.12516), [VI](https://arxiv.org/abs/2609.30552)).
  - Most hot rocky planets around M dwarfs show no atmosphere, which maps the “cosmic shoreline”. A few, like GJ 357 b, don’t fit simple models. Temperate M-dwarf worlds remain open.
  - Matters: M dwarfs are weighted low as neighbor hosts, not excluded. [calcs/hosts.py](calcs/hosts.py).
  - Used: v2 open question 4.
- **[Holman and Wiegert 1999](https://arxiv.org/abs/astro-ph/9809315)** · Published, AJ.
  - A planet around one star of a binary stays stable inside a critical distance set by the binary’s separation, mass ratio and eccentricity: about 0.46 of the separation for a circular, equal-mass pair, less as eccentricity grows.
  - Matters: the test for whether a binary’s warm zone can hold a neighbor’s world.
  - Used: v2 open question 4.

- **[Gaia DR3 astrophysical parameters, FLAME](https://www.cosmos.esa.int/web/gaia/dr3)** · Data, via the ESA Gaia archive. Fetched by [calcs/fetch_hosts.py](calcs/fetch_hosts.py).
  - Isochrone ages, masses and luminosities for many stars within 50 ly.
  - Matters: luminosity sets each host’s warm zone. Ages are used only for F and G stars, since isochrones barely constrain K and M dwarfs: FLAME puts Epsilon Eridani near 7 billion years.
  - Used: [data/hosts-50ly.csv](data/hosts-50ly.csv).
  - Gaia DR4, 2026-12-03: kept for the light of the DR4 host list, carried to DR4’s distances. DR4’s ages are used there. See Gaia DR4, FLAME.
- **[NASA Exoplanet Archive, planetary systems composite](https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html)** · Data, fetched October 2026.
  - 227 known planets within 50 ly, with masses, orbits and eccentricities.
  - **Gliese 48 b retracted, checked 2026-12-01.** The archive marked Gl 48 b a false positive planet on November 19, 2026, “based on the withdrawn discovery paper” ([archive news](https://exoplanetarchive.ipac.caltech.edu/docs/exonews_archive.html), read). It had listed it as new on July 30, 2026: 8.1 Earth masses at 0.175 AU round a red dwarf 26.9 ly away, in the warm zone. Now 226 planets within 50 ly, 32 in a warm zone. The archive counts 6,473 confirmed planets in all on 2026-12-01 (its TAP service, queried by the agent).
    - Used: removed from game/data/planets-50ly.json and from the tour’s count, game/lib/sim/tour.ts. Out of game/data/sim-hosts.json and the shipped worlds since 2026-12-03, when the archive was fetched again for the DR4 rebuild. In that fetch the archive’s preferred values for HD 219134’s four planets changed, Gliese 892 on our maps: b 4.61 Earth masses, not 4.74, c 4.24, not 4.36, and orbits about 3% tighter. Those are in the game too.
  - Matters: a host is dropped when a known planet of 10 Earth masses or more crosses its warm zone.
  - Used: data/hosts-50ly.csv.
  - **The Universe section's Worlds flight, 2026-11-10** · the same 227 planets, placed at their stars and flown to nearest first, each with its mass, its orbit against ours, whether that orbit lies in its star's warm zone (Kopparapu et al. 2013's conservative edges, as calcs/hosts.py), and how it was found. 189 by their star's wobble, 31 by transit, 5 imaged, 1 by astrometry, 1 by timing; 33 in a warm zone, giants among them. Only the real shows there: the drawn worlds left the flights the same day (user's call, option b).
    - The archive was offline for maintenance on 2026-11-10, so `calcs/export_planets.py` builds from October's cached download. Discovery years and facilities were not in that download and wait for a refetch; the card says how, not when.
    - Ten hosts are not in our star files (TRAPPIST-1, Teegarden's Star, HD 69830 and others): their places come from the [CDS Sesame name resolver](https://cds.unistra.fr/cgi-bin/nph-sesame), SIMBAD's coordinates, cached in .cache/sesame-hosts.json. Hosts and planets take our maps' star names where we have them, so eps Eri b reads Ran b and Proxima Cen b reads Proxima Centauri b; the archive's Barnard b stays, since that is its name.
    - The archive's composite distance is wrong for a few stars: it puts GJ 411, Lalande 21185, at 5.7 pc, which is 2.5, so its planets were drawn 18 light-years out and the Stars flight found nothing at the star. Where a host is in our files, our distance stands, Gaia's, and a nearest star keeps its own place and body on the Worlds flight. Fixed 2026-11-10.
    - Used: game/data/planets-50ly.json, game/lib/sim/flight-stops.ts.
- **[El-Badry, Rix and Heintz 2021, a million binaries from Gaia](https://arxiv.org/abs/2101.05282)** · Published, MNRAS.
  - Bound pairs agree in parallax and move together within what an orbit allows, about 2.1 km/s at 1,000 AU.
  - Matters: the test calcs/hosts.py applies to find companions. Their catalog was unreachable on VizieR in October 2026, so the pairs are found directly.
  - Used: data/hosts-50ly.csv.
- **[Pecaut and Mamajek 2013](https://arxiv.org/abs/1307.2657)** · Published, ApJS ([table](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt)).
  - Colors along the dwarf sequence: Gaia BP−RP near 0.59 at F5, 0.75 at G0, 0.98 at K0 and 1.84 at M0.
  - Used: data/hosts-50ly.csv, sorting stars by kind.
- **[Kopparapu et al. 2013, habitable zones](https://arxiv.org/abs/1301.6674)** · Published, ApJ.
  - The conservative warm zone, about 0.95 to 1.67 AU for the Sun’s luminosity, scaling as its square root.
  - Used: data/hosts-50ly.csv.
- **Known young stars within 50 ly** · Published ages.
  - [Epsilon Eridani](https://en.wikipedia.org/wiki/Epsilon_Eridani), 0.4 to 0.8 Gyr. [Kappa¹ Ceti](https://en.wikipedia.org/wiki/Kappa1_Ceti), 0.3 to 0.6 Gyr. The [Ursa Major moving group](https://arxiv.org/abs/2601.08985), about 418 Myr, with Pi¹ Ursae Majoris and Chi¹ Orionis. AU Microscopii, about 20 Myr.
  - Used: dropped as hosts in data/hosts-50ly.csv.

- **[Zeng, Sasselov and Jacobsen 2016, mass and radius of rocky planets](https://arxiv.org/abs/1512.08827)** · Published, ApJ.
  - Rocky radius grows about as mass to the power 1/3.7, from Earth’s own interior model.
  - Matters: a neighbor’s gravity and escape speed, and so its cost of reaching space.
  - Used: [calcs/neighbors.py](calcs/neighbors.py).

## Hostility

- **[Dam 2026, First Attack, Final Offensive: the Dark Forest on an Open Roster](https://arxiv.org/abs/2609.12003)** · Preprint, September 2026.
  - Revised 2026-12-01: v3, November 25, 2026, abstract read on arXiv. It adds delay by distance and unseen minds that may help, and drops v2’s rule that an unseen mind who sees a strike can only be provoked by it. Its finding now: the course that is best if no unseen mind acts stays best only while the chance of one acting is under a threshold, and that threshold is under one half. So no case for striking first, or for any other course, holds against an even chance that an unseen mind acts. The abstract no longer states that everyone hiding is stable. Still a preprint, no journal.
  - When no one can know how many others are out there, a first strike is rational only if the attacker accepts it may be its last attack. Mutual aggression is not an equilibrium. Everyone hiding is, whenever strikes are more visible to unfound watchers than hiders are to hunters.
  - Matters: the physics of Holos makes strikes visible to third parties. Exhaust shows from behind, laser launches shine ahead, braking glows, and a strike’s direction names its sender. So the quiet sky fits a region where most minds hide and watch, and strike-first minds are rare.
  - Used: v2 open question 4, the roster’s hostility.
- **[Brin 1983, The Great Silence](https://www.researchgate.net/publication/234496344_The_'Great_Silence'_The_Controversy_Concerning_Extraterrestrial_Intelligent_Life)** · Published, QJRAS 24, 283.
  - The “deadly probes” idea: hostile machines that silence others fit the Fermi paradox, but would leave no one to find. Liu Cixin’s “dark forest” later took the idea up ([overview](https://en.wikipedia.org/wiki/Dark_forest_hypothesis)).
  - Matters: hostility can explain silence, but a region of wholly hostile minds leaves nothing to play. Holos’s premise, many minds waking in one century, sits better with hiding than with killing.
  - Used: v2 open question 4.
- **[Tan 2025, Beyond the Dark Forest](https://philarchive.org/archive/TANBTD-2)** · Essay.
  - Criticizes the dark forest for assuming cheap interstellar war, static equilibria and fixed technology.
  - Used: v2 open question 4.
- **[Iain M. Banks, the Culture](https://en.wikipedia.org/wiki/Culture_series)** · Fiction, the stated inspiration ([Joseph Heath, Why the Culture Wins](https://josephheath.substack.com/p/why-the-culture-wins-an-appreciation)).
  - Advanced minds are mostly tolerant, curious and generous. Contact studies younger civilizations and sometimes interferes, overtly or covertly, through Special Circumstances. Aggressive powers exist, but they are few, and they lose. The oldest civilizations Sublime and leave the galaxy’s affairs.
  - Matters: past the physics, Holos’s neighbors take their range of character from here.
  - Used: v2 open question 4.

## Running the neighbors

- **[Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)** · Reference, September 2026 ([batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)).
  - Per million tokens, in and out: Claude Opus 5.5 $4 and $20, Claude Sonnet 5.5 $2 and $10, Claude Haiku 4.5 $1 and $5. [Claude Haiku 5.5](https://www.anthropic.com/claude/haiku), released October 7, 2026, $0.10 and $0.50 for prompts up to 100,000 tokens, cache hits $0.01, five times that above 100,000. Cached input about a tenth of the input price. The Batch API halves the price for work that can wait.
  - Matters: what it costs for a model to play each neighbor.
  - Used: v2 open question 5, [calcs/ai_cost.py](calcs/ai_cost.py).
- **[Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing)** · Reference, October 2026.
  - Per million tokens, in and out: Gemini 3.5 Flash-Lite $0.30 and $2.50, Gemini 3.1 Flash-Lite $0.25 and $1.50. Batch halves both. Cached input about a tenth, plus $1 per million tokens an hour to keep the cache. Thinking counts as output.
  - Matters: once the cheapest option, now dearer than Claude Haiku 5.5 on both input and output.
  - Used: v2 open question 5, calcs/ai_cost.py.

## Real masses behind the projects

Anchors for [the project audit](HOLOS_PROJECT_AUDIT.md).

- **[UNEP Global Resources Outlook 2024](https://www.unep.org/resources/Global-Resource-Outlook-2024)** · Report.
  - The world uses about 106 Gt of materials a year, up from 30 Gt in 1970, heading for about 160 Gt by 2060.
  - Matters: on Earth, ground builds are not short of matter. Only matter in space is scarce.
  - Used: the project audit.
- **[LUVOIR final report](https://arxiv.org/abs/1912.06219)** · Study.
  - LUVOIR-A, a 15 m space telescope, about 28 t, up to 37 t with margins. JWST is 6.2 t.
  - Used: the project audit, telescopes.
- **[Starshade Rendezvous Probe](https://ntrs.nasa.gov/api/citations/20190028272/downloads/20190028272.pdf)** · Study, NASA.
  - Launch mass about 3.8 t.
  - Used: the project audit, starshade.
- **[Hyper-Kamiokande](https://iopscience.iop.org/article/10.1088/1742-6596/2156/1/012153/pdf)** · Under construction.
  - A 260 kt underground water detector.
  - Used: the project audit, neutrino watch.
- **[Project Daedalus](https://en.wikipedia.org/wiki/Project_Daedalus)** · Study, British Interplanetary Society, 1973 to 1978 ([Icarus](https://arxiv.org/abs/1005.3833)).
  - 54,000 t at departure, 50,000 t of it fuel, 450 t of payload, to 0.12c. Exhaust about 10,000 km/s.
  - Matters: the yardstick for every fusion probe, ship and bullet.
  - Used: the project audit, probes and impactors.
- **[Stanford torus](https://en.wikipedia.org/wiki/Stanford_torus)** · Study, NASA SP-413, 1975.
  - About 10 Mt for 10,000 people, 95% of it radiation shielding from lunar soil.
  - Used: the project audit, habitat ring.
- **[O’Neill’s lunar mass driver](https://nss.org/l5-news-mass-driver-update/)** · Study, 1976 to 1977.
  - A driver of 100 to 200 t could deliver about 600,000 t a year from the Moon.
  - Used: the project audit, mass driver.
- **[Freitas and Zachary 1981, a self-replicating lunar factory](http://www.rfreitas.com/Astro/GrowingLunarFactory1981.htm)** · Study.
  - Grown from a 100 t seed, copying itself in about a year.
  - Matters: v1’s factory cost 60 Mt, about 600,000 times the seed.
  - Used: the project audit, factory and foundry.
- **[Google Project Suncatcher](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/)** · Study, 2025, with a [prototype launched](https://www.npr.org/2026/10/01/nx-s1-5983697/project-suncatcher-google-ai-data-center-space) in 2026.
  - Solar-powered satellites carrying AI chips, linked by laser, planned in clusters of 81.
  - Matters: compute in orbit is being tested now. The cold compute annex fits it.
  - Used: the project audit, cold compute annex.
- **[NASA, antimatter requirements and energy costs](https://ntrs.nasa.gov/api/citations/19990110316/downloads/19990110316.pdf)** · Study.
  - Making antimatter today takes about 10⁹ times more energy than it releases.
  - Matters: the antimatter probe fits only if production gets about 100,000 times better.
  - Used: the project audit, antimatter probe.
- **[DART](https://en.wikipedia.org/wiki/Double_Asteroid_Redirection_Test)** · Demonstrated, 2022.
  - About 0.6 t at impact.
  - Used: the project audit, comet deflection.

- **[Green Bank Telescope proposer’s guide](https://greenbankobservatory.org/wp-content/uploads/2017/07/GBTpg.pdf)** · Reference.
  - At L band, about 2 K/Jy and 20 K, so an SEFD near 10 Jy.
  - Used: the project audit, beacon range. [calcs/early_game.py](calcs/early_game.py).
- **[SKA1 science performance](https://www.skao.int/sites/default/files/documents/SKA-TEL-SKO-0000818-01_SKA1_Science_Perform.pdf)** · Reference, SKAO.
  - The full SKA-Mid reaches about 1,600 m²/K at 1.4 GHz, an SEFD near 1.1 Jy.
  - Used: the project audit, beacon range.
- **[Pulsar science with the CHIME telescope](https://arxiv.org/abs/1711.02104)** · Published.
  - About 8,000 m² of cylinders, a gain near 1.16 K/Jy, a receiver near 30 K, about 200 square degrees in view. An SEFD near 45 Jy with the sky added.
  - Used: the project audit, the sky watch’s sensitivity.
- **[FarView, 2024](https://arxiv.org/abs/2404.03840)** · Study, Advances in Space Research.
  - 100,000 dipoles over 200 km² of the lunar far side, made in place from metal in the regolith, by equipment landed from Earth.
  - Matters: a far-side array is a lunar industry project, not cargo.
  - Used: the project audit, far-side array.
- **The long roads, checked 2026-10-13.** For v2’s build times of the works that megatonnes and far hearing wait on. I read each page or abstract named here myself.
  - **FarView, above.** Abstract reread: the full array “will take 4 - 8 years to build”, and is meant for the 2030s. It listens at low pitch, for the early universe. Its mass is not in the abstract.
    - The game’s far-side array is five times the area and built for higher pitch, so it needs a real collecting surface: about 1 Mt at an assumed 1 kg/m². That is this project’s, and far beyond FarView.
  - **[LUVOIR, the 15 m telescope study](https://en.wikipedia.org/wiki/Large_Ultraviolet_Optical_Infrared_Surveyor)** · Reference page, read. If funded it would launch about 2039. The teams reported in 2019. Lifetime cost for the 15 m design: 18 to 24 billion dollars.
    - From a search summary, not read: the 2020 survey chose a telescope of about 6 m instead, and judged the larger one unlikely before the late 2040s.
  - **[Kolm, mass driver update](https://nss.org/l5-news-mass-driver-update/)** · L5 News, 1980. Read on the page: a lunar mass driver “several kilometers long, designed conservatively with present technology” should deliver 600,000 tons a year, assuming ten years of operation. No build time is given.
  - **[Hein, Matheson and Fries 2018](https://arxiv.org/abs/1810.03836)** and **[Calla, Fries and Welch 2018](https://arxiv.org/abs/1808.05099)** · Preprints on asteroid mining, abstracts read. What decides it is how much each craft processes, how many craft fly, and how often. A small craft brings 100 kg of water a trip, and over a hundred must work for five years to break even.
  - From general knowledge, not a source read: OSIRIS-REx took 7 years from launch to its sample’s return, and Hayabusa2 took 6.
  - Not found: any real schedule for a mass driver, for megatonnes of lunar metal a year, or for mining the belt. v1’s 24, 30 and 20 Years stand unchecked.
  - Matters: only the telescope and the far-side array have a builder’s own date behind them. The rest are v1’s times, kept and flagged.
  - Used: v2 [Build times](HOLOS_GAME_CONCEPT.md#build-times), calcs/early_game.py and the project audit.
- **The long roads, rechecked 2026-10-16.** By a research agent. Its reading is marked on each line, and I did not reread the sources.
  - **[LUVOIR final report](https://arxiv.org/abs/1912.06219)**, chapters 1 and 12, read by the agent. NASA told the team to assume Phase A from January 1, 2025. Launch November 2039: 15.6 years to the end of commissioning, with 791 days of reserve. A technology plan of about 5 years comes first. 27.8 t as designed, 37.4 t with growth.
    - Matters: about 20 years from start to work. The game’s 18 Years and about 40 t hold.
  - **Habitable Worlds Observatory, 2026.** Read by the agent: NASA hopes to launch in the late 2030s or early 2040s (Space.com, January 12, 2026). Its FY26 budget was $150M. The FY27 request in April 2026 was $5M, and a House committee in May 2026 required no less than FY26’s (SpacePolicyOnline, May 13, 2026). Not yet law. No links kept.
    - Checked 2026-12-01, read by the agent: the Senate’s FY27 bill, released November 12, 2026, gives $300M. The House’s gives $150M, the request $5M. Nothing is law. A stopgap runs to December 11, and another into early 2027 is likely ([SpacePolicyOnline](https://spacepolicyonline.com/news/senate-appropriations-cjs-subcommittee-proposes-24-9-billion-for-nasa-in-fy2027/), [Planetary Society](https://www.planetary.org/space-advocate/space-advocate-november-2026)). The two disagree on whether the subcommittee or the full committee wrote it.
  - **[Sonntag 2026, lunar mass drivers](https://www.afpc.org/uploads/documents/Special_Report_-_Strategic_Implications_of_Lunar_Mass_Drivers-5.27.26.pdf)** · AFPC special report, May 2026, read in full by the agent. A 1 t quenchgun of about 372 t, landed in 4 loads, firing 1 t every 2 minutes at 20 MW: about 263 kt a year. No build time. Its author told Space.com a working system could come by the mid-2030s, if funded.
  - **A Chinese rotating launcher, 2024.** Shanghai Institute of Satellite Engineering, via Universe Today, read by the agent. 80 t, two launches a day, key parts by 2030, full scale by 2045.
  - Matters: about 20 years to a full-scale lunar launcher, from the one dated plan. The game’s 24 Years and 600 kt a year hold. An advocate’s 10 years is faster.
  - **[Metzger et al. 2013, bootstrapping](https://arxiv.org/abs/1612.03238)** · Published, J. Aerospace Engineering. Abstract and growth section read by the agent. Industry grows in generations 2 years apart. 12 t landed grows to 156 t of plant in about 20 years, 41 t to up to 40,000 t.
  - **[Sanders, Kleinhenz and Linne 2022](https://ntrs.nasa.gov/citations/20220008799)** · NASA, COSPAR. Read by the agent. NASA’s notional plan: tens of tonnes a year at first, scaling to hundreds or thousands. No dates.
  - Matters: megatonnes of lunar metal a year need self-copying growth, as Metzger describes. No real plan names a date.
  - Used, 2026-10-28: a vault’s backup regrows our thought, in lib/game/hits.ts. Corrected 2026-10-31, audit 2.8: 12 t to 156 t in 20 years is a doubling about every 5.4 years, and 41 t to 40,000 t about every 2.0. Both lean on chips from Earth. A vault wakes with Earth gone, so it doubles every 5 Years, 7 at the Trojan Vault. Our colony, with its own industry, every 2. Before: 2 Years, Metzger’s generation.
  - **Asteroid mining, 2023 to 2026.** From Wikipedia, read by the agent. AstroForge’s Brokkr-1 failed in 2023, and Odin was lost in March 2025 before reaching its asteroid. Vestri waits for a flight not before 2027. Nothing has been mined.
    - Rechecked 2026-11-07, company page and press, search summary ([AstroForge](https://astroforge.com/our-missions)): Vestri is still listed for 2026 on IM-3, with no launch found. Karman+’s first mission, High Frontier, is no earlier than 2027. Still nothing mined.
  - Matters: 6 Years of prospecting fits real cruise times. 20 Years to 120 kt a year has nothing behind it, and nothing against it.
  - **FarView, full text** ([arXiv 2404.03840](https://arxiv.org/abs/2404.03840)), read by the agent in the PDF. The whole array needs about 50 to 70 t of aluminum. About 5 t of landed equipment refines 10 to 15 t of metal a year. Rovers lay one 400-dipole subarray a lunar day, about 250 in all, over 4 to 8 years.
    - Matters: by area, the game’s fifth in 6 Years matches FarView’s pace. By mass it needs about 2,500 times FarView’s metal a year, so it waits on the lunar mine. The game’s array hears higher pitch than FarView’s dipoles can, so it stays heavier.

- **[Phipps et al., Review: Laser-Ablation Propulsion](https://www.researchgate.net/publication/225005755_Review_Laser-Ablation_Propulsion)** · Published, Journal of Propulsion and Power ([debris removal](https://arxiv.org/abs/1110.3835)).
  - Ablation thrust runs about 10⁻⁵ to 10⁻⁴ N per watt that lands, near 10⁻⁴ at its best.
  - Matters: the deflector laser needs about 9 TW with a 1 km mirror, or 0.1 TW with a 10 km one.
  - Used: the project audit, deflector laser. [calcs/late_game.py](calcs/late_game.py).
- **[Mahaffy et al. 1998, Galileo probe](https://link.springer.com/article/10.1023/A:1005091806594)** · Published ([helium abundance](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/98JE00695)).
  - Jupiter’s ³He/⁴He is (1.66 ± 0.05)×10⁻⁴. Helium is about 24% of its air by mass.
  - Matters: about 30 g of helium-3 per tonne of Jupiter’s air. It limits every fast fusion craft.
  - Used: the project audit, heavy impactor and helium-3 harvest.
- **[Project Daedalus, fuel](https://en.wikipedia.org/wiki/Project_Daedalus)** · Study.
  - Its helium-3 was to be mined from Jupiter’s air by balloon-borne robotic factories over 20 years. Stages: 46,000 t and 4,000 t of propellant.
  - Matters: 111 t of fuel per tonne of payload to 0.12c, about 3.9 times one ideal stage. The audit scales every fusion trip by that.
  - Used: the project audit, all fusion craft.
- **[NASA, antimatter production efficiency](https://ntrs.nasa.gov/api/citations/19990110316/downloads/19990110316.pdf)** · Study.
  - Accelerator production is about 10⁻⁹ efficient.
  - Used: the project audit, antimatter probe needs the swarm.
- **[Heavy water production](https://energyeducation.ca/encyclopedia/Heavy_water)** · Reference.
  - About one hydrogen atom in 6,500 in seawater is deuterium. Electrolysis takes about 850 kWh per kg of heavy water, the costly route.
  - Matters: a slow D-D bullet’s 83 kt of deuterium is cheap in energy and plentiful in the oceans.
  - Used: the project audit, heavy impactor.

- **[Palaszewski 2014, atmospheric mining in the outer solar system](https://ntrs.nasa.gov/api/citations/20140006386/downloads/20140006386.pdf)** · Study, NASA TM-2014-217892 ([2021 update](https://ntrs.nasa.gov/api/citations/20210018165/downloads/Palaszewski_Atmospheric%20Mining%20in%20the%20Outer%20Solar%20System%20ASC.pdf)).
  - Helium-3 is about 1.5×10⁻⁵ of Uranus’s air and 1.9×10⁻⁵ of Neptune’s. A 100 t gas-core nuclear aerospacecraft gathers 500 kg in 38 to 95 days. Uranus and Neptune are easier to mine than Jupiter or Saturn.
  - Matters: a helium-3 harvest of about 1.5 kt a Year needs about 150 kt of craft.
  - Used: the project audit, helium-3 harvest. Since 2026-10-29, the Helium-3 Harvest build, 1.5 kt a Year at first, which every bullet’s fuel waits on: `game/lib/sim/meetings.ts`. It doubles every 5 Years, Metzger et al. 2013’s pace with help from home, logged under Industry and big works. Retired 2026-11-13 with our bullets.
- **[CHORD](https://arxiv.org/abs/2607.09374)** · Under construction ([progress](https://spaceq.ca/chord-the-successor-to-chime-readies-for-first-big-test-this-fall/)).
  - 512 six-meter dishes at 300 to 1,500 MHz, a transit instrument that scans the sky as Earth turns. Complete by the end of 2027, commissioned in 2028.
  - Matters: Earth’s Year 0 sky watch is a drift scan, not an always-on watch of the whole sky.
  - Used: v2 Earth’s kit, the project audit.
- **[EMBRACE](https://www.researchgate.net/publication/234056794_EMBRACE_Results_from_an_aperture_array_for_radio_astronomy)** · Demonstrated, since 2011 ([SKA mid-frequency aperture array](https://arxiv.org/abs/2008.04583)).
  - 4,608 elements 12.5 cm apart near 1.2 GHz, forming many independent beams. Demonstrators reached about 100 m².
  - Checked 2026-10-18: the 4,608 are EMBRACE at Nançay, France, 70 m². Its twin at Westerbork, Netherlands, had 9,504 elements on 148 m², per a 2014 ASTRON talk ([Torchinsky](https://www.astron.nl/midaa2014/documents/MFAA_EMBRACE_Steve_Torchinsky.pdf), [EMBRACE@Nançay](https://ar5iv.labs.arxiv.org/html/1504.03854)).
  - Matters: an all-sky watch is a hundredfold scale-up of something that works.
  - Used: the project audit, all-sky watch.
- **[What exactly is 8-VSB anyway?](https://www.arrl.org/files/file/Technology/TV_Channels/8_Bit_VSB.pdf)** · Reference ([IEEE notes](https://site.ieee.org/scv-ces/files/2015/06/NTSC_8VSB.pdf)).
  - ATSC digital television keeps a pilot tone 11.3 dB below its average power, about 7%.
  - Matters: a modern world’s radio still carries pure tones, and tones are what a far listener catches.
  - Used: the project audit, a world’s hum.

- **[Neely 2025, the economic effects of a potential armed conflict over Taiwan](https://www.stlouisfed.org/-/media/project/frbstl/stlouisfed/publications/review/pdfs/2025/feb/economic-effects-of-potential-armed-conflict-over-taiwan.pdf)** · Published, Federal Reserve Bank of St. Louis Review ([Rhodium Group](https://rhg.com/research/taiwan-economic-disruptions/)).
  - Taiwan makes 92% of the most advanced logic chips. Domestic suppliers elsewhere have very limited room to replace them. Rhodium puts a blockade’s immediate cost above $2 trillion.
  - Matters: an invasion of Taiwan before 2035 leaves Earth with about half its compute at Year 0. A year’s blockade leaves two-thirds to all of it.
  - Used: v2 branches, [calcs/branches.py](calcs/branches.py).

## Earth’s character

- **[Arecibo message](https://en.wikipedia.org/wiki/Arecibo_message)** and **[Voyager Golden Records](https://en.wikipedia.org/wiki/Voyager_Golden_Record)** · History.
  - Earth’s first deliberate messages: a radio burst toward M13 in 1974, and records on two probes leaving the Solar System in 1977.
  - Matters: Earth chose to be found, at least once. Basis for Earth’s lean toward Open.
  - Used: v2 [The dials](HOLOS_GAME_CONCEPT.md#the-dials).
- **[Statement regarding METI and Active SETI, 2015](https://setiathome.berkeley.edu/meti_statement_0.html)** · Statement, signed by scientists and others.
  - Urges “vigorous international debate by a broadly representative body” before any more messages are sent.
  - Matters: the strongest real pull toward Hidden.
  - Used: v2 The dials. And v2 [How neighbors play](HOLOS_GAME_CONCEPT.md#how-neighbors-play), settled 2026-10-14: a people may answer before its Mind wakes. Earth’s own record, about ten aimed sends from 1974 to 2018 with none after the world was asked, is from the “Earth’s aimed messages” entry above. The people’s odds are this project’s.
- **[DART](https://en.wikipedia.org/wiki/Double_Asteroid_Redirection_Test)** · Demonstrated, 2022.
  - The first test of moving an asteroid by impact.
  - Matters: Earth guards against loss it can see coming. A real pull toward Cautious.
  - Used: v2 The dials.

## Seeing worlds

- **[Kaltenegger and Faherty 2021, the Earth transit zone](https://arxiv.org/abs/2107.07936)** · Published, Nature.
  - 1,715 stars within 100 pc could have seen Earth cross the Sun in the last 5,000 years. 75 within 100 ly see it now and have been reached by Earth’s radio.
  - Matters: a neighbor there can know Earth is a rocky world in the warm zone, not who lives on it.
  - Used: v2 Earth’s loud past.
- **[Terra Hunting Experiment](https://arxiv.org/abs/1806.00518)** · Study.
  - Ten years of nightly radial velocities on at least 40 bright Sun-like stars, to find Earth twins through the star’s own shimmer.
  - Matters: finding a small world takes Years even with a good instrument.
  - Used: v1 “Feeling small worlds takes Years”, spectrograph bank.
- **[Habitable Worlds Observatory](https://habitableworldsobservatory.org/home)** · Study, NASA, planned for the 2040s.
  - A large space telescope built to image Earth-size worlds and read their air.
  - Matters: no seat can read another’s air at Year 0. That waits for an instrument of this class.
  - Status in October 2026: no formal launch date. NASA aims at the 2040s, and one projection says 2041. The 2027 budget request asks $5 million for it, against $150 million enacted for 2026. Cost is put at $11 billion or more ([Wikipedia](https://en.wikipedia.org/wiki/Habitable_Worlds_Observatory), [Johns Hopkins](https://washingtondc.jhu.edu/news/habitable-worlds-observatory)).
  - Used: v1 starting kit. v2: still being built at Year 0. How far along is open, in the mock’s questions.

## The leads: real oddities at real stars

- **[Laliotis et al. 2023](https://arxiv.org/abs/2302.10310)** · Published.
  - Delta Pavonis shows an astrometric pull with only a faint trend toward and away, so its companion’s orbit likely faces Sol.
  - Used: v1 leads (“a giant, half seen”), `legacy/v1/home-mocks/leads.py`.
  - Gaia DR4, 2026-12-03: no orbit and no candidate. See Gaia DR4, The leads.
- **[Matthews et al. 2024, Epsilon Indi Ab](https://www.nature.com/articles/s41586-024-07837-8)** · Published, Nature.
  - JWST imaged a 275 K super-Jupiter: about 6 Jupiter masses, about 28 AU out, heavier and wider than the star’s sway foretold.
  - *Mass superseded 2026-11-07* by the 2026 paper below: 7.6 ± 0.7 Jupiter masses.
  - Used: v1 lead “Ember”, leads.py.
- **[Matthews et al. 2026, a second visit to Epsilon Indi Ab](https://arxiv.org/abs/2603.08780)** · Accepted, ApJ Letters, no journal reference yet. arXiv page read 2026-11-07.
  - New JWST photometry confirms ammonia and suggests thick clouds.
  - Re-fits the mass to 7.6 ± 0.7 Jupiter masses, eccentricity 0.24 (+0.11, −0.08). The ammonia step is 0.88 ± 0.08 mag, shallower than expected, and thick water-ice clouds are preferred.
  - Used: not yet. Bears on v2 open question 3.
- **[Kravtchenko et al., September 2026, ammonia mapped on Epsilon Indi Ab](https://arxiv.org/abs/2609.25784)** · Preprint.
  - JWST spectra from MIRI (October 2025) and NIRSpec (May 2026) securely detect ammonia and water, with weaker methane and a hint of carbon dioxide.
  - Rechecked 2026-11-07: still v1, no journal. Signal to noise: ammonia 15.6, water 10.8, methane 3.8, carbon dioxide 2.5, marginal.
  - Revised 2026-12-01: v2, November 12, 2026, abstract read on arXiv. Still no journal. It now also finds hydrogen cyanide at signal to noise 5.3, which likely means strong mixing of the air from below. Ammonia 14.4, water 11.3, and marginal phosphine 4.1, methane 3.8, acetylene 3.9, carbon dioxide 2.6. Ammonia and hydrogen cyanide are now seen on no colder exoplanet.
  - Matters: the most current data on the nearest imaged giant. Earth’s Year 0 lead must start from it.
  - Used: not yet. Bears on v2 open question 3.
  - Published since, checked 2027-01-01: A&A 715, A479, online December 1, 2026, [doi 10.1051/0004-6361/202663190](https://doi.org/10.1051/0004-6361/202663190). Crossref record only, the journal page refused, so the published signal to noise is not checked against v2.
- **[Beichman et al. 2025, Alpha Centauri A candidate](https://ui.adsabs.harvard.edu/abs/2025ApJ...989L..22B/abstract)** · Published, ApJL ([NASA release](https://science.nasa.gov/missions/webb/nasas-webb-finds-new-evidence-for-planet-around-closest-solar-twin/)).
  - Candidate S1: 3.5 mJy at 15.5 µm, 1.5″ from the star, contrast 5.5×10⁻⁵, unseen in two follow-ups. A giant-planet candidate, not a rocky world.
  - Matters: from Sol it is a real lead. v1 dropped it only because Veyra couldn’t see it.
  - Used: v1 leads (dropped). v2 open question 3.
- **[Feng et al. 2017, Tau Ceti](https://arxiv.org/abs/1708.02051)** · Published, AJ.
  - Four candidate signals under 4 Earth masses, at 20, 49, 160 and 642 days, after modeling color-dependent stellar noise.
  - Used: v1 lead “Chaff”, leads.py.
- **[MacGregor et al. 2016, Tau Ceti’s dust belt](https://arxiv.org/abs/1607.02513)** · Published, ApJ.
  - ALMA imaged the cold dust belt: nearly face-on, inner edge near 6 AU, and broad. It did not fit the belt’s tilt. The 35° comes from the paper below.
  - Used: leads.py.
- **[Lawler et al. 2014, Tau Ceti’s belt with Herschel](https://arxiv.org/abs/1408.2791)** · Published, MNRAS. Abstract read by an agent, 2026-10-13.
  - The belt is tilted 35° ± 10° from face-on.
  - Corrected 2026-10-13: this log credited the 35° to MacGregor et al. 2016. It is Lawler’s.
  - Used: leads.py takes it as the plane of the candidate planets.
- **[Pepe et al. 2011, 82 Eridani](https://arxiv.org/abs/1108.3447)** · Published, A&A.
  - Three super-Earths at 0.12, 0.20 and 0.35 AU around HD 20794, found by their tug.
  - Used: v1 lead “Brood”, leads.py.
- **Beta Hydri’s slow drift** · Published. Primary papers read by an agent, 2026-10-13: [Endl et al. 2002](https://arxiv.org/abs/astro-ph/0207512), [Zechmeister et al. 2013](https://arxiv.org/abs/1211.7263), [Laliotis et al. 2023](https://arxiv.org/abs/2302.10310), [Metcalfe et al. 2007](https://arxiv.org/abs/0704.1606).
  - Endl found a steady drift in its velocity and read it as a distant companion. Zechmeister found the drift smaller and unsteady, and said it might follow the star’s magnetic cycle. Laliotis suspects the same and could not confirm it.
  - The star’s activity cycle is about 12 years (Metcalfe). The velocity signal runs 12 to 15 years.
  - Corrected 2026-10-13: this log said two studies tie the drift to the magnetic cycle. They suspect it. None shows it. A [2025 study](https://www.aanda.org/articles/aa/full_html/2025/06/aa54730-25/aa54730-25.html) also finds a cycle of about 12 years.
  - Used: v1 lead “Beacon”, leads.py.
  - Gaia DR4, 2026-12-03: a one-year candidate orbit, likely noise by this project’s reading. See Gaia DR4, The leads.
- **[Llop-Sayson et al., September 2026, Epsilon Eridani b](https://arxiv.org/abs/2609.19131)** · Accepted, AJ. v2, October 6, 2026, arXiv page read 2026-11-07.
  - About 0.91 ± 0.06 Jupiter masses. The imaging interpretation depends on the model.
  - A Roman Coronagraph contrast of 2 × 10⁻⁹ would rule out all cloudy models.
  - Used: v1 research baseline. Preserve its candidates and alternative fits.
- **[Sanghi et al. 2026, Worlds Next Door III](https://arxiv.org/abs/2602.23423)** · Accepted, AJ. An IPAC listing gives 2026AJ....171..225S, search summary. arXiv page read 2026-11-07.
  - JWST NIRCam did not see Epsilon Eridani b, to a 5σ contrast of about 3 × 10⁻⁷ near 1″. The star’s age is revised to 1.1 ± 0.1 billion years. The planet should be 150 to 200 K.
  - Its non-detection points to a metal-rich air or water clouds, or both.
  - Matters: the nearest giant to be looked for directly is fainter than simple models said.
  - Used: not yet.
- **[Project Hephaistos IV, July 2026](https://arxiv.org/abs/2607.09460)** · Preprint.
  - Infrared candidates D and E resolve into foreground stars and background galaxies.
  - *Corrected 2026-11-07,* abstract read: the excess at D and E comes from background galaxies within about 1″, a dust-obscured galaxy at z ≈ 0.9 for D and a dusty starburst at z ≈ 0.4 for E. The stars are normal M dwarfs. There are no foreground stars in it. Still a preprint.
  - Matters: a heat clue can turn out to be something else. It explains these two, not every candidate.
- **[Ren et al. 2026, Hephaistos candidates in archival data](https://arxiv.org/abs/2607.03619)** · Accepted, MNRAS, [doi 10.1093/mnras/stag1558](https://doi.org/10.1093/mnras/stag1558). Abstract read 2026-11-07. Authors include Garrett, Wright and Siemion.
  - B has a radio counterpart. A shows suggestive radio evidence. C has a near-infrared companion. E, F, H and J are marginal. D and I showed no contamination in the archives. They call for dedicated follow-up.
- **[Korn et al. 2026, Project Hephaistos III](https://arxiv.org/abs/2607.25701)** · Preprint. Abstract read 2026-11-07.
  - Ten objects. The stars look normal and the excess is still unexplained. They suggest JWST or ALMA.
  - Matters, both: the two that JWST checked were galaxies. The rest are open.
  - Disputed 2027-01-01: a preprint, Rodriguez 2026, counts A, B and G as explained by background galaxies and C and D as having background sources beside them, and leaves only F viable. Ren et al.’s v2 still finds no sign of a background source at D, E, F and I. See Monthly recheck, 2027-01-01.
  - Used: v1 “Infrared follow-up is specific”.
- **[Lim et al., August 2026, TRAPPIST-1 f](https://arxiv.org/abs/2608.17207)** · Published, AJ 172, 2026, [doi 10.3847/1538-3881/ae990a](https://doi.org/10.3847/1538-3881/ae990a). DOI from the v2 arXiv page, volume from a search summary.
  - JWST excludes hydrogen-helium atmospheres above about 20 mbar at 95% confidence in its cleaner visits.
  - Matters: a null result is knowledge, but excluding one air doesn’t make a world airless.
  - Used: v1 “A null result is knowledge”.

## Earth’s leads, as of October 2026

What Sol’s own instruments have found nearby. For v2 open question 3.

- **Lead systems, checked 2026-10-19** · Mixed. Read through Wikipedia’s pages and their tables, and Nari et al.’s abstract. For the drawing of each lead’s whole system.
  - *Proxima Centauri.* M5.5, 0.122 Suns, 0.154 Sun radii, 0.00157 Suns bright, 2,992 K (Kervella et al. 2017, Pineda et al. 2021). d: 5.12 days, 0.0288 AU, at least 0.26 Earths. b: 11.19 days, 0.0485 AU, at least 1.06 Earths (Suárez Mascareño et al. 2025). c: disputed, 1,928 days, 1.49 AU, at least 5.8 Earths by Damasso et al. 2020, its signal read as systematics by Artigau et al. 2022, and not confirmed by NIRPS in 2025. Alpha Centauri A and B are about 12,950 AU away. A 2017 claim of dust is now read as a flare ([Proxima Centauri](https://en.wikipedia.org/wiki/Proxima_Centauri), [Proxima c](https://en.wikipedia.org/wiki/Proxima_Centauri_c)).
  - *82 Eridani.* G6, 0.69 Suns bright, 5,473 K. b: 18.3 days, 0.126 AU, at least 2.15 Earths. c: 89.7 days, 0.363 AU, at least 2.98. d: 647.6 days, 1.354 AU, eccentricity 0.45, at least 5.82 ([Nari et al. 2025](https://arxiv.org/abs/2501.17092), [82 Eridani](https://en.wikipedia.org/wiki/82_Eridani)). The 2011 forty-day world is now read as the star’s turning. Dust at about 22 to 27 AU (Kennedy et al. 2015).
    - *Superseded in part:* Pepe et al. 2011’s three worlds at 0.12, 0.20 and 0.35 AU, above. The middle one is gone.
  - *Luyten’s Star.* M3.5, 0.0088 Suns bright, 3,382 K. c: 4.72 days, 0.036 AU, at least 1.18 Earths. b: 18.65 days, 0.091 AU, at least 2.89, at the warm zone’s inner edge. Candidates d and e at 0.71 and 0.85 AU, about 10 Earths each, not confirmed (Astudillo-Defru et al. 2017, Tuomi et al. 2019, Pozuelos et al. 2020; [Luyten’s Star](https://en.wikipedia.org/wiki/Luyten%27s_Star)).
    - Used since 2026-11-09: b and c in the Mind’s leads, lib/mind/leads.ts. The Mind had said Luyten’s Star has no worlds.
  - *Fomalhaut.* A4, 16.6 Suns bright, 8,590 K. No world confirmed. A belt at 8 to 12 AU, dust between 35 and 133 AU, and the main ring at 133 to 158 AU, its middle about 15 AU off the star (Gáspár et al. 2023 with JWST, and ALMA). JWST’s “Great Dust Cloud” proved to be behind it. Companions 0.9 and 2.5 ly out ([Fomalhaut](https://en.wikipedia.org/wiki/Fomalhaut)).
  - *Warm zones.* Kopparapu et al. 2013’s conservative limits, this project’s arithmetic: Proxima 0.042 to 0.082 AU, 82 Eridani 0.83 to 1.45, Luyten’s Star 0.098 to 0.19. Nari et al. give 82 Eridani’s wider, optimistic zone, 0.63 to 1.52.
  - Not known, and not drawn as known: most orbits’ tilts, and every world’s size.
  - Used: game/lib/game/systems.ts and game/components/system-art.tsx, each lead’s system on its page, 2026-10-19.

- **[Proxima Centauri b](https://en.wikipedia.org/wiki/Proxima_Centauri_b)** · 4.24 ly. Read through Wikipedia, 2026-10-19. Found in 2016 by the Pale Red Dot team ([Anglada-Escudé et al. 2016](https://doi.org/10.1038/nature19106), Nature 536, 437).
  - At least 1.055 ± 0.055 Earths, an 11.185-day year, 0.0485 AU out, its orbit near circular (Suárez Mascareño et al. 2025). About 65% of Earth’s sunlight, about 234 K at equilibrium. It does not cross its star as seen from here. Whether it has air is unknown.
  - Its star flares, brightening up to a hundredfold in hours, with 10 to 60 times Earth’s X-ray and ultraviolet, and winds that could strip air (Ribas et al. 2016, Garraffo et al. 2016). Proxima d was confirmed in 2022. Proxima c stays disputed.
  - Its warm zone, 0.042 to 0.082 AU, is this project’s: [Kopparapu et al. 2013](https://doi.org/10.1088/0004-637X/765/2/131)’s runaway greenhouse and maximum greenhouse limits, at the star’s 0.0016 Suns.
  - At 0.0485 AU and 4.24 ly it sits 37 thousandths of an arcsecond from its star, inside the Infrared Telescope’s limit of 56. “No telescope we have can read its air” rests on this project’s 2040, where the Infrared Telescope’s story says none can read a neighbor’s air.
  - Matters: the nearest world we know, and the reason the two roads go where they go.
  - Used: game/lib/game/leads.ts, the lead “A world next door”, and game/lib/game/reach.ts, the roads to Proxima at 4.24 ly, 2026-10-19. From the Laser Sail Array’s plateau it climbs about 50° up: this project’s reckoning at Dec −62.68°.

- **Proxima b seen from the ground, 2026-10-31.** For audit 3.3.
  - **[Bugatti et al. 2025, “Simulating RISTRETTO: Proxima b detectability in reflected light”](https://doi.org/10.1051/0004-6361/202556398)** · Published, A&A 702, A230 ([arXiv 2509.07644](https://arxiv.org/abs/2509.07644)). Checked 2026-10-31 by abstract summary. Simulations of RISTRETTO, a spectrograph fed by extreme adaptive optics on the VLT, find Proxima b in reflected light in about 55 hours, with its inclination, true mass and broadband albedo, if its air is Earth-like. Oxygen and water in about 85 hours. UNIGE expects it installed in 2030.
    - Matters: by Year 0, Earth has seen Proxima b, though not read its air.
    - Used: lib/sim/proxima.ts `proximaSeen`, and Proxima b’s lead and the Mind’s words. Since 2026-11-09 also its source note in lib/game/sources.ts, which says what the 2030s catch is rolled for this game, and lib/mind/leads.ts, which gives the Mind that mass in place of the least mass, so it no longer calls a heavy Proxima b bare rock.
  - **[Palle et al. 2023, “Ground-breaking exoplanet science with the ANDES spectrograph at the ELT”](https://arxiv.org/abs/2311.17075)** · Preprint. Checked 2026-10-31 by search summary. Proxima b found in about 6 hours, oxygen alone in about 320 hours, about 45 nights, at 5 sigma.
    - Matters: oxygen is a long campaign, so its air can be unread at Year 0.
    - Used: the same.
  - **Brightness by kind, this project’s samples:** bare rock 0.08 to 0.16, as the Moon’s 0.12 and Mercury’s 0.09, rock under cloud and air 0.2 to 0.4, a small gas world 0.3 to 0.5, measured to about 0.04, never under 0.05, about the darkest rock known.
- **Proxima b’s nature, drawn, 2026-10-22.** For arrivals on Reach. Nothing new read: each piece is logged elsewhere here.
  - Its least mass, 1.055 Earths, 0.0485 AU out from a star of 0.00157 Suns: the entry above.
  - The cosmic shoreline with Pass et al. 2025’s factor of 3.1 for a fully convective red dwarf, and each world’s luck of 0.5 in the log: calcs/seed.py’s, under “Kinds of worlds”.
  - Rock gives way to gas at 2.0 Earths: Chen and Kipping 2017, logged and read at source.
  - Its age, 4.2 to 6.7 billion years, drawn evenly: Alpha Centauri A’s 20 ages in Ware et al. 2026. That Proxima shares its system’s age is general knowledge, not a source read.
  - This project’s arithmetic: at its least mass Proxima b sits about 0.85 below the shoreline in the log, so it keeps air in about 1 draw in 20. Over 20,000 draws: bare rock 81%, a small gas world 15%, air 4%, forests among it 1.9%.
  - What a flyby sees: Eubanks et al. 2026, logged, about 20 m at best and 200 m at a miss of 100,000 km. So haze, bare ground, cloud and sea, and patches of forest show. Microbes and oxygen don’t. That a probe also reads its air is this project’s, from Daedalus’s 450 t of payload.
  - From general knowledge, not a source read: plants under a red star would look dark, as Kiang et al. 2007 argue.
  - Matters: the lead said bare rock and air were roughly even. The physics the seed uses makes bare rock far likelier, so since 2026-10-22 the lead says bare rock is likely, air unlikely and a gas world very unlikely. Pass et al. 2025 list the rocky red dwarf worlds measured bare: LHS 3844 b, TRAPPIST-1 b and c, LTT 1445 A b, GJ 1132 b. Nguyen et al. 2026’s models keep air only on the largest, most temperate.
  - Used: game/lib/sim/proxima.ts, the visits in game/lib/sim/knowledge.ts, the readings on Proxima’s lead, and its destination on Reach.
  - Checked 2026-11-07, search summary: “Star-planet interaction in the Proxima system”, A&A, July 2026. From 117 ESPRESSO spectra, flares appear locked to Proxima d’s orbit at at least 99.8%. No new NIRPS planet paper in 2026. Proxima c is still unconfirmed.

- **[Alpha Centauri A’s candidate, S1](https://arxiv.org/abs/2508.03814)** · 4.4 ly. Imaged once by JWST in August 2024, missed in February and April 2025, with a 52% chance its orbit hid it. JWST observed it again on August 11 and 12, 2026: [programme 12628](https://www.stsci.edu/jwst-program-info/program/?program=12628), 4.5 hours with its mid-infrared spectrometer, seeking ammonia in the planet’s light. The data are archived and no result is published as of 2026-10-13. Rechecked 2026-11-07 on [STScI’s visits page](https://www.stsci.edu/jwst-program-info/visits/?program=12628): a background visit August 11, 22:37 to August 12, 01:16 UT, then the target to 03:03 UT, both archived, the programme completed, PI Aniket Sanghi. Still no result, talk or preprint. The proposal says a bright background star blocks any further try until about 2030. Agent, from STScI’s pages. Adopt the result when it is out.
- **[Barnard’s Star](https://ui.adsabs.harvard.edu/abs/2025ApJ...982L...1B/abstract)** · 6 ly. Four sub-Earths confirmed in 2025 after decades of false claims. Basant et al., MAROON-X and ESPRESSO.
- **[82 Eridani d](https://arxiv.org/abs/2501.17092)** · 19.7 ly. At least 5.8 Earth masses, 650 days, eccentricity 0.45, swinging through the warm zone of a Sun-like star. Nari et al. 2025. Its air waits for the Habitable Worlds Observatory.
  - *Checked 2026-10-17, by search:* at least 5.82 Earth masses, 1.354 AU out, from Nari et al. as quoted by [Wikipedia](https://en.wikipedia.org/wiki/82_G._Eridani_d) and press. The star gives 0.687 Suns of light ([Wikipedia](https://en.wikipedia.org/wiki/82_G._Eridani)). Its conservative warm zone is 0.833 to 1.450 AU ([Kane 2026](https://arxiv.org/abs/2605.26217), accepted, PASP, arXiv page read 2026-11-07). So the world swings from 0.74 to 1.96 AU, inside the warm zone’s inner edge and well past its outer one.
  - Kane 2026, from its summary: d’s eccentric orbit likely clears other rocky worlds from the warm zone. No new planets.
  - Used: its lead page in the Scan tab, drawn and measured.
- **[Fomalhaut’s collisions](https://phys.org/news/2025-12-hubble-captures-rare-collision-nearby.html)** · 25 ly. Its “planet” was a dust cloud from a collision, and a second cloud, cs2, appeared in 2023 Hubble images. Kalas and colleagues, December 2025. Theory expected one such collision in 100,000 years or longer, and two were seen in 20 years, close together on the belt’s inner side ([ESA release](https://www.esa.int/Science_Exploration/Space_Science/Hubble_sees_asteroids_colliding_around_nearby_star)). Used: the v2 mock’s Fomalhaut screen. Its third cloud is the seed’s, not real.
  - *Checked 2026-10-17, by search:* the first cloud, cs1, was first seen in 2004, and its path curved away from the star by 2013, as starlight pushes fine dust. cs2 sits 1.26 arcseconds, 23.4 AU, from where cs1 was found. Kalas’s team has Hubble time to watch cs2 for three years, to see if it fades ([Sky & Telescope](https://skyandtelescope.org/astronomy-news/did-asteroids-collide-near-fomalhaut-again/), [ESA/Hubble heic2512](https://esahubble.org/news/heic2512/)).
  - Used: its lead page in the Scan tab. The explanations and their words are the Mind’s, from Year 0’s science.
  - *Checked 2026-10-28, by search:* [Avsar, Wagner, Apai, Stark and Rebollido 2026](https://arxiv.org/abs/2603.07376), accepted, ApJL. Abstract read through a fetch summary. Two collisions in 20 years fit if the main belt holds about 200 to 360 Earth masses. Bodies grow to about 380 km. They put collisions of 100 km bodies inside the belt at about 0.086 a year, and expect more to be seen. No JWST result on cs2 was found yet. Kalas’s NIRCam program should give grain size, ice, and how fast the cloud spreads ([ScienceDaily](https://www.sciencedaily.com/releases/2025/12/251225035346.htm)).
  - Matters: the “one in 100,000 years” is the old expectation. A heavy belt now explains the rate without one old breakup.
- **[GJ 887 d](https://arxiv.org/abs/2602.08929)** · 10.7 ly. Published, A&A, March 4, 2026, “RedDots: Multiplanet system around M dwarf GJ 887”. Search summary and press. Added 2026-11-07.
  - A 50.77-day orbit in the warm zone, at least about 6.1 Earth masses. Four planets in all.
  - Matters: by one summary, the second nearest warm-zone planet known, after Proxima b. This project’s reading, not the paper’s: its least mass is past Chen and Kipping’s 2.0 Earths, so a small gas world is likelier than rock.
  - Used: not yet. Missing from the warm-zone list under Where neighbors can live and from Earth’s leads.
- **[GJ 3378 b](https://arxiv.org/abs/2605.16499)** · 25 ly, 7.72 pc. Robertson et al. 2026. arXiv says accepted, AJ. Sci.News cites ApJ 1005, 32. The venue is unresolved. Search summary only. Added 2026-11-07.
  - Revised to 21.45 days and at least 2.3 ± 0.4 Earth masses, from 5.26 Earths and 24.73 days. In the conservative warm zone, near the cosmic shoreline.
  - Used: not yet.
- **Tau Ceti, rechecked 2026-11-07** · Search summaries. No 2026 velocity paper settles its planets. NASA’s archive flags e as a false positive, and g, h and f as confirmed but controversial. One unrefereed March 2026 preprint on ResearchGate is not logged. Delta Pavonis and Beta Hydri: nothing new. Gaia DR4 is the next likely update for both.
  - Gaia DR4, 2026-12-03: nothing for Tau Ceti or Delta Pavonis, a likely spurious one-year orbit for Beta Hydri. See Gaia DR4, The leads.
- **[The Wow! signal, revised](https://arxiv.org/abs/2508.10657)** · 1977. Archival Ohio SETI data put it above 250 Jy at 1420.726 MHz, from two fields near 19h26m, −27°. Méndez and colleagues propose a hydrogen cloud brightened by a flare ([part I](https://arxiv.org/abs/2408.08513)). Rechecked 2026-11-07: part II is still “to be submitted to ApJ”.
- **[3I/ATLAS](https://aasnova.org/2026/01/28/monthly-roundup-interstellar-visitor-3i-atlas/)** · An interstellar comet, found July 2025. Its water is rich in deuterium and it may be older than the Sun ([ESO](https://www.eso.org/public/news/eso2608/)). Its push off course fits ordinary outgassing ([preprint](https://arxiv.org/abs/2511.07450)). A radio search found only human interference ([report](https://www.sciencedaily.com/releases/2026/06/260621060309.htm)). That ATA search is published, AJ 172(1):1, June 2026, [doi 10.3847/1538-3881/ae6651](https://doi.org/10.3847/1538-3881/ae6651), search summary. FAST found nothing ([arXiv 2603.19023](https://arxiv.org/abs/2603.19023), search summary. Published, ApJ 1006, 163, July 22, 2026, by arXiv’s record, checked 2026-12-01), and Breakthrough Listen at Green Bank found nothing down to 100 mW ([arXiv 2512.19763](https://arxiv.org/abs/2512.19763), preprint, submitted to RNAAS). Checked 2026-11-07. Two late-October 2026 preprints, abstracts read by the agent 2026-12-01: its push off course holds far from the Sun, and water, a more volatile ice or a very volatile one all fit it ([Królikowska et al., arXiv 2610.38485](https://arxiv.org/abs/2610.38485), accepted by A&A). Its dust is almost all glassy silicate, crystals under 5.3%, so it was barely heated ([Thomas, Kelley et al., arXiv 2610.37540](https://arxiv.org/abs/2610.37540), submitted to ApJL).
- **Gliese 12 b** · 39.7 ly. Published: [Kuzuhara et al. 2024](https://arxiv.org/abs/2405.14708), ApJL 967, L21, and [Turner et al. 2025](https://arxiv.org/abs/2506.20564). Abstracts read 2026-10-12.
  - A world 0.93 to 0.96 Earth radii and about 0.95 Earth masses, every 12.76 days around a quiet M3 star. About 315 K with no air. Rocky, and unlikely to have kept its first gas.
  - Matters: the nearest known temperate Earth-size world that crosses its star. Its air is unread.
  - Used: a re-read in the first mock, and a follow-up observation of its day side.
- **[LHS 1140 b](https://arxiv.org/abs/2403.13265)** · 48.8 ly. Damiano et al. 2024. Abstract read 2026-10-12.
  - JWST’s crossing spectrum rules out hydrogen-rich air, which leaves a water world. It favors heavier air, perhaps nitrogen, with modest confidence.
  - **[Cherubim et al. 2026](https://arxiv.org/abs/2607.14326)** · Published, Science, July 16, 2026. I read the abstract. Helium escaping LHS 1140 b, seen from Magellan in 2024 and not in 2025, so the escape varies. None at LHS 1140 c. The upper air is helium, short of hydrogen, with heavier gases held below. Claimed as the first sign of kept air on a rocky warm-zone world.
  - **[Bennett et al. 2026](https://arxiv.org/abs/2608.13473)** · Preprint, August 2026. Read through a search summary. No helium in four JWST NIRISS transits, 2023 to 2026. The best ground model is rejected at over 3 sigma in each. The ground detection may be spurious, though helium seen in under half of crossings can’t be ruled out.
    - Published since, checked 2027-01-01: ApJL 1014, L13, December 22, 2026, [doi 10.3847/2041-8213/aecd7e](https://doi.org/10.3847/2041-8213/aecd7e). The journal abstract has the numbers above, read by the agent. arXiv still shows v1.
  - **[No persistent helium absorption, 2026](https://arxiv.org/pdf/2608.19120)** · Preprint, August 2026. Title only. A second analysis of the same four transits, with the star’s own helium varying between epochs.
  - **[Gressier, Cadieux, Doyon et al. 2026](https://arxiv.org/abs/2608.19120)** · Preprint, submitted to ApJL. Abstract read 2026-11-07. This is the paper above, now read past its title.
    - Published since, checked 2026-12-01: ApJL 1012, L37 (2026), [doi 10.3847/2041-8213/aebf65](https://doi.org/10.3847/2041-8213/aebf65), arXiv v2 of November 26 and its abstract read. Each visit disfavors the ground detection at 2.6 to 3.7 sigma, and together they disfavor a lasting signal at 4.5 sigma. If the ground signal is the planet’s, such loss happens in about 22% of crossings, +17 or −12. The star’s own helium line varies between epochs and may explain it.
    - No helium at b or c, from 4 transits of b and 2 of c. b’s 3σ limits are 0.72 to 1.21%.
    - The joint data disfavor a steady version of the 1.24 ± 0.23% ground detection at 4.5σ. If the escape is real, it shows in about 22% of transits (+17, −12). Or the star’s own helium explains it. The 2024 depth tracks the seeing, a hint of an instrument effect.
    - Matters: it strengthens “disputed”.
  - Rechecked 2026-11-07: Bennett et al. is still v1, submitted to AAS journals. No new JWST transmission or eclipse result for LHS 1140 b in 2026. The 2024 nitrogen hint at 2.3σ stays.
  - Matters: as of October 2026 whether LHS 1140 b keeps air is disputed. The heavier air of 2024 is still a modest hint.
  - Corrected 2026-10-28: this log said by 2040 Earth knows it keeps air. Game text now calls it disputed. The first mock’s finding, that it keeps a heavy air, is the mock’s own.
  - Corrected 2026-10-12: this log had it as a water world or a small gas world. The 2024 paper already rules the gas world out.
  - Used: a follow-up re-read in the first mock.
- **[Terra Hunting Experiment](https://www.iac.es/en/projects/harps3-high-accuracy-radial-velocity-planet-searcher)** · HARPS3 began work in summer 2026 on La Palma: every clear night for ten years, on at least 40 bright Sun-like northern stars. By 2040 its results are in. If a neighbor’s world sits in its sample and is heavy enough, Earth found it.
  - *Corrected 2026-11-07:* HARPS3 did not begin. Its cryostat exploded “on the day we were due to obtain first-light in June 2026”, per a [Royal Society meeting listing](https://royalsociety.org/science-events-and-lectures/2027/01/finding-earths/) for January 25 and 26, 2027 (page read). The talk covers the detector repair and “the long anticipated start of the Terra Hunting Experiment”. No new start date. Status: a meeting listing, not a paper.
  - Matters: ten years from a 2027 start or later still ends near 2037 to 2040, so “by 2040 its results are in” is now tight, not safe.
- **Barnard’s Star, more detail** · Published. [Basant et al. 2025](https://arxiv.org/abs/2503.08095) and [Stefanov et al. 2025](https://arxiv.org/abs/2410.00577), A&A 693, L3. Abstracts read 2026-10-12.
  - Four worlds at 2.34, 3.15, 4.12 and 6.74 days, 0.19 to 0.34 Earth masses. Nothing over 0.57 Earths in its warm zone, 10 to 42 days. No crossings in TESS data.
  - Used: a re-read in the first mock. Its 2040 limit, a third of an Earth, is the mock’s.
  - Checked 2026-11-07, search summary: Byrne et al., MNRAS, June 24, 2026, on the four worlds’ stability, makeup and history. Likely airless, possibly short of water. No fifth planet.
- **Day-side heat as a test for air** · Published. [Greene et al. 2023](https://arxiv.org/abs/2303.14849) and [Zieba et al. 2023](https://arxiv.org/abs/2306.10150). Abstracts read 2026-10-12.
  - JWST measured the day-side glow of TRAPPIST-1 b and c at 15 microns. b is most likely bare rock. c has no thick carbon dioxide air.
  - Matters: a real way to ask a red star’s rocky world whether it has air, without reading the air itself.
  - Used: the Gliese 12 b follow-up in the first mock. Its cool day side is the mock’s.
  - **[Gillon et al. 2026, TRAPPIST-1 b and c phase curves](https://arxiv.org/abs/2509.02128)** · Published, Nature Astronomy 10, 674 (2026). Search summary only, added 2026-11-07. No thick air on either. b’s day side is about 490 K, like bare rock. c’s is about 369 K, a thin oxygen air or a bright bare surface.
  - **[GJ 3929 b, the first complete Rocky Worlds DDT data set](https://arxiv.org/abs/2606.07511)** · Preprint, June 2026. Search summary only, added 2026-11-07. Eclipse ratio 0.87 ± 0.09, bare rock or an air that moves little heat. Published since, checked 2026-12-01 on arXiv’s record: ApJL, [doi 10.3847/2041-8213/ae8018](https://doi.org/10.3847/2041-8213/ae8018), v2 of July 31, 2026. Volume not read. The earlier 2025 paper is now ApJ 995, L52. No 2026 DDT result found for LTT 1445 A b, Gliese 12 b or LHS 1140 b. TRAPPIST-1 e’s 15-transit follow-up has no result yet.
  - **[Ih, Kanodia et al. 2026, LTT 1445 A b and c in eclipse](https://arxiv.org/abs/2611.17300)** · Preprint, November 12, 2026, submitted to AAS Journals. Abstract read 2026-12-01. Rocky Worlds DDT, MIRI at 15 µm. Planet b glows at about 528 K, a dark bare rock. Carbon dioxide under 0.6 mbar and the whole air about 0.1 bar or less, “no substantial atmosphere”. Planet c rules out only thick carbon dioxide air, 1 bar or more. Planet b is the closest yet to the cosmic shoreline seen in eclipse, so the shoreline can’t lie much farther toward the airless side than predicted.
    - Matters: confirms LTT 1445 A b as airless, as the list below already has it, and the shoreline our draw uses.
- **Observations and studies in the first mock, added 2026-10-12.** Seven of them and two arrivals fill the first session’s quiet half-minutes. From 2026-10-13 the ones that only read old records are studies, which the Mind runs on its own.
  - Real, as logged here: Gliese 12 b, Barnard’s four worlds, Tau Ceti’s four signals, Epsilon Indi’s giant, LHS 1140 b, Fomalhaut’s clouds.
  - The mock’s own: the reading each observation returns in 2040. Which two Tau Ceti signals hold, the limit inside Epsilon Indi’s giant, Gliese 12 b’s cool day side, how firm LHS 1140 b’s air is, and Fomalhaut’s shared orbit.
  - Real arrivals: Earth’s 2009 message reaches Kappa¹ Ceti at Year 0.1, and its 2003 message reaches Gliese 208 at Year 0.8.
  - Godview labels each one, so no invented result reads as real.
- **Observations in the second mock, added 2026-10-13.** The first hour away: the infrared telescope reads three worlds and finds a fourth.
  - Real, as logged here: oxygen with methane reads as life only in context (Krissansen-Totton et al.). Nitrogen dioxide has natural sources (Kopparapu et al. 2021). Long-lived industrial gases show in the mid-infrared (Lin et al. 2014). Daedalus was designed for 12% of light speed and Starshot for 20%.
  - The mock’s own: what each reading shows. Life and a trace of nitrogen dioxide at Gliese 432 A’s world. A world at Alpha Centauri A with several times the carbon dioxide it should hold. 82 Eridani d as a small gas world. A Year a reading, and a fifth of a Year to image a near star’s warm zone.
  - Checked 2026-10-13, see “What a dead world leaves” under [Reading air](#reading-air): carbon dioxide put into air stays for centuries to millennia, and the telescope’s light runs from about 0.2 to 1.8 microns.
  - Depends on a pending result: this game’s dead world orbits Alpha Centauri A at 1.45 AU. If JWST’s August 2026 observation confirms a giant in that warm zone, the checker must treat it as a known planet, and the seed could not put a world there.
- **Searches, settled 2026-10-13.** A search is a standing order for an idle instrument, and it returns candidates.
  - Real sweeps already logged here: Breakthrough Listen on 1,327 near stars (Price et al. 2020), Project Hephaistos on millions of stars for waste heat, and the Terra Hunting Experiment on 40 bright stars for ten years.
  - Matters: Hephaistos shows that candidates from a wide sweep can be something else. Its best turned out to be background galaxies.
  - *Corrected 2026-11-07:* only two were checked closely, D and E, and both were background galaxies. Ren et al. and Hephaistos III leave most of the rest open. See Project Hephaistos IV under The leads.
  - From general knowledge, not a source read: observatories fill the time between pointed programmes with surveys.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), and both mocks.
- Earlier entries also apply: Epsilon Indi Ab, Delta Pavonis, Tau Ceti, Beta Hydri, Epsilon Eridani b, TRAPPIST-1 f and the Earth transit zone, where Teegarden’s Star enters about 2050.

- **Where the leads sit, for the leads screen.** Added 2026-10-17. Positions of 82 Eridani (Gl 139), Fomalhaut (Gl 881), Luyten’s Star (Gl 273) and every star where a game in the pool can feel a world, 70 in all.
  - Found: catalog stars match the HYG list in data/stars.json by Gliese or HIP name. The rest match the Gaia Catalogue of Nearby Stars (Gaia Collaboration, Smart et al. 2021) by Gaia EDR3 id, from .cache/gcns-100ly.csv. All 70 matched.
  - Matters: each lead is drawn at its real direction and the game’s distance, so the map is the real sky near Sol.
  - Used: game/lib/game/leads.json, built by game/scripts/leads.mjs, and the leads screen.

## Reading air

- **[Krissansen-Totton et al., published 2026](https://arxiv.org/abs/2507.14771)** · Published, [Astrobiology](https://doi.org/10.1177/15311074261477497). Read through a search summary 2026-10-28.
  - Broad wavelength coverage is needed to read oxygen and methane as life, not geology.
  - From 0.26 microns, for ozone in a Proterozoic-like world, to 1.7, for methane and carbon dioxide. Signal to noise 20 to 40.
  - Used: v1 “Instruments shift the odds”, air projects.
  - Checked 2026-10-28: the game’s telescope reads water, oxygen and ozone, not methane, as Latouf et al. 2024 find methane at Earth’s level unreadable. The Infrared Telescope’s line no longer promises methane.
- **[Theiling 2026](https://www.pnas.org/doi/10.1073/pnas.2520594123)** · Published, PNAS 123 (33), August 14, 2026. Read through a summary. Uses Earth’s chemical history as a template. A world crossing from chemistry to life would be the richest find, but spreading life recycles and erases its early chemistry.
  - Matters: backs Reinhard et al. 2017. A young living world may lack the signs we expect, so hidden microbes read as a lifeless sea.
- **[Juice’s look back at Earth, 2024](https://www.esa.int/Science_Exploration/Space_Science/Juice/Juice_confirms_that_Earth_is_habitable)** · ESA press release. Flying past Earth on August 20, 2024, Juice found oxygen, ozone, carbon dioxide and water. A repeat of Sagan’s 1990 Galileo test, mostly to calibrate instruments.
  - Matters: it shows habitability, not life. Earth seen from afar reads only as a place life could be.
- **K2-18 b and dimethyl sulfide** · 124 ly, outside the game’s 50. A warning, not a lead.
  - Madhusudhan et al. 2025 reported DMS or DMDS at about 3 sigma from JWST. Reanalyses found the evidence insufficient ([arXiv 2505.13407](https://arxiv.org/abs/2505.13407)) and searched trace gases more broadly ([arXiv 2505.10539](https://arxiv.org/abs/2505.10539)). DMS also forms without life.
  - Unverified: a September 2026 survey of ten worlds said to favor absorption at K2-18 b. Not found.
  - Rechecked 2026-11-07, through search summaries. The broad search across 661 trace gases, Pica-Ciamarra, Madhusudhan et al. ([arXiv 2505.10539](https://arxiv.org/abs/2505.10539)), was revised April 22, 2026 and accepted in ApJL. It again leaves DMS and DMDS among the gases that fit, weakly, and says more observations must tell them apart. Welbanks et al. 2026 found a similar 3 sigma preference, shared with three other molecules. A July 2026 preprint, not peer reviewed, found the DMS evidence not robust to reasonable changes in method. Still contested. The September 2026 survey above is still not found.
  - Matters: a single molecule at 3 sigma is where the Mind starts asking, never where it concludes.
- **[Hurowitz et al. 2025, Sapphire Canyon at Cheyava Falls](https://www.jpl.nasa.gov/news/nasa-says-mars-rover-discovered-potential-biosignature-last-year/)** · Published, Nature 645, 332, [doi 10.1038/s41586-025-09413-0](https://doi.org/10.1038/s41586-025-09413-0). Read through NASA’s release and search summaries, 2026-11-07.
  - Perseverance’s core from the Cheyava Falls rock in Jezero Crater holds minerals that seem to have formed in reactions between mud and organic matter, a potential sign of past microbes. Non-living chemistry can’t be ruled out.
  - The test that settles it needs the core on Earth.
  - **Mars Sample Return** · The FY2026 spending bill, passed January 2026, does not fund NASA’s program. Press, search summaries only.
  - **China’s Tianwen-3** · Launch in 2028, samples back in 2031, in flight hardware development since March 2026. Press, search summaries only.
  - Checked 2026-12-01: NASA showed a “Perseverance Sample Retrieval Architecture” to MEPAG on November 9, 2026. A strategy team starts in January 2027 and reports in winter 2027 to 2028. No return date ([EarthSky, November 17, 2026](https://earthsky.org/space/mars-sample-return-nasa-perseverance-rover-psra/), read by the agent, press).
  - Matters: a direct test of how common life is. Holos treats life as solved, common where conditions allow. A second origin on Mars would back that, and its absence would not overturn it.
  - Used: not yet.
- **[Seavey et al., March 2026](https://arxiv.org/abs/2603.11017)** · Preprint.
  - Oxygen can build up without life in Mars-like atmospheres.
  - Used: v1 clue odds.
- **[Kopparapu et al. 2021](https://arxiv.org/abs/2102.05027)** · Published.
  - Nitrogen dioxide as an industrial sign, with its natural sources and detection limits.
  - Used: v1 “Instruments shift the odds”.

- **How long a reading takes, checked 2026-10-13.** For [calcs/observing.py](calcs/observing.py). Agent, from papers and tables, with quotes. I read the report, not the papers.
  - **[Stark et al. 2014](https://arxiv.org/abs/1409.5128)** · Published. Exposure time is signal to noise squared, times the planet’s light plus twice the background, over the planet’s light squared. The planet and the star’s leaked light fall with distance squared. Zodiacal dust does not.
  - **[Alei et al. 2025](https://arxiv.org/abs/2512.05279)** · Accepted, AJ, no volume found 2026-11-07. Revised January 2026. An Earth twin of a Sun twin at 10 pc is first seen at signal to noise 7 in 3.2 hours, with a 7.87 m mirror and 3 zodis of dust.
  - **[Stark et al. 2024](https://arxiv.org/abs/2405.19418)** · Published. A water search takes 22 days on average for a 6 m telescope’s first 18 candidates, and 3.5 days at 9 m. Bandpass 20%, raw contrast 1e-10, inner working angle about 3.5 wavelengths over the mirror.
  - **[Stark et al. 2019](https://arxiv.org/abs/1904.11988)** · Published. Two years of telescope time for the survey, and no target over two months.
  - **[Stark et al. 2025](https://arxiv.org/abs/2502.18556)** · Report of the yield working group. Oxygen on one poor target, HIP 32439 at 18 pc, would take about 200 days.
  - **[Latouf et al. 2023](https://arxiv.org/abs/2311.16015) and [2024](https://arxiv.org/abs/2411.15089)** · Published. Oxygen needs signal to noise 8, ozone’s green band 14 to 19. Methane at Earth’s level is not detectable at any signal to noise up to 20.
  - **[Mamajek and Stapelfeldt 2024](https://arxiv.org/abs/2402.12414)** · NASA’s target list: 164 stars from 1.33 to 23.3 pc. Alpha Centauri A and B are both on it, tier B. A’s Earth twin sits 926 thousandths of an arcsecond out, with B 5.3 arcseconds away.
  - **[Sirbu et al. 2023](https://ntrs.nasa.gov/citations/20230013128)** · Conference paper. Alpha Centauri is the top target for direct imaging if the companion’s leaked light can be suppressed.
  - **[NASA’s page on the telescope](https://science.nasa.gov/astrophysics/programs/habitable-worlds-observatory/)** · April 2026. It aims to image 25 potentially habitable worlds. No mirror size, contrast or wavelength range is fixed yet.
  - Matters: readings take hours to weeks, which is seconds of play. And a world close to its star in our sky can’t be read at all, which hides most of a K star’s warm zone at 30 ly.
  - Not found: any published time for carbon dioxide or methane on an Earth twin, or any time for Alpha Centauri A.
  - This project’s own: how the noise splits between starlight and dust at the calibration point, and using the water figure as if it were for an Earth twin at 10 pc.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), and the second mock.

- **What the 15 m Mirror reads, settled 2026-10-23.** For [calcs/observing.py](calcs/observing.py), from sources already logged above. No new paper.
  - From [Stark et al. 2014](https://arxiv.org/abs/1409.5128)’s equation 7: the planet’s and the leaked starlight’s photons both grow with the mirror’s area. The dust’s photons from the planet’s patch of sky do not, since that patch shrinks as the area grows. So the planet’s and the starlight’s share of the time falls as the width squared, and the dust’s as its fourth power.
  - The dark patch runs from 3.5 wavelengths over the width to 64, as LUVOIR-A was drawn with 128-across deformable mirrors, settled for [calcs/signs.py](calcs/signs.py) 2026-10-16.
  - Check against [Stark et al. 2024](https://arxiv.org/abs/2405.19418): a water search falls from 22 days at 6 m to 3.5 at 9 m. This gives 8 days for an Earth twin at 9 m. It errs on the slow side, and the 9 m’s first targets are also nearer.
  - Matters: Proxima b sits 37 thousandths of an arcsecond from its star. The 15 m Mirror reaches in to 29 in ozone’s band and 37 in oxygen’s, so it reads both in hours. Water’s band reaches only 45, so no mirror the game builds reads Proxima b’s water.
  - This project’s own: the scaling, and the order. Once done, it reads Proxima b first, then each felt world where it can read a gas the Infrared Telescope can’t, nearest first.
  - Used: [game/lib/sim/knowledge.ts](game/lib/sim/knowledge.ts), and the lead pages on Scan.

- **How common warm rocky worlds are, checked 2026-10-13.** For the natural worlds in [calcs/seed.py](calcs/seed.py). I read the two abstracts and the text of Stark et al. 2019 myself.
  - **[Stark et al. 2019](https://arxiv.org/abs/1904.11988)** · Published. NASA’s planning value: 0.24 (+0.46, −0.16) worlds a star, 0.6 to 1.4 Earths wide, between 0.95 and 1.67 AU for a Sun twin, scaled by the square root of the star’s brightness. It comes from the SAG13 average of Kepler’s counts.
    - The same value is used at every kind of star, red dwarfs included.
    - Small worlds are commoner and so are long periods: per step of ln R and ln P the count goes as 0.38 × R^−0.19 × P^0.26.
    - A world narrower than 0.8 / √a Earths is left out, as too small to hold air. Orbits are circular.
  - **[Bryson et al. 2021](https://arxiv.org/abs/2010.14812)** · Published. Kepler’s own count for Sun-like stars, 4800 to 6300 K: 0.37 (+0.48, −0.21) to 0.60 (+0.90, −0.36) worlds a star, 0.5 to 1.5 Earths wide, in the conservative warm zone. The two ends are two ways to fill in what Kepler missed.
    - With 95% confidence, about 4 such worlds orbit G and K dwarfs within 10 pc, and the nearest is about 6 pc away.
  - **[Dressing and Charbonneau 2015](https://arxiv.org/abs/1501.01623)** · Published. Red dwarfs: 0.16 (+0.17, −0.07) worlds of 1 to 1.5 Earths and 0.12 (+0.10, −0.05) of 1.5 to 2 Earths in each conservative warm zone.
  - Matters: every figure allows a warm rocky world at between one star in ten and most stars. The seed takes NASA’s 0.24, the lowest central value, so its sweep matches what the real telescope is sized for.
  - Check against Bryson: the seed’s games hold about 8 natural worlds at G and K hosts within 10 pc, and the nearest sits about 3.6 pc away. I read Bryson’s 4 and 6 pc as cautious bounds, not central values. That reading is mine.
  - This project’s own: at most one warm world a star, none beside a neighbor’s world, and a first pass of up to a day a star.
  - **[Bergsten et al. 2023](https://arxiv.org/abs/2310.11613)** · Published, AJ 166, 234. Abstract read 2026-10-14.
    - Red dwarfs, worlds of 0.5 to 1.5 Earths: 8.58% (−8.22, +17.94) in the conservative warm zone, 14.22% (−12.71, +24.96) in the optimistic one.
    - “The current Kepler sample does not offer evidence to support an increase” from Sun-like stars to red dwarfs. Gaia’s updated star sizes left no reliable Earth-sized candidate in the conservative zone.
    - Matters: it supports one rate at every kind of star, as settled. Its central value is a third of the seed’s 0.24, though its error bars reach 26%. Flagged, not changed: the rate is a settled decision.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), [The seed, drawn](HOLOS_GAME_CONCEPT.md#the-seed-drawn), and the second mock.

- **Signs of minds, checked 2026-10-13.** For [calcs/signs.py](calcs/signs.py): what Earth can read of a living neighbor from afar, and with what. I read each abstract myself, and Table 2 and the scaling passages in the text of Sheikh et al.
  - **[Sheikh et al. 2025, Earth detecting Earth](https://arxiv.org/abs/2502.02614)** · Published, AJ 169, 118. How far today’s Earth instruments would detect today’s Earth, sign by sign.
    - Aimed planetary radar 12,000 ly. Deep Space Network 65 ly. Phone networks, 4 GW at peak, 4.0 ly with the SKA and MeerKAT together. A Voyager-like transmitter 0.97 ly.
    - Nitrogen dioxide 5.7 ly: 300 hours on a mirror like the Habitable Worlds Observatory’s, cloud-free, scaled from Kopparapu et al. 2021. That is for Earth’s 1980 peak of 113 parts per billion, two to three times today’s. The paper takes each sign at its strongest.
    - City lights 0.036 ly: 300 hours on a 6 m mirror. Heat islands 0.0005 ly. Satellites in transit 0.00002 ly.
    - Already logged under [Hearing technology by radio](#hearing-technology-by-radio) for its headline. The distances are new here.
  - **[Kopparapu et al. 2021](https://arxiv.org/abs/2102.05027)** · Published, ApJ. Earth’s level of nitrogen dioxide, on an Earth twin of a Sun twin at 10 pc, shows at signal to noise 5 in about 400 hours on a 15 m mirror, in light of 0.2 to 0.7 microns, cloud-free.
    - Clouds and aerosols cut that, and can mimic the feature. It has living sources as well as industrial ones.
    - Levels were three times higher in Earth’s past. Cooler stars destroy less of it, so the same output shows more.
    - In the infrared, at red dwarfs, it takes several hundred hours.
  - **[Beatty 2022, city lights](https://arxiv.org/abs/2105.09990)** · Published, MNRAS. An Earth twin’s city lights are not detectable by the 15 m or 4 m designs. Proxima b’s would show at twelve times Earth’s in 300 hours. At near Sun-like stars a tenth of the surface must be city.
  - **[Haqq-Misra, Kopparapu and Profitiliotis 2025](https://arxiv.org/abs/2511.20329)** · Published, ApJL 995, L22. Ten modelled futures for Earth, as stand-ins for other worlds.
    - The Habitable Worlds Observatory could show raised carbon dioxide with nitrogen dioxide in up to eight of the ten.
    - A mid-infrared interferometer could show carbon dioxide with two CFCs in four of them, and with a further gas in one.
    - Two futures show nothing except to a solar-lens mission. A flyby or a probe is the most conclusive way.
  - **[Schwieterman et al. 2024](https://arxiv.org/abs/2405.11149)** · Published, ApJ 969, 20. Logged above for how long these gases last. Its detection times are for 1 to 100 parts per million, far above Earth’s level, as a world being warmed on purpose would hold.
  - **[Dressing et al. 2026, the telescope’s discovery space](https://arxiv.org/abs/2608.11294)** · Preprint, to be submitted. I read the abstract: 70 science cases. From a search summary, not read: one case is a search for signs of technology, credited to Kopparapu et al. 2026.
  - Not found: any published time for industrial gases at Earth’s level, or for nitrogen dioxide on a 6 m mirror beyond Sheikh’s one point.
  - Matters: by radio, Earth’s ground arrays hear a quiet neighbor almost never. A far-side array hears nearly all. By light, the first telescope reads smog only next door, and smog is not proof.
  - Check: the two smog points do not quite agree. Scaled by the fourth power of mirror width, Kopparapu’s point gives a 6 m mirror about 310 hours at 5.7 ly for today’s level. Sheikh’s 300 hours is for the peak, so it is the more cautious by a few times. Each mirror uses its own published point.
  - This project’s own: a neighbor’s smog taken to be like Earth’s from its first radio on, at the peak for the first telescope and at today’s level for the 15 m mirror. Times at other worlds and distances scaled from those two points. A Year’s cap on one listening campaign. The two-month cap on one target is Stark et al. 2019’s.
  - Added the same day, from the text of Haqq-Misra et al.: whether a 6 m mirror can read today’s level of nitrogen dioxide “remains to be calculated”. So Sheikh’s one point is all the first telescope’s smog times rest on.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), calcs/signs.py and the second mock.

- **Telescope seasons, checked 2026-10-13.** For the question of whether seasons set when an observation can start. Settled the same day: left out on purpose.
  - **[Spohn, Stark and Savransky 2026](https://arxiv.org/abs/2604.22023)** · Accepted, JATIS. Published since, by arXiv’s record checked 2026-12-01: JATIS 12(4), 041010, [doi 10.1117/1.JATIS.12.4.041010](https://doi.org/10.1117/1.JATIS.12.4.041010). I read the abstract and Table 1 in the text. How far from the Sun each space telescope may point:
    - JWST 85° to 135°, 40% of the sky at once. Roman 54° to 126°, 59%. HabEx 45° to 135°, 71%. LUVOIR 45° to 180°, 85%.
    - The Habitable Worlds Observatory, nominal: 45° to 135°, 71% of the sky at once.
    - Its yield of worlds drops sharply when the allowed band is narrower than 90°. Each extra reading required of a world costs about 22% of the yield.
  - **[JWST field of regard, STScI](https://jwst-docs.stsci.edu/jwst-observatory-characteristics/jwst-target-viewing-constraints/jwst-field-of-regard-for)** · Read on the page. 85° to 135° from the Sun, about 39% of the sky on any day, and all of it within 6 months.
  - This project’s arithmetic from the nominal limits: a star on the Sun’s path is out of reach twice a year, 90 days each time, near the Sun and opposite it. A star more than 45° off that path is always in reach: 29% of the sky.
  - In play, at 5 minutes a Year: at most 75 seconds out of reach, twice a Year.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), as a real limit the game skips.

- **What a dead world leaves, checked 2026-10-13.** For the question of telling a dead civilization from a volcano. I read each abstract myself, and the text of Haqq-Misra et al. and of Kopparapu et al.
  - **[Archer et al. 2009](https://doi.org/10.1146/annurev.earth.031208.100206)** · Published, Annual Review of Earth and Planetary Sciences. Burned carbon settles between air, sea and land within a few centuries. Models agree that 20 to 35% stays in the air after that, 2 to 20 centuries on. Dissolving seabed chalk draws it down further over 3,000 to 7,000 years.
  - **[Haqq-Misra, Kopparapu and Profitiliotis 2025](https://arxiv.org/abs/2511.20329)** · Published, ApJL. Read in the text.
    - The Habitable Worlds Observatory: a mirror of about 6 to 8 m, reading from about 0.2 to 1.8 microns.
    - Carbon dioxide “itself would not be a technosignature”. With nitrogen dioxide rising beside it, it is a tentative one, and natural causes must be ruled out first. Two of the ten futures show only that pair, modestly raised, and “may be unconvincing”.
    - A mid-infrared interferometer reads from about 4 to 18.5 microns. Two CFCs stand out in five futures. The weakest of those holds about three times today’s level: today is 0.23 and 0.52 parts per billion.
    - The most conclusive way is a flyby that takes sharp images of the surface. No single mission is likely to settle it.
  - **[Kopparapu et al. 2021](https://arxiv.org/abs/2102.05027)** · Read in the text: the main loss of nitrogen dioxide is sunlight breaking it apart. Lightning, wildfire and soil bacteria make it without industry.
  - **[Ostberg et al. 2023](https://arxiv.org/abs/2309.15972)** · Accepted, AJ. Great eruptions under way, modelled on four Earth-like worlds over eight years with monthly spectra from 0.2 to 2.0 microns, change the ozone, oxygen and water features and the slope of the spectrum. Ozone and slope are the clearest signs.
  - Already logged: Schwieterman et al. 2024 for how long the industrial gases last, and Lin et al. 2014 for reading them.
  - From general knowledge, not a source read: nitrogen oxides last hours to days in Earth’s lower air. The two commonest CFCs last about 50 and 100 years.
  - Matters: a dead world keeps its carbon for thousands of years and loses its smog at once. The first telescope reads the carbon and nothing that only industry makes. So it reads strange air, and not its cause.
  - Not used yet: watching a world’s ozone and color for eruptions under way.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), and the second mock’s Alpha Centauri A reading.

- **The Mind’s words on a read world, written 2026-10-22.** For readings on Scan.
  - Already logged: Seavey et al. 2026, oxygen without life in thin dry air, and Krissansen-Totton et al. on reading oxygen only in context.
  - From general knowledge, not a source read: Earth’s earliest life made no oxygen, and oxygen built up in its air only later. The line says only that early microbes made none, and gives no date.
  - The bands and their wavelengths, 0.6, 0.76 and 0.94 microns, are lib/sim/observing.ts’s. Drawing each found gas as a dark line is how a spectrum shows absorption.
  - Used: lib/game/leads.ts, airReading.

## Where neighbors can live

- **[Li et al., March 2026, 70 Ophiuchi](https://arxiv.org/abs/2603.20044)** · Preprint.
  - Planet exclusion limits and a binary solution. A rocky world in component A’s warm zone remains possible.
  - Used: v1 “Sael remains possible”.
- **[Jankowski et al., August 2026](https://arxiv.org/abs/2608.13243)** · Preprint.
  - Orbital stability around 70 Ophiuchi and 36 Ophiuchi. Stable orbits to about 2.5 AU around 70 Oph A.
  - Used: v1 homeworld constraints.
  - Published since, checked 2027-01-01: ApJ 1012, 272, November 30, 2026, [doi 10.3847/1538-4357/aeb49f](https://doi.org/10.3847/1538-4357/aeb49f). Crossref record only.
- **Habitable-zone planets near Sol** · Mixed. Proxima b, GJ 1061 d, GJ 273 b, Teegarden b, TRAPPIST-1 e, LHS 1140 b, TOI-700 d, Ross 128 b and GJ 1002 b and c, each with what is and isn’t established.
  - Used: the atlas’s player-site overlay. Sources in [data/player-sites/README.md](data/player-sites/README.md).

- **HD 10307’s distance, checked 2026-10-14** · Gaia EDR3, in the GCNS census: 68.02 ± 0.37 mas. Its neighbors’ errors are 0.02 to 0.04.
  - ORB6 lists a companion on a 19.5-year orbit, 0.61 arcseconds wide, grade 4. A pull like that spoils a parallax fit.
  - Hipparcos puts the star at 41.6 ly, as calcs/knocks.py had it. Gaia’s value puts it at 48.
  - Why it matters: the knock list called HD 10307 missing from Gaia, so it was ruled out as a host. It was there, under a Gaia number.
  - Used: calcs/hosts.py takes Hipparcos’s distance. HD 10307 joins the knocked stars that can host a neighbor. See HOLOS_GAME_CONCEPT.md, Stars Earth knocked on.
- **Common names for Gaia stars, rechecked 2026-10-14** · From HYG v4.1.
  - HYG’s old parallaxes for faint red dwarfs run 20 to 30% off Gaia’s: it puts GJ 1061 at 4.3 pc, where Gaia has 3.7. A 10% match left them unnamed.
  - Matching within a third in distance, then falling back to HD and HIP numbers, names 89 more hosts. 231 faint red dwarfs keep their Gaia numbers.
  - Why it matters: a second game led with “Gaia 1661568850770761600”, a naked-eye K dwarf that is HD 122064.
  - Used: calcs/hosts.py, name_from_hyg.
- **[Sixth Catalog of Orbits of Visual Binary Stars, ORB6](https://www.astro.gsu.edu/wds/orb6.html)** · Reference, kept by the US Naval Observatory and Georgia State University.
  - About 4,000 orbits of visual, interferometric and astrometric pairs, each graded 1, definitive, to 5, indeterminate, with 9 for wobble-only orbits.
  - Used: [calcs/binaries.py](calcs/binaries.py). Grade 5 orbits are skipped.
- **[Pourbaix et al. 2004, SB9](https://doi.org/10.1051/0004-6361:20041213)** · Published, A&A. The Ninth Catalogue of Spectroscopic Binary Orbits, [VizieR B/sb9](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=B/sb9).
  - About 4,000 spectroscopic pairs with period, eccentricity and velocity amplitudes.
  - Used: close pairs in calcs/binaries.py, and to confirm wobble-only orbits.
- **[Bond et al. 2015, the Procyon system](https://arxiv.org/abs/1510.00485)** · Published, ApJ.
  - Masses 1.478 and 0.592 Suns. Procyon A is about 2.7 billion years old. B became a white dwarf 1.37 billion years ago, from a star of about 2 Suns.
  - Matters: B’s giant phase put about 55 times Earth’s sunlight on A’s warm zone, and the pair was then too close for a stable orbit there.
  - Used: Procyon dropped as a host, in calcs/scorch.py.
- **White dwarf companions within 50 ly** · Catalogs, gathered 2026-10-11 ([Toonen et al. 2017](https://arxiv.org/abs/1703.06893), [Holberg et al. 2013](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/435/2077), [O’Brien et al. 2024](https://arxiv.org/abs/2312.02735), [Giammichele et al. 2012](https://arxiv.org/abs/1202.5581), [Kirkpatrick et al. 2024](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/271/55)).
  - Fifteen possible hosts have a white dwarf companion, from 0.11 AU to 13,400 AU away. Separations, white dwarf masses, cooling ages and progenitor masses are in [calcs/scorch.py](calcs/scorch.py).
  - Gaia’s own white dwarf flag misses two: 40 Eridani B and WD 1917-077 score under one half.
  - Three more are only suspected, from barium or an unseen mass: Xi Ursae Majoris, Alpha Fornacis and Iota Ursae Majoris ([Fuhrmann et al. 2016](https://academic.oup.com/mnras/article/459/2/1682/2595128)). None is a host.
  - No paper found works out the light a giant companion throws on the other star’s warm zone, or a separation below which that zone is sterilized.
  - Matters: which hosts had their warm zone scorched, and how long ago.
  - Used: calcs/scorch.py and the host list. Settled 2026-10-11: a scorched zone restarts the billion-year clock. 40 Eridani C and GJ 3991 left the list. Table values were read by a research agent from VizieR and ar5iv extracts. The Gliese 86 and 40 Eridani values below were reread from the abstracts.
- **Gliese 86** · Published ([Farihi et al. 2013](https://arxiv.org/abs/1212.5601), [Brandt et al. 2019](https://arxiv.org/abs/1811.07285), [Zeng et al. 2022](https://arxiv.org/abs/2112.06394), [Fuhrmann et al. 2014](https://www.osti.gov/biblio/22357151)).
  - The white dwarf is 8,180 K and 0.54 to 0.59 Suns, 1.25 billion years cooled. Its orbit is 22 to 24 AU across with eccentricity 0.43 to 0.53.
  - It came from a star of 1.4 to 1.9 Suns. The pair then sat about 14 AU apart, with a closest approach near 9 AU. The host’s disk was cut at about 2 AU.
  - The system’s age is disputed: 2.65 billion years (Farihi) or about 10 (Fuhrmann, Zeng).
  - Matters: the hardest-hit K host. Its warm zone took about 17 times Earth’s sunlight at the giant’s tip, 1.25 billion years ago, and kept stable orbits throughout.
  - Used: calcs/scorch.py.
- **[Bond et al. 2017, 40 Eridani B](https://arxiv.org/abs/1709.00478)** · Published, ApJ. With [Mason et al. 2017](https://arxiv.org/abs/1707.03635) for the orbit.
  - The white dwarf is 0.573 Suns and cooled about 122 million years ago. The system is about 1.8 billion years old.
  - 40 Eridani C orbits the white dwarf at about 34.5 AU. 40 Eridani A sits about 417 AU off.
  - Matters: C’s zone took about 18 times Earth’s sunlight, very recently. A’s took about 6% more than its own star gives.
  - Used: calcs/scorch.py.
- **Other close white dwarf pairs** · Published ([Sahu et al. 2017](https://arxiv.org/abs/1706.02037), [O’Brien et al. 2026](https://arxiv.org/abs/2607.11320)).
  - Stein 2051 B is 0.675 Suns by light deflection, about 1.9 billion years cooled, about 57 AU from its red dwarf on the sky.
  - GJ 3991’s white dwarf was first seen directly in 2026. It orbits the red dwarf every 15 days at 0.11 AU, about 4 billion years cooled. The red dwarf was inside the giant.
  - Matters: Stein 2051 A’s zone took about 28 times Earth’s sunlight. GJ 3991 has no stable warm zone at all.
  - Used: calcs/scorch.py. GJ 3991 leaves the host list on the stability rule.
- **How bright a giant gets, and how its orbit widens** · Reviews ([Karakas and Lattanzio 2014](https://arxiv.org/abs/1405.0062), [Kratter and Perets 2012](https://arxiv.org/abs/1204.2014), [Veras 2016](https://arxiv.org/abs/1601.05419)).
  - At the tip of its giant life a star’s light follows the mass of its core: L = 59,250 × (M − 0.522) Suns, after Paczyński 1970. A 0.6 Sun core gives about 4,600 Suns.
  - Slow mass loss widens the orbit by the ratio of total mass before to after, and leaves its shape alone.
  - In test runs a dying star’s own planets were captured by the companion about one time in ten.
  - Matters: the two rules calcs/scorch.py uses.
  - Checked 2026-10-13, agent, from the papers’ text and tables. The relation is Karakas and Lattanzio’s equation 2, for the core’s mass and the peak light between pulses.
  - The first giant branch tops out near 2,500 Suns for a star like the Sun ([Kalirai et al. 2014](https://arxiv.org/abs/1312.4544), [Schröder and Smith 2008](https://arxiv.org/abs/0801.4031): 2,730). It is lower for heavier stars: about 1,600 at 2 Suns, and only 140 at 3, which light helium without a flash.
  - So the 2,500 floor fits only stars that began under about 1.5 Suns. In scorch.py it applies to three white dwarfs, all of that kind. No outcome changes.
  - How long: a dying star of 1.5 to 2.6 Suns shines above 2,500 Suns for 1 to 2 million years (Kalirai et al. 2014, table 3).
  - Used: calcs/scorch.py.
- **Gliese 283 A’s mass, checked 2026-10-13** · Published. Agent, from tables. [Subasavage et al. 2017](https://arxiv.org/abs/1706.00709), [Giammichele et al. 2012](https://arxiv.org/abs/1202.5581), [O’Brien et al. 2024](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/527/8687), [Kirkpatrick et al. 2024](https://arxiv.org/abs/2312.03639).
  - Six values from its light run 0.60 to 0.66 Suns, with a cooling age of 1.3 to 1.6 billion years. The 1.11 in Kirkpatrick’s table traces to one 2001 gravitational redshift.
  - Used: scorch.py keeps 0.64 Suns and 1.5 billion years. Even at 1.11, Gliese 283 B would stay: scorched harder, but still over a billion years ago.
- **Wide white dwarf pairs seen only on the sky, reasoned 2026-10-13.** A pair’s true size is at least what the sky shows, so the true light is at most what scorch.py computes.
  - The pairs it marks scorched this way, Stein 2051 A and Gliese 283 B, are kept anyway: over a billion years have passed.
  - The pairs it marks unscorched can only have had less light. So no outcome can flip, and this is off the To check list.
- **[Soubiran et al. 2018, radial velocity standard stars](https://doi.org/10.1051/0004-6361/201832795)** · Published, A&A.
  - 107 Piscium’s velocity is steady to about a meter per second. Later work finds it single (Halbwachs et al. 2018).
  - Matters: Hipparcos’s 1997 wobble orbit for it, which implies a brown dwarf tugging at about 2 km/s, can’t be real.
  - Used: the rule that wobble-only orbits need backing. 107 Piscium kept as a host.
- **[Bell, Mamajek and Naylor 2015, ages of young moving groups](https://arxiv.org/abs/1508.05955)** · Published, MNRAS.
  - The AB Doradus moving group is about 150 million years old.
  - Used: AB Doradus and its companions dropped as hosts, too young.
- **Ages of nearby stars, checked 2026-10-10.** Every F, G and K host was matched against published ages, and M hosts against young-group lists. Tables were read on VizieR that day, and two were read a second time as a check. 25 hosts left the list.
- **[Mamajek and Hillenbrand 2008](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/687/1264)** · Published, ApJ 687, 1264.
  - Ages from calcium emission and spin for 103 Sun-like dwarfs within 16 pc. HD 166 is 0.2 billion years old, HD 17925 0.1 to 0.2, Xi Boötis A 0.2, HD 37394 0.4 to 0.8.
  - Matters: Gaia’s FLAME ages miss young cool stars. FLAME gives HD 166 9.6 billion years and Xi Boötis A 4.75.
  - Used: the YOUNG list in [calcs/hosts.py](calcs/hosts.py).
- **[Gagné et al. 2018, BANYAN Σ](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/856/23)** · Published, ApJ 856, 23, with group ages from [Gagné and Faherty 2018](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/862/138).
  - Confirmed members of nearby young groups. Beta Pictoris is 24 million years old, AB Doradus about 150 million.
  - Used: AT Microscopii A and B, GJ 2036 A and B, Wolf 1225 A and B and GJ 2060 C dropped as hosts.
- **[Eisenbeiss et al. 2013, the Hercules-Lyra association](https://arxiv.org/abs/1312.4045)** · Published, A&A 556, A53.
  - Members by lithium, spin and activity. The group is 257 ± 46 million years old. HD 166 and HD 17925 belong. HD 37394 is too old for it, near 0.5 billion.
  - Used: the YOUNG list.
- **Age compilations** · Published. [Vican 2012](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/143/135), [Stanford-Moore et al. 2020, BAFFLES](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/898/27), [Sierchio et al. 2014](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/785/33), [Gáspár, Rieke and Balog 2013](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/768/25), [Montesinos et al. 2016](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/593/A51), [Wright et al. 2011](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/743/48), [López-Santiago et al. 2010](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/514/A97), [Torres et al. 2006](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/460/695), [Riedel et al. 2017](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/153/95), [Casagrande et al. 2011](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/530/A138).
  - Ages from activity, X-rays, spin, lithium and position on the main sequence. Together they put 111 Tauri near 0.3 billion years, Zeta Doradus 0.5, HD 29697 0.25, HD 74576 0.5, HD 98712 A 0.3 and HD 61606 A 0.45.
  - Matters: no one method is safe alone. Activity ages fail for metal-poor stars such as Gamma Pavonis, and main-sequence position barely dates a K dwarf.
  - Used: the YOUNG list. A star is dropped only when its estimates agree it is under a billion years. HD 61606 A rests on activity alone and is the weakest.
- **[Mamajek et al. 2013, Fomalhaut C](https://arxiv.org/abs/1310.0764)** · Published, AJ 146, 154.
  - The red dwarf LP 876-10 shares Fomalhaut’s motion from 0.77 pc away. The system is 440 ± 40 million years old.
  - Used: dropped as a host.
- **[Riedel et al. 2011, AP Columbae](https://arxiv.org/abs/1108.5318)** · Published, AJ 142, 104.
  - A red dwarf 28 ly away with lithium, 12 to 50 million years old.
  - Used: dropped as a host.
- **[King et al. 2003, the Ursa Major group](https://iopscience.iop.org/article/10.1086/368241)** · Published, AJ 125, 1980.
  - Members by motion, brightness and activity. The group is about 0.4 to 0.5 billion years old.
  - Used: not for drops. It lists Zeta Trianguli Australis and Gamma Leporis as likely members, but their own ages read older. See To check.
- **Borderline ages, settled 2026-10-12.** A star leaves the host list only when every published age is under a billion years, error bars included. A straddling age stays: improbable, not contradicted. 29 stars left on 2026-10-12. Sixteen came back the next day: see the correction below.
  - Ages counted: spin, activity, X-rays, lithium, surface gravity, and the age of a star it is bound to. At least one must come from a method built for that kind of star.
  - Not counted: main-sequence position for K and M stars, survey pipeline fits, assumed defaults, and the spin or activity of a star whose close companion’s tides set it.
  - An activity relation fit to Sun-like stars and pushed onto a redder one can keep a star, but can’t drop one alone. That is a judgment call, made to keep the bar for dropping high.
  - Set aside: drop when the middle estimate is under a billion, which would also drop 58 Eridani. And leaving the list as it was.
  - How it was checked: the tables saved on 2026-10-10 were reread for every host. A search agent then ran VizieR’s age search at each candidate’s position. I reread the rows that decide an outcome. Rows marked agent were not reread by me.
- **[Shkolnik, Liu and Reid 2009](https://arxiv.org/abs/0904.3323)** · Published, ApJ 699, 649. Ages read from the copies in [Shkolnik et al. 2012](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/758/56) and Riedel et al. 2017.
  - Spectra of 185 nearby red dwarfs as bright in X-rays as the Pleiades. Gravity, lithium and hydrogen emission set an upper age for each. 144 are under 300 million years.
  - Close pairs shine in X-rays from tides, not youth, so the paper leaves them out. Eleven with no hydrogen emission are likely over 400 million years.
  - Matters: these are upper limits from methods built for red dwarfs. For several stars it is the only age.
  - Used: AD Leonis, EV Lacertae, G 227-22, OT Serpentis, GJ 1167 A, GJ 3304 A and B, Gl 82, CW Ursae Majoris, GJ 3372 B, 1RXS J193528.9+374605, G 36-26, GJ 4337 A, GJ 4338 B, GT Pegasi and NLTT 26114 dropped as hosts.
  - Weakest: GJ 3304, 1RXS J193528.9+374605 and G 36-26 rest on this paper alone. The second is a possible close pair.
- **[Engle 2024, Living with a Red Dwarf](https://arxiv.org/abs/2310.04302)** · Published, ApJ 960, 62. Tables read on [VizieR](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/960/62), 2026-10-12.
  - Ages for red dwarfs from how fast they spin. Gliese 208 turns in 12.29 days: 0.47 billion years, 0.52 from its X-rays. AD Leonis 0.17, OT Serpentis 0.15, CW Ursae Majoris 0.35, EV Lacertae 0.89.
  - It also reads old where others read young: GJ 3417 A turns in 54.5 days, 3.9 billion years. GJ 358 2.96, GJ 669 A 1.9, GJ 382 1.9. Gliese 338 A and B read 0.93 and 0.97, with an X-ray age of 1.01.
  - Matters: Gliese 208 had no age on 2026-10-10. It has three, all under a billion. Earth knocked on it in 2003.
  - Used: Gliese 208 and its bound red dwarf dropped as hosts. Six knocked stars can host a neighbor, not seven. GJ 3417 A, GJ 358, GJ 669 A and B, GJ 382 and Gliese 338 stay.
  - Eight more red dwarfs read under a billion with error bars, and nothing counted reads over: DT Virginis 0.14, Ross 154 0.19, GJ 569 A 0.64, DS Leonis 0.72, LP 735-29 0.78, YZ Canis Minoris 0.81, GJ 4274 0.89, GJ 3142 0.91. All dropped. GJ 3142 rests on this table alone, 0.84 to 0.97: the weakest entry.
  - Gl 79 reads 0.86 here, but 1.08 from activity and 2.0 from X-rays in older tables. It stays.
  - Not counted: CC Eridani and FK Aquarii spin with their close companions, every 1.56 and 4.08 days ([SB9](https://sb9.astro.ulb.ac.be/)). Tides set that spin, not age.
  - BL Lyncis: the journal table gives 7.85 days and 0.35 billion years. The preprint table gives 16.4 days and 1.07, and [Shan et al. 2024](https://arxiv.org/abs/2401.09550) adopt 16.4. It stays, with VV Lyncis. Agent.
- **[Grandjean et al. 2021](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/650/A39)** · Published, A&A 650, A39. Rows read on VizieR, 2026-10-12.
  - Gliese 208 is 400 million years old, between 150 and 800. HD 82106 is 500 ± 100.
  - Used: both dropped. HD 82106’s other ages from spin, activity and X-rays run 0.2 to 0.9 billion years, in ten tables. Agent for eight of them.
- **[Isaacson et al. 2024](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/274/35)** · Published, ApJS 274, 35. Rows read on VizieR, 2026-10-12.
  - Activity ages: HD 111631 1.88 billion years, Gliese 208 0.03.
  - Matters: both stars are redder than the relation was built for. Mamajek and Hillenbrand 2008 fit it to F7 through K2 stars only.
  - Used: HD 111631 stays. So do BD+30 2512 and HD 75632 A, whose only ages push that relation onto late K stars. HD 223778’s activity comes from a companion on a 7.75 day orbit, so it stays too.
- **[Torres and Ribas 2002](https://arxiv.org/abs/astro-ph/0111167)** and **[Torres et al. 2022](https://arxiv.org/abs/2210.16322)** · Published, both in ApJ. Abstracts read 2026-10-12.
  - YY Geminorum is Castor C, bound to Castor A and B. Fits to A and B give about 370 million years, then 290 with measured sizes.
  - Used: YY Geminorum dropped as a host.
- **Other ages for the dropped red dwarfs** · Published. Agent, read on VizieR, not reread by me. [Brandt et al. 2014](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/794/159), [Meshkat et al. 2017](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/154/245) after Bowler et al. 2015, [Lafrenière et al. 2007](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/670/1367), [Galicher et al. 2016](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/594/A63).
  - AD Leonis 0.18 and 0.19 billion years. Gl 82 0.03 to 0.1. GT Pegasi 0.1 to 0.3. G 227-22 0.53. GJ 3372 B 0.4. GJ 1167 A 0.045. GJ 4337 A 0.08. NLTT 26114 0.09.
  - Used: none reads a billion or more, so the drops stand.
- **Ages that back the eight** · Published. Abstract read by me for Burgasser. The rest agent, from paper text and VizieR.
  - DT Virginis is Ross 458: 150 to 800 million years ([Burgasser et al. 2010](https://arxiv.org/abs/1009.5722)), under a billion ([Goldman et al. 2010](https://arxiv.org/abs/1002.2637)).
  - Ross 154 spins fast enough to be under a billion ([Wargelin et al. 2008](https://arxiv.org/abs/0712.2791)).
  - GJ 569’s brown dwarf pair: 300 to 800 million years ([Zapatero Osorio et al. 2004](https://arxiv.org/abs/astro-ph/0407334)), about 100 ([Simon et al. 2006](https://arxiv.org/abs/astro-ph/0603165)), 460 to 510 ([Dupuy et al. 2010](https://arxiv.org/abs/1007.4197)), 440 ([Dupuy and Liu 2017](https://arxiv.org/abs/1703.05775)).
  - DS Leonis: 0.06 to 0.7 billion years in four tables. YZ Canis Minoris: 0.02 to 0.5 in eight. GJ 4274: 0.12 and 0.22. LP 735-29: 0.01 from activity.
  - Used: the drops stand. Ross 154 is 9.7 ly away, the nearest star to leave the list.
- **[Maldonado et al. 2020](https://arxiv.org/abs/2010.14867)** · Published, A&A 644, A68. Agent.
  - Ages for red dwarfs from their place on the main sequence: AD Leonis 8.0 ± 4.1 billion years, EV Lacertae 7.7 ± 4.2, Gliese 208 9.4 ± 3.8. The paper warns the method has important limits for red dwarfs.
  - Matters: a red dwarf barely moves on the main sequence in ten billion years. These ages can’t tell young from old.
  - Used: not counted. The same holds for Mann et al. 2015, Yee et al. 2017 and Gaia’s own fits.
- **Correction, 2026-10-13: spin and activity don’t date a small red dwarf.** Found while clearing the to-check list.
  - **[Pass et al. 2024](https://arxiv.org/abs/2401.10167)** · Published. Abstract read. Fully convective red dwarfs, 0.08 to 0.35 Suns, stay fast-spinning and active for billions of years, then slow abruptly. When depends mostly on mass.
  - **[Medina et al. 2022](https://arxiv.org/abs/2205.02331)** · Published. Abstract read. 219 single stars of 0.1 to 0.3 Suns within 15 pc. They leave the most active state at 2.4 ± 0.3 billion years on average. Those turning in under 10 days average 2.0 ± 1.2 billion years by their motions: 0.6 ± 0.3 at 0.2 to 0.3 Suns, 2.3 ± 1.3 at 0.1 to 0.2.
  - Matters: Shkolnik et al. 2009 set their 300 million year limit from X-rays as bright as the Pleiades. Engle 2024 dates by spin. For a fully convective star neither can say under a billion.
  - The test for fully convective: fainter than the gap in the main sequence near absolute G 10, where red dwarfs turn fully convective, near type M3 ([Jao et al. 2018](https://arxiv.org/abs/1806.07792), abstract read).
  - Used: 15 red dwarfs dropped on 2026-10-12 are hosts again, with one bound companion. Ross 154, EV Lacertae, GJ 4274, G 227-22, GJ 1167 A, GJ 3304 A and B, Gl 82, CW Ursae Majoris, GJ 3372 B and GJ 3371 A, LP 735-29, G 36-26, NLTT 26114, GJ 3142. And 1RXS J193528.9+374605, whose one source marks it a possible close pair.
  - Still out after this step, 13 stars. Five more came back later the same day: see the next entry. YZ Canis Minoris stays out on its brightness above the main sequence ([Kerr et al. 2021](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/917/23), agent).
  - Gl 82 has four young-group candidacies that disagree on the group. Unconfirmed candidates stay, as on 2026-10-10.
- **A fast spin dates no red dwarf, 2026-10-13.** The follow-up on the three stars just above the fully convective line. Agent, from papers and tables. Counts from the tables are the agent’s.
  - **[Douglas et al. 2017](https://arxiv.org/abs/1704.04507) and [2019](https://arxiv.org/abs/1905.06736)** · Published. In Praesepe, 0.67 billion years old, stars of 0.35 to 0.5 Suns have a median spin of 12 days, but about a quarter of the single ones still turn in under 5. Half of the fast ones are in close pairs.
  - **[Núñez et al. 2022](https://arxiv.org/abs/2205.06461)** · Published. At that age fully convective dwarfs remain saturated in X-rays, most early and mid red dwarfs do not, and a few partly convective ones still are.
  - **[West et al. 2008](https://arxiv.org/abs/0712.1590)**, table 2 · Published. How long red dwarfs stay active: M0 0.8 ± 0.6 billion years, M1 0.4 ± 0.4, M2 1.2 ± 0.4, M3 2.0 ± 0.5, M4 4.5, M5 7.0. Averages over many stars, not a limit for one.
  - No cluster measures 0.4 Sun stars between 0.7 and 4 billion years. In M67, at 4, none of 142 turns in under 5 days ([Dungee et al. 2022](https://arxiv.org/abs/2211.01377)).
  - Spin ages are for settled stars: [Gaidos et al. 2023](https://arxiv.org/abs/2301.12109) leave out the fast rotators, and Engle and Guinan’s relation gives under 0.2 billion years to any star faster than 3 days.
  - Shkolnik et al. 2009 say their 150 and 300 million year limits are “statistical in nature rather than applicable to individual stars”.
  - AD Leonis: [Kossakowski et al. 2022](https://arxiv.org/abs/2209.05814) derive no age. Its 0.4 billion years is the Castor group’s, and that group “does not provide useful age constraints” ([Mamajek et al. 2013](https://arxiv.org/abs/1310.0764)). Three tools find it in no group. It is single, and turns in 2.24 days.
  - GT Pegasi turns in 1.63 days and is about 0.45 Suns. GJ 4337 A has no secure period. Neither has a confirmed group, and neither counts as low gravity by Shkolnik’s own rule.
  - Matters: for all three the supported statement is “probably under about 2 billion years”, not “under one”.
  - Used: AD Leonis, GT Pegasi, GJ 4337 A with GJ 4338 B, and OT Serpentis are hosts again. OT Serpentis was not in the agent’s brief: it is an M1.5 star at 3.4 days dated the same two ways, so I applied the same reasoning. That one is my call.
  - Still out, 8 stars. A slow, settled spin: HD 82106, Gliese 208 and its companion, DS Leonis. Corrected 2026-10-15: HD 82106 is a host again, under To check, below. A bound companion: YY Geminorum, GJ 569 A, DT Virginis. Brightness above the main sequence: YZ Canis Minoris.
- **[El-Badry, Rix and Heintz 2021](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/506/2269)** · Published, MNRAS 506, 2269. Catalog queried on VizieR, 2026-10-13.
  - 114 wide pairs touch the 50 ly census. [calcs/hosts.py](calcs/hosts.py) finds all but two, and neither of those holds a star that can host.
  - hosts.py pairs 33 more that the catalog lacks: close pairs and known triples such as 36 Ophiuchi, Gliese 2 and 4, and 55 Cancri. Each matches in distance and motion.
  - No catalog pair in the census is wider than 20,000 AU, so that limit loses nothing here.
  - Used: no change to the host list. Gliese 208’s red dwarf companion, 1,793 AU out, is not in the catalog but matches in distance and motion.

## Kinds of worlds

What a neighbor’s world can plausibly be, beyond an Earth twin. Each roster entry cites the ones it uses.

- **Earth’s own dates for animals and forests, checked 2026-10-14.** For the rung draw’s schedule.
  - **[Bobrovskiy et al. 2018, Science](https://marum.de/en/558-million-year-old-fat-reveals-earliest-known-animal.html)**, read on MARUM’s page: cholesterol in a Dickinsonia fossil from the White Sea makes it an animal, about 558 million years ago.
  - **Stein et al. 2019, Current Biology**, from news coverage ([Yale e360](https://e360.yale.edu/digest/scientists-find-the-worlds-oldest-known-forest-dating-back-386-million-years), [EarthSky](https://earthsky.org/earth/oldest-forest-new-york-fossil-trees)), not read at source: fossil roots of the oldest known forest, in Cairo, New York, about 386 million years ago.
  - Matters: Earth was about 3.98 billion years old with its first known animals, and 4.15 with forests. The rung draw’s “animals at about 4 billion years” fits both.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), the rung from a star’s age.

- **[Lobo, Shields, Palubski and Wolf 2023, terminator habitability](https://iopscience.iop.org/article/10.3847/1538-4357/aca970)** · Published, ApJ 945:161.
  - A locked dry land world can have a scorching day side, a frozen night side and a temperate twilight band. On an ocean world, heat transport erases that contrast. Wet worlds can still have more habitable area at lower light, and may dry out as water freezes on the night side.
  - Matters: locked M-dwarf neighbors should mostly be dry.
  - Used: Tavi, Ystra, Corra and Mirr, in the roster in [HOLOS_NEIGHBORS.md](HOLOS_NEIGHBORS.md#the-roster).
- **[Abe, Abe-Ouchi, Sleep and Zahnle 2011, dry planets](https://doi.org/10.1089/ast.2010.0545)** · Published, Astrobiology.
  - A land planet keeps liquid water at its poles up to 170% of Earth’s sunlight, against 135% for an ocean planet. It freezes at 77% of Earth’s light, against 90%.
  - Matters: dry worlds have a wider warm zone.
  - Used: Quessa.
- **[Pierrehumbert 2011, eyeball Earth](https://doi.org/10.1088/2041-8205/726/1/L8)** · Published, ApJL.
  - A locked, mostly frozen planet can keep one stable pool of open water under its fixed sun.
  - Caveat: written for Gliese 581g, which is no longer accepted as real ([Robertson et al. 2014](https://doi.org/10.1126/science.1253253)). The climate result stands as a general case.
  - Used: Ombe.
- **[Leconte, Wu, Menou and Murray 2015, asynchronous rotation](https://arxiv.org/abs/1502.01952)** · Published, Science.
  - Tides in a planet’s air can keep a warm world from locking. With 1 bar of air, only around stars above about 0.5 to 0.7 Suns. With 10 bars, down to about 0.3 Suns.
  - Matters: turning worlds at M dwarfs need thick air and a brighter M dwarf.
  - Used: Hesk, Wenn and Lusk, and the checker’s brightness floor, 0.03 Suns of light.
- **[Barnes 2017, tidal locking](https://arxiv.org/abs/1708.02981)** · Published, Celestial Mechanics and Dynamical Astronomy.
  - Locking is possible for most planets in the warm zones of G, K and M dwarfs, if they start spinning slowly and have no moon.
  - Matters: locked worlds are a normal case, not an oddity.
  - Used: the roster’s mix of locked and turning worlds.
- **[Luger and Barnes 2015, water loss at M dwarfs](https://arxiv.org/abs/1411.7412)** · Published, Astrobiology.
  - A young M dwarf’s long bright phase can hold its warm-zone planets in a runaway greenhouse for hundreds of millions of years. They can lose several oceans.
  - Matters: M-dwarf worlds that kept life are likely dry, and M dwarfs stay low-weight hosts.
  - Used: the dry M-dwarf worlds, and the host weights.
- **[Yang, Boué, Fabrycky and Abbot 2014, slow rotation](https://arxiv.org/abs/1404.4992)** · Published, ApJL.
  - Slow rotators build thick clouds over their noon side and stay Earth-like at nearly twice the light of fast rotators.
  - Used: Sere.
- **[Chen and Kipping 2017, forecasting masses and radii](https://arxiv.org/abs/1603.08614)** · Published, ApJ 834, 17.
  - A mass-radius relation from 316 objects. Rocky worlds give way to worlds with thick gas at 2.0 Earth masses, +0.7 or −0.6. Abstract read 2026-10-18.
  - Caveat: a 2023 study favors a sharper break than its smooth model ([arXiv 2310.16733](https://arxiv.org/pdf/2310.16733)).
  - Used: the words on a felt world’s lead page. Under 1.5 Earths, rock is likely. From 1.5 to 3, rock and gas are roughly even. Above 3, gas is likely. A tug gives only the least mass.
- **[Cowan and Abbot 2014, super-Earths need not be water worlds](https://iopscience.iop.org/article/10.1088/0004-637X/781/1/27)** · Published, ApJ.
  - A planet with plate tectonics keeps dry land if its water is under about 0.2% of its mass, at any size, since deeper seafloors push more water into the mantle.
  - Used: Varn, Sabe, Lusk and Kesh’s continents.
- **[Schulze-Makuch, Heller and Guinan 2020, superhabitable worlds](https://doi.org/10.1089/ast.2019.2161)** · Published, Astrobiology.
  - A world better for life than Earth: a K dwarf 5 to 8 billion years old, a planet up to 1.5 Earth masses, a little warmer, with shallow seas and a large moon.
  - Used: Ilm.
- **[Williams and Pollard 2002, eccentric orbits](https://doi.org/10.1017/S1473550402001064)** · Published, International Journal of Astrobiology.
  - Long-term climate depends mostly on the light averaged over a whole orbit. Their models ran an Earth twin at eccentricities up to 0.4.
  - Used: Tolle.
- **[Bolmont, Libert, Leconte and Selsis 2016, limits of the mean-flux rule](https://arxiv.org/abs/1604.06091)** · Published, A&A.
  - The averaging rule breaks down at high eccentricity: above 0.6 around a Sun-like star, a planet freezes near its far point.
  - Matters: Tolle’s 0.3 is safely inside.
  - Used: Tolle.
- **[Armstrong et al. 2014, obliquity swings](https://arxiv.org/abs/1404.3686)** · Published, Astrobiology.
  - Fast, large swings in tilt weaken ice-albedo feedback. The swings alone push the warm zone’s cold edge out by up to 20%.
  - Used: Odun.
- **[Li and Batygin 2014, a moonless Earth’s tilt](https://arxiv.org/abs/1404.7505)** · Published, ApJ.
  - Without a moon, tilt wanders fast between 0 and 45 degrees, but takes about 2 billion years to reach extremes. That is slow enough not to rule out life.
  - Related: [Laskar, Joutel and Robutel 1993](https://doi.org/10.1038/361615a0) found the Moon holds Earth’s tilt to ±1.3 degrees. [Lissauer, Barnes and Chambers 2012](https://doi.org/10.1016/j.icarus.2011.10.013) found a moonless Earth’s range typically 20 to 25 degrees over hundreds of millions of years.
  - Used: Odun.
- **[Zahnle and Catling 2017, the cosmic shoreline](https://arxiv.org/abs/1702.03386)** · Published, ApJ.
  - Bodies with and without air split along a line where sunlight scales as escape speed to the fourth power.
  - Matters: a small world keeps its air only with modest light.
  - Used: Ruun.
- **[Buchhave et al. 2012, small planets at all metallicities](https://www.nature.com/articles/nature11121)** · Published, Nature.
  - Giant planets favor metal-rich stars. Small planets form around stars with a wide range of metals.
  - Used: Ruun, at a metal-poor star.
- **[Sato, Cuntz, Guerra Olvera, Jack and Schröder 2014, F stars](https://arxiv.org/abs/1312.7431)** · Published, International Journal of Astrobiology.
  - Ultraviolet damage to DNA at Earth-like distances from F stars is 2.5 to 7.1 times the Sun’s with no air, less with air.
  - Used: Faen.
- **[Kiang et al. 2007, photosynthesis under other stars](https://doi.org/10.1089/ast.2006.0108)** · Published, Astrobiology.
  - Pigments should peak in near infrared under M dwarfs, red-orange under K stars, blue under early F.
  - Used: Tavi.
- **[Claudi et al. 2021, cyanobacteria under M-dwarf light](https://doi.org/10.3390/life11010010)** · Published, Life.
  - Cyanobacteria grew under simulated M-dwarf light about as well as under sunlight.
  - Used: the M-dwarf worlds’ life.
- **[Howard et al. 2018, a naked-eye superflare from Proxima](https://arxiv.org/abs/1804.02001)** · Published, ApJL.
  - Proxima brightened about 68 times. At least 5 such flares a year could cut an Earth-like ozone layer by 90% within 5 years.
  - Used: Vesh.
- **[Günther et al. 2020, flares in TESS’s first data](https://arxiv.org/abs/1901.00443)** · Published, AJ.
  - Flares on about 30% of mid-to-late M dwarfs, 5% of early M dwarfs, and under 1% of F, G and K stars.
  - Matters: a strike’s flash at an M dwarf would be filed as a flare.
  - Used: Tavi, Corra, Mirr.
- **[Heller and Barnes 2013, exomoon habitability](https://arxiv.org/abs/1209.5323)** · Published, Astrobiology.
  - Starlight, planet light and tidal heat set an inner “habitable edge” for moons. Moons beyond about 10 planetary radii can be habitable.
  - Not used yet: radial-velocity surveys would see most warm giants around near stars. Held for a neighbor on a moon of a known giant.
- **[Greaves et al. 2004, Tau Ceti’s debris disk](https://people.ast.cam.ac.uk/~wyatt/gwhd04.pdf)** · Published, MNRAS.
  - A disk out to about 55 AU with at least ten times the dust of the Kuiper belt, around a star older than the Sun.
  - Used: Ulan.
- **[Kershenbaum 2020, The Zoologist’s Guide to the Galaxy](https://openlibrary.org/isbn/9780241406793)** · Book, Viking.
  - Natural selection is universal, so Earth’s animals predict alien bodies, senses and societies.
  - Used: the strange neighbors, Ystra and Hesk most.
- **[Frank, Carroll-Nellenback, Alberti and Kleidon 2018, the Anthropocene generalized](https://doi.org/10.1089/ast.2017.1671)** · Published, Astrobiology.
  - Models coupling a civilization to its planet show a soft landing, a boom and die-off, or collapse.
  - Used: Anwe.
- **[Lin, Gonzalez Abad and Loeb 2014, industrial pollution](https://iopscience.iop.org/article/10.1088/2041-8205/792/1/L7)** · Published, ApJL.
  - CFCs in an Earth-like planet’s air could be detected or ruled out at about 10 times Earth’s level, in about 1.2 to 1.7 days of JWST time for a planet around a white dwarf.
  - Used: Anwe’s polluted sky, a seeded find for later telescopes.
- **[Chambers, Wetherill and Boss 1996, multi-planet stability](https://doi.org/10.1006/icar.1996.0019)** · Published, Icarus.
  - Instability time grows exponentially with spacing. Systems packed tighter than about 10 mutual Hill radii eventually go unstable.
  - Used: the checker’s spacing from known small planets.
- **[Smith and Lissauer 2009, closely spaced planets](https://ui.adsabs.harvard.edu/abs/2009Icar..201..381S/abstract)** · Published, Icarus 201, 381. Abstract read by an agent, 2026-10-13. Its fits are quoted in [Lissauer and Gavino 2021](https://arxiv.org/abs/2104.13657) and [Obertas et al. 2017](https://arxiv.org/abs/1703.08426).
  - Three Earth-mass planets last a billion years at about 8.1 mutual Hill radii, and ten billion at about 8.8. Five planets reach ten billion years near 9. Five are less stable than three at the same spacing.
  - Obertas et al. find five planets survive ten billion orbits from 8.6 to 13, with dips near 9.5, 10.6 and 11.8.
  - Matters: the checker asks for 10. That is on the safe side: it turns away a few placements that would hold, and lets through none that would not.
  - Used: the checker’s spacing rule stays at 10.
- **[Gladman 1993, two close planets](https://doi.org/10.1006/icar.1993.1169)** · Published, Icarus.
  - Two planets never meet if their orbits are more than 2√3 mutual Hill radii apart.
  - Used: the checker’s spacing from known giants.
- **[NASA Exoplanet Archive, composite planet table](https://exoplanetarchive.ipac.caltech.edu/)** · Reference.
  - Discovery method and radial-velocity amplitude for each known planet within 50 ly.
  - Matters: Barnard’s Star, Tau Ceti, Proxima and 82 Eridani already show planets at 0.2 to 0.5 m/s, so an invented world there must tug less.
  - Used: the checker’s per-star 2026 floor.
- **[Mamajek 2012, Fomalhaut’s age](https://arxiv.org/abs/1206.6353)** · Published, ApJL.
  - Fomalhaut and its companion TW Piscis Austrini are about 440 million years old.
  - Used: TW PsA is dropped as a host, too young.

- **How common life and minds are, checked 2026-10-13.** For the open question on natural warm worlds. I read each abstract myself unless a line says otherwise. Nothing here is used yet.
  - **[Kipping 2025](https://arxiv.org/abs/2504.05993)** · Published, Astrobiology, [doi 10.1089/ast.2025.0009](https://doi.org/10.1089/ast.2025.0009). Status updated 2026-11-07, its April 17, 2025 date from a search summary. Life started so early on Earth that a fast start is favored 13 to 1 over a slow one, now that the last common ancestor is dated to 4.2 billion years ago. His caution: this is for Earth-like conditions, which may themselves be rare.
  - **[Moody et al. 2024](https://doi.org/10.1038/s41559-024-02461-1)** · Published, Nature Ecology and Evolution. The last common ancestor of all life lived about 4.2 billion years ago, between 4.09 and 4.33.
  - **[Kipping 2020](https://arxiv.org/abs/2005.09008)** · Published, PNAS. Rerun Earth’s clock and life should often start again. Intelligence is another matter: rare is slightly favored, at 3 to 2.
  - **[Snyder-Beattie et al. 2021](https://doi.org/10.1089/ast.2019.2149)** · Published, Astrobiology. The hard-steps case: the big transitions each take longer, on average, than Earth lasts, so intelligent life is exceptionally rare.
  - **[Mills et al. 2025](https://doi.org/10.1126/sciadv.ads5698)** · Published, Science Advances 11, eads5698, February 2025. Confirmed 2026-10-15 from arXiv’s journal field ([2408.10293](https://arxiv.org/abs/2408.10293)). The other case: no hard steps. Each step waited for the planet to allow it, such as enough oxygen, and humans arose on time.
    - Read 2026-10-15 through a summary of the full text at Europe PMC, PMC11827626, not line by line.
    - Earth’s land life has about 1.0 to 1.9 billion years left, not Carter’s 5. So humans came at 70 to 80% of the window, not halfway.
    - Each step waited for oxygen. Animals need 0.1 to 1% of today’s oxygen. People need 53 to 59%, reached only 420 to 400 million years ago. Open fire needs 88%.
    - A step that happened once is not proof it was hard. Rivals may have died out, the first may have shut out the rest, or it may have changed the world to suit itself.
    - Planets differ: some may never gain oxygen, others faster than Earth.
    - Its test: with no hard steps, early-Earth, oxygen and modern air should all be common, and a world’s age should say which. Technosignatures should be common on old enough Earth-like worlds.
  - **[Watson 2025](https://doi.org/10.1098/rstb.2024.0105)** · Published, Philosophical Transactions B 380. I read the abstract. A hard-steps defender’s update: each step was a whole-Earth change lasting hundreds of millions of years, tied to the two great ice ages. That leaves two or three hard steps to humans. Searches may find early-Earth air, and rarely oxygen air like later Earth’s.
  - Used 2026-10-15: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), Earth’s pace is typical. Mills et al. stand behind it. Snyder-Beattie et al. and Watson are the view set aside, and stay in the Mind’s starting words.
  - **[Reinhard et al. 2017](https://arxiv.org/abs/1702.01137)** · Published, Astrobiology. Oxygen and ozone were a poor sign of Earth’s life for all but the last 500 million years. Methane was hard to see for most of the last 2.5 billion. A world can be full of life and show nothing in its air.
  - **[Schwieterman et al. 2024](https://arxiv.org/abs/2405.11149)** · Published, ApJ. Read in the paper’s text: sulfur hexafluoride lasts about 1,000 years in air, and the perfluorocarbons 2,000 to 50,000.
  - **[Stevens et al. 2016](https://arxiv.org/abs/1507.08530)** · Published. A civilization that destroys itself leaves signs. Some fade faster than its radio era lasted. Others persist far longer.
  - **[Sandberg et al. 2018](https://arxiv.org/abs/1806.02404)** · Preprint. With honest error bars on every factor, there is a substantial chance no one else is in the observable universe. So the game’s many neighbors are improbable. Nothing observed contradicts them.
  - **[Schmidt and Frank 2018](https://arxiv.org/abs/1804.03748)** · Published. An industrial age leaves a clear but thin layer in rock, much like natural climate events.
  - From a search summary, not read: Glidden et al. 2025, on TRAPPIST-1 e. Four transits neither show nor rule out air. Air like Venus’s or Mars’s is disfavored, hydrogen air is excluded, and nitrogen air is allowed.
  - **[Chopra and Lineweaver 2016, “The Case for a Gaian Bottleneck”](https://doi.org/10.1089/ast.2015.1387)** · Published, Astrobiology 16, 7. Found by search 2026-10-30, the paper behind a paywall. Life that starts on a wet rocky world rarely evolves fast enough to steady its climate, so early extinction is the usual outcome.
    - Read 2026-10-30 in full, from the authors’ PDF. No rate is given: “almost all” early life dies within about 1 to 1.5 billion years, and Earth is a rare exception. Its own caveats: Gaian regulation is contested, and early regulation more so. Its test: old warm worlds should mostly have air in chemical equilibrium.
    - Used since 2026-10-30: the high end of the range for life dying out. Step 5 of the chain in [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md#the-chain-from-stars-to-minds-in-2040).
  - **[Coy, Kite and Graham 2025, tectonic luck](https://iopscience.iop.org/article/10.3847/PSJ/adf643)** · Published, PSJ 6, 9. Read 2026-10-30 through a fetch summary of the full text. Idealized Earth-like worlds without life, kept livable only by rock weathering: about 16% stay livable for 4 billion years with no cap on soil age, 95% with one, and 32% under a brightening star with one. 10 to 97% in the Earth-like cases. Dry and inner-edge worlds are the most fragile.
    - Matters: the only measured anchor for how often a world stays livable. Not a rate for life itself, which may help or fail.
    - Used since 2026-10-30: life lasts on 1 in 3 worlds where it started, in calcs/seed.py and game/lib/sim/proxima.ts. It was 1 in 2, an assumption, and before that 4 in 5, a sample.
  - **[Boyle 2025, falsifying and Darwinizing Gaia](https://pmc.ncbi.nlm.nih.gov/articles/PMC12329434/)** · Published, Philosophical Transactions B 380. Found by search 2026-10-30, not read. Natural selection has no built-in reason to favor a livable planet.
    - Matters: why life helping its world can’t be assumed. Same theme issue as Lenton 2025, “The evolution of Gaia(s)”.
  - **[Arthur, Nicholson and Mayne 2025, Life on the Edge](https://arxiv.org/abs/2504.18431)** · Published, MNRAS. Abstract read 2026-10-30. A world staying livable is itself weak evidence of life, so the warm zone’s edges may give clearer signs than its middle.
  - **[Nicholson, Wilkinson, Williams and Lenton 2018, ExoGaia](https://arxiv.org/abs/1803.08063)** · Published, MNRAS. Abstract read 2026-10-30. Model planets seeded with life fall into five classes, including clear Gaian bottlenecks, where life either dies fast or keeps its world livable indefinitely. No survival rate.
    - Used: the range for life’s die-off.
  - **[Arthur and Nicholson 2023, a Gaian habitable zone](https://arxiv.org/abs/2301.02150)** · Published, MNRAS. Abstract read 2026-10-30. Across many worlds, life tends to keep or improve conditions for itself on average, which can widen the warm zone.
    - Used: the gentle end of the range for life’s die-off.
  - From memory, not checked: Earth’s air gained oxygen about 2.4 billion years ago, animals appear about 0.6 billion years ago, and our species is about 300,000 years old.
  - Matters: on the one world we know, life is microbes for most of its history, shows in the air for between a ninth and a half of it, and has had radio for 130 years of 4.5 billion.
  - Matters: the game’s premise puts a mind at about 1 warm world in 18. Minds can’t be commoner than life, so in this game most warm worlds that can hold life do.
  - Matters, measured 2026-10-15 on 200 games: if oxygen were a long shot, reached by 1 living world in 10 at Earth’s age, a game would hold about 3 natural worlds with animals beside 11 minds. Every mind’s world passed through animals, so the premise clashes with hard steps. Earth’s pace as typical gives about 22.
  - Used since: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), the ladder and the rung draw in calcs/seed.py.
  - Used since 2026-10-13: the Mind’s starting words. It judges from what Earth knows, so Kipping 2020 and Sandberg et al. stand behind Minds, almost no chance, and Kipping 2025 behind a higher word for Life. Price et al. 2020, logged under [Hearing technology by radio](#hearing-technology-by-radio), is the null result it starts from. The words themselves are this project’s samples.

- **Saying how likely in words, checked 2026-10-13.** For the Mind’s reports.
  - **ICD 203, the US intelligence community’s analytic standard** · Read in a [secondary copy](https://github.com/MISP/misp-taxonomies/tree/main/estimative-language), not the directive. Seven terms: almost no chance 1 to 5%, very unlikely 5 to 20%, unlikely 20 to 45%, roughly even chance 45 to 55%, likely 55 to 80%, very likely 80 to 95%, almost certain 95 to 99%.
  - **[Budescu et al. 2014](https://www.nature.com/articles/nclimate2194)** · Published, Nature Climate Change. I read the abstract. Across 24 countries and 17 languages, people read the climate panel’s likelihood words as nearer to 50% than meant. Adding number ranges fixed much of it.
  - From a search summary, not read: a Monash study found readers matched the seven terms’ ranges 32% of the time with no guide, and 66% with the ranges shown inline.
  - Matters: words alone are read loosely. The game shows words only, by choice, so it uses one fixed scale everywhere.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), and both mocks.

- **What sets a natural world’s rung, checked 2026-10-13.** For the rung draw in [calcs/seed.py](calcs/seed.py). I read each abstract myself, and the formulas in the text of Pass et al.
  - **[Pass, Charbonneau and Vanderburg 2025](https://arxiv.org/abs/2504.01182)** · Published, ApJL. The shoreline as a formula: a world keeps air when 4 log10 of its escape speed in km/s, minus log10 of its lifetime dose of far ultraviolet and X-rays in Earth units, minus 3.16, is above zero. Mars sits on the line.
    - The dose, after Zahnle and Catling: the star’s brightness to the power 0.4, over the orbit’s size squared.
    - Fully convective red dwarfs stay active longer than that assumes: 2.1 to 3.1 times the dose. Only their largest rocky planets are likely to keep air.
    - Already airless by measurement: LHS 3844 b, TRAPPIST-1 b and c, LTT 1445 A b, GJ 1132 b and others.
  - **[Ji et al. 2025](https://arxiv.org/abs/2504.19872)** · Published. No single clean line: how much water and carbon a world starts with blurs it. Heavier worlds at heavier stars keep air more easily.
  - **[Nguyen et al. 2026](https://arxiv.org/abs/2608.23912)** · Published, ApJL 1008, L4. Read 2026-10-16 in the arXiv HTML: the method, Table 2 and the caveats myself, Table 1 through a summary. JWST finds thick air on some lava worlds and bare rock on some cooler red dwarf planets. Two boundaries, not one: a hot one where molten worlds keep feeding their air, and a cooler one set by escape. Between them, an airless valley.
    - The fits are for four sample stars: a Sun-like G2, a K4, an M4 and TRAPPIST-1. Ages 0.01, 0.1, 1 and 5 billion years, none older.
    - Table 2 gives each line as log10 of lifetime XUV dose against log10 of escape speed. At 5 billion years, nominal volatiles: G (-1.626, 4.850, -1.651), K (-3.268, 7.014, -2.597), M4 (-3.666, 5.727, -2.057), TRAPPIST-1 (-3.249, 4.230, -1.306).
    - Volatiles matter most. Zahnle and Catling’s line falls between their nominal and volatile-poor Sun-like cases. My arithmetic: at Earth’s escape speed, Earth’s dose times 44 nominal, 0.67 volatile-poor, 11 for Zahnle and Catling.
    - Their doses come from their own star histories, Equation 1. Their red dwarfs use the older, lower XUV. They say Pass et al.’s 2 to 3 times more would push many planets bare.
    - TRAPPIST-1 b, c and d likely bare. e may keep thin air like Mars’s, f and g thicker. Only the largest, most temperate red dwarf planets keep air.
    - Matters: the fits can’t drop into the seed. They cover four stars, not each real one, stop at 5 billion years, and need their own star model for the dose.
    - Used 2026-10-16: the single line stays, with Pass et al.’s factor. The paper backs it as a middle case, and backs each world’s luck as its unknown volatiles.
  - **[Meni-Gallardo and Pallé 2026](https://arxiv.org/abs/2508.12865)** · Accepted, MNRAS, June 2026. I read the abstract. An empirical shoreline, anchored to Mars and four planets with tentative air. Steeper than theory, so more red dwarf planets keep air. But revised XUV histories for small red dwarfs show “severe atmospheric vulnerability”.
  - **Checked 2026-10-16, the game’s line at measured planets.** My arithmetic with calcs/seed.py’s shoreline.
    - LHS 1140 b: +0.47, the airy side. Helium was seen escaping it (Cherubim et al. 2026), but JWST saw none (Bennett et al. 2026), so its air is disputed.
    - TRAPPIST-1 e: -1.47, bare. JWST neither shows nor rules out air (Glidden et al. 2025). f: -0.99.
    - GJ 3929 b: -1.45, bare. Rocky Worlds finds it likely bare ([arXiv 2508.12516](https://arxiv.org/abs/2508.12516)).
    - Widening each world’s luck from 0.5 to 0.8 moves red dwarf bare rock from 71% to 68%. Measured on 200 games. Not worth a change.
- **Warm worlds born frozen, checked 2026-10-16.** For the warm zone’s outward drift, under To check.
  - **Gough 1981** · Published, Solar Physics 74, 21. From memory, a standard result: the Sun’s light was 1 / (1 + 0.4 (1 - t / 4.57 billion years)) of today’s. 71% at birth, 10% more in 1.1 billion years, 44% more in 3.5.
  - **[Baraffe et al. 2015 tracks](http://perso.ens-lyon.fr/isabelle.baraffe/BHAC15dir/BHAC15_tracks+structure)** · Published, A&A 577, A42. Downloaded and read 2026-10-16. A Sun-mass star goes from 0.69 Suns at 0.1 billion years to 0.98 at 4.6 and 1.40 at 8. 1.2 Suns: 1.73 at 0.1, 2.46 at 3. 0.8 Suns: 0.24 at 0.1, 0.31 at 8.
    - My check: Gough’s curve, with time counted in each star’s main-sequence life, matches these within about 10% for 0.8 to 1.2 Suns.
  - **[Tuchow and Wright 2023](https://arxiv.org/abs/2301.02961)** · Published, ApJ. I read the abstract. 29 to 74% of planets in warm zones arrived there late, as their star changed. Whether they can be habitable is unclear.
  - **[Henry, von Hippel and Childs 2026](https://arxiv.org/abs/2609.01790)** · Accepted, ApJ. Read 2026-10-16 in the arXiv HTML, the method and discussion. Ages for 146 known hosts of 4,475 to 7,200 K, with Kopparapu et al.’s warm zones. Of 143 planets now in a warm zone, 97 were always in it, 37 were born frozen and entered later, 9 were once too hot.
    - Their words: born-frozen planets “should not be assumed habitable solely on the basis of present-day HZ membership”.
  - **[Turbet et al. 2017](https://arxiv.org/abs/1703.04624)** · Published, EPSL. I read the abstract. A frozen Earth-like world at a Sun-like star may never thaw beyond about 1.27 AU, below 62% of Earth’s light. Its carbon dioxide freezes out at the poles.
  - Cited by Henry et al., not read: Yang et al. 2017, Nature Geoscience. The light that thaws a frozen world can tip it straight into a runaway greenhouse.
  - Matters, measured 2026-10-16 on 200 games: 26% of the natural worlds at Sun-like stars were born frozen, as Henry et al. find for real planets, 37 of 143.
  - Used 2026-10-16: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns) and the rung draw in calcs/seed.py. Turbet et al.’s 62% is the thaw line. On 400 games, a quarter of Sun-like worlds are born frozen and a tenth of those have thawed. Living natural worlds fall from 36 a game to 33.
- **Red dwarfs’ bright youth, checked 2026-10-16.** For the to-check on red dwarf worlds held too hot.
  - **[Luger and Barnes 2015](https://arxiv.org/abs/1411.7412)** · Published, Astrobiology. I read the abstract. Warm-zone planets of M dwarfs can lose several Earth oceans in a runaway greenhouse lasting several hundred million years. Abiotic oxygen builds at about 5 bars a million years on an Earth-mass world, where the surface can’t absorb it.
    - My arithmetic: one ocean’s oxygen makes about 240 bars on Earth. So that rate splits about an ocean every 50 million years.
  - **[Godolt et al. 2019](https://arxiv.org/abs/1903.07298)** · Published, A&A 625, A12. I read the abstract. Water stored in the mantle can rebuild the seas after the bright youth, if some was kept.
  - From a search summary, not read: Krissansen-Totton et al. 2021 say much of that oxygen may dissolve into a magma ocean.
  - **Baraffe et al. 2015 tracks**, logged under Warm worlds born frozen. My table: how long a world now in the warm zone stayed hotter than its inner edge. At 0.1 Suns, 450 million years at the inner edge and 90 at the outer. At 0.3 Suns, 120 and 24. At 0.5 Suns, 80 and 11.
  - Matters, measured 2026-10-16 on 200 games: the shoreline already strips most worlds of the smallest stars, whose youth is longest. Red dwarf worlds that kept air and life were too hot for a median of 32 million years, and 9 in 10 for under 90.
  - About 2 a game kept air and stayed too hot past 100 million years. The first pass sees none of them.
  - Used 2026-10-16: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns). Left out of the rung draw, with Godolt et al. as the reason survivors keep their seas.
  - **[Ware et al. 2026, the HAges Catalog](https://arxiv.org/abs/2605.12647)** · Accepted, ApJ, [doi 10.3847/1538-4357/ae69d7](https://doi.org/10.3847/1538-4357/ae69d7) by arXiv’s record, checked 2026-12-01. Data at [Zenodo](https://doi.org/10.5281/zenodo.19227788). Published ages from asteroseismology and spin for 127 of the 659 stars the Habitable Worlds Observatory is likeliest to observe. Past about 6 billion years, spin ages run about 47% low.
    - 161 of the 880 hosts are in it, as of 2026-10-14, and 53 have an age: 2 F, 12 G, 23 K, 16 M. Of the 110 the mirror can split, 35.
    - Alpha Centauri A has 20 ages, 4.2 to 6.7 billion years. Beta Virginis has two, 3.2 and 4.0.
    - Gaia’s own ages do not agree with it. On the 9 hosts that have both, the median gap is 4.7 billion years.
  - **[Cukanovaite et al. 2023](https://doi.org/10.1093/mnras/stad1020)** · Published, MNRAS. White dwarfs within 40 pc fit an even rate of star birth over the last 10.5 billion years.
  - **[Poulton et al. 2021](https://doi.org/10.1038/s41586-021-03393-7)** · Published, Nature. Oxygen first rose about 2.43 billion years ago, swung for 200 million years, and stayed from about 2.22.
  - Not evidence: Radica 2026, arXiv 2603.29743, is an April 1 paper. A search summary reported its claim that red dwarf planets keep air as a finding.
  - Matters: air is decided by physics, and age by data where data exists. What the seed adds are four samples: whether life started, whether it died, each world’s pace, and its luck at the shoreline.
  - This project’s own: Earth’s pace taken as typical, and the 0.5 spread at the shoreline.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), data/hosts-50ly.csv, calcs/seed.py and the second mock.

## Why the sky is quiet: computing and heat

- **[Garrett 2026, Slysh haloes](https://arxiv.org/abs/2608.31153)** · Preprint, August 2026.
  - The energy cost of computing falls with temperature, so mature minds may compute cold, far from their star, at about 5 to 28 K. Their waste heat glows grey and line-free in the far infrared and submillimetre, not the mid-infrared older searches watched. A thin-film halo of 10²⁰ W at 12 K weighs about 2×10²⁰ kg, a fraction of Ceres.
  - Herschel’s DEBRIS (446 stars within 45 pc) and DUNES (133 within 25 pc) at 100 µm, and JCMT’s SONS (100 within 50 pc) at 850 µm, can be read as limits: about 7×10¹⁹ W at 10 pc, 10⁻⁷ to 10⁻⁵ of a star’s light. ALMA and NOEMA suit compact haloes around M dwarfs.
  - Matters: v1’s cold, inward minds stay hidden at Earth’s scale, but a neighbor that grew large would show. A cold halo can pass for a debris disk until several wavelengths are compared.
  - Used: v2 [Why the sky is quiet, rechecked](HOLOS_GAME_CONCEPT.md#why-the-sky-is-quiet-rechecked), the neighbor template. Since 2026-10-28, the Cold Halo: Earth may grow a halo too, and be seen past a size.
- **[Wright et al. 2014, the Ĝ search](https://arxiv.org/abs/1408.1133)** · Published ([framework](https://arxiv.org/abs/1408.1134)).
  - Waste-heat searches, their natural contaminants, and why no one behavior can be assigned to all civilizations.
  - Used: alpha-1 theory evaluation. v1 “Why the sky is quiet”.
- **[Curtis, Wright et al. 2026, the Ĝ search, part V: when galaxies glow with industry](https://arxiv.org/abs/2608.12458)** · Preprint, August 2026, under review at ApJ. Abstract and press read through search summaries, 2026-11-07.
  - Fits 129 nearby galaxies, from quiet ones to infrared-bright starbursts and active nuclei, with and without a Dyson swarm in the stellar population model.
  - None prefers a swarm. In quiet galaxies without a bright nucleus, the median 95% limit is a swarm taking under 0.3% of starlight.
  - Across the sample, fewer than 2.6% of galaxies host swarms taking a quarter of their starlight, at 95% confidence.
  - Colours alone can’t tell waste heat from starbursts and active nuclei. Swarms colder than about 150 K lie past WISE and Spitzer. PRIMA spectra could reach them.
  - Matters: a second null at galaxy scale, now down to star-sized collectors spread through a galaxy. It fits Holos’s premise that no mind settles a whole galaxy, and says nothing about cold haloes.
  - Used: v2 “Why the sky is quiet”, as support. No number changes.
- **[Huang, Tao and Zhang 2026, WISE/CatWISE limits on waste heat in nearby galaxies](https://arxiv.org/abs/2601.07297)** · Published, AJ 171, 131 (2026). Abstract read through search summaries, 2026-11-07.
  - Galaxies from the 2MASS Redshift Survey, with CatWISE2020 and AllWISE photometry, searched for mid-infrared waste heat at 150 to 600 K.
  - Per galaxy, the median cap is about 5 to 9 × 10⁸ Suns of waste heat. At about 300 K, no more than about 0.016% of nearby galaxies host a mind reprocessing 21% or more of a Milky Way’s starlight.
  - The bound holds when the reddest galaxies are split out.
  - Matters: an independent galaxy-scale null that agrees with Griffith et al. 2015 and Curtis et al. It caps warm heat only, not cold.
  - Used: v2 “Why the sky is quiet”, as support. No number changes.
- **[Bennett on Landauer’s principle](https://arxiv.org/abs/physics/0210005)** and **[Landauer on dissipation](https://research.ibm.com/publications/dissipation-and-noise-immunity-in-computation-and-communication)** · Published.
  - Erasing information has a minimum heat cost that scales with temperature. Reversible computing has idealized limits and speed tradeoffs.
  - Used: v1 cold compute, “Compute runs on energy”.
- **[Aimet et al. 2025, Landauer’s principle in a quantum many-body system](https://arxiv.org/abs/2407.21690)** · Published, Nature Physics 21, 1326, [doi 10.1038/s41567-025-02930-9](https://doi.org/10.1038/s41567-025-02930-9). Abstract and TU Wien press read through search summaries, 2026-11-07.
  - Several thousand ultracold rubidium atoms on a chip, used as a quantum field simulator. After a sudden quench, the entropy and energy terms of Landauer’s principle match quantum field theory.
  - Matters: the heat floor on erasing information holds in many-particle quantum systems, not only single bits. It firms up the physics under cold computing.
  - Used: v1 cold compute, as support. No number changes.
- **[Vaire Computing, Ice River test chip, 2025](https://www.datacenterdynamics.com/en/news/vaire-computing-tapes-out-demo-chip-capable-of-recycling-50-of-its-energy-intensity/)** · Preliminary, company claims and press. Read through search summaries, 2026-11-07.
  - A 22 nm test chip with an energy-recovering resonator. Press reports about 50% of a circuit’s energy recycled, and about 30% less energy than a standard chip on one task. Test structures gave recovery factors of 1.77 and 1.41.
  - Not independently verified. A processor customers can use still has to be built. A 2025 talk named production silicon “later this decade”. No 2027 or 2028 date was found.
  - Matters: the first commercial step toward computing that recycles its energy, the road toward the Landauer floor that cold computing assumes.
  - Used: not yet.
- **[OGLE compact-object constraints](https://arxiv.org/abs/1901.07120)** · Published.
  - Microlensing limits on hidden compact objects depend on mass and population, so they don’t cap a number of small minds.
  - Used: alpha-1 theory evaluation.
- **[NASA small-spacecraft thermal control](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/)** · Reference.
  - Radiators and heat transport are explicit infrastructure. Shrinking the core doesn’t remove them.
  - Used: alpha-1 theory evaluation.

### Cold builds: a far-infrared telescope, a halo check, an annex, outer works

Gathered 2026-10-26 for four candidate builds. Numbers marked *ours* are this project’s arithmetic, not the source’s.

- **[NASA, September 2026, PRIMA selected](https://www.nasa.gov/news-release/nasa-selects-far-infrared-telescope-as-first-in-new-mission-class/)** · Published, September 2026.
  - On 23 September 2026 PRIMA became the first Probe Explorer and moved to Phase B. A 1.8 m mirror, a five-year mission, launch aimed at 2033, cost capped at $1.2 billion before launch.
  - That NASA dropped AXIS in March is from search summaries citing SpaceNews, not confirmed.
  - Matters: Earth’s first far-infrared telescope since Herschel flies about 7 Years before Year 0.
  - Used: the Halo Survey’s story, and why a far-infrared telescope build was set aside.
- **[PRIMA observatory page](https://prima.ipac.caltech.edu/page/observatory)** · Reference.
  - Mirror at 4.5 K, detectors at 100 mK, at L2. PRIMAger covers 25 to 261 µm, FIRESS 24 to 235 µm at R 85 and up.
  - Matters: it stops at 261 µm, so it can’t reach 850 µm, where 5 to 12 K glow is brightest.
  - Used: not yet.
- **[Ciesla et al. 2025, PRIMAger](https://arxiv.org/abs/2509.01727)** · Published, JATIS 11(3), 031625 (2025), [doi 10.1117/1.JATIS.11.3.031625](https://doi.org/10.1117/1.JATIS.11.3.031625). Status from arXiv metadata, 2026-11-07.
  - 5σ depth over 1 deg²: 1.77 mJy at 92 µm, 4.59 mJy at 235 µm. 10 to 25 times deeper than Herschel PACS for the same time.
  - Matters: a large gain for surveying many stars fast.
  - Used: the Halo Survey’s set-aside far-infrared telescope.
- **[Béthermin et al. 2024, PRIMAger confusion](https://arxiv.org/abs/2404.04320)** · Published, A&A 692, A52.
  - Background galaxies set a floor: 5σ of 4.6 mJy at 96 µm and 46 mJy at 235 µm.
  - Matters: *ours,* for one star PRIMA lowers the cold-glow limit 1 to 3 times at best, and only for 20 to 28 K haloes. Its gains are speed, wide faint glow, and spectra that show a glow is line-free.
  - Used: not yet.
- **[SPHEREx, the all-sky spectral survey](https://irsa.ipac.caltech.edu/Missions/spherex.html)** · Data, NASA, Caltech and IPAC. Read through search summaries, 2026-11-07.
  - Maps the whole sky in 102 infrared colours from 0.75 to 5 µm. The first all-sky map was done in December 2025. Three more passes follow in its two-year primary mission.
  - Images go public weekly, within about 60 days of being taken, at IRSA. A full-sky map in all 102 colours was promised after the first year. Catalogs of stars and planet hosts come about 3 years after launch, which was March 2025.
  - Released 2026-11-12: SPHEREx’s first data release, DR1, at [IRSA](https://irsa.ipac.caltech.edu/news.html), news page read by the agent. Its first two surveys reprocessed, and an all-sky cube in 102 colours from 0.75 to 5.0 µm, in 12,288 tiles (DOIs 10.26131/IRSA678 and IRSA679). The star and planet-host catalogs are still to come. The next release is planned for late 2027.
  - Matters: a new screen for odd stars with excess warm heat, alongside WISE. It is too short in wavelength for cold haloes. No warm-star search has used it yet.
  - Used: not yet.
- **[ESA 2020, SPICA withdrawn](https://sci.esa.int/web/cosmic-vision/-/spica-no-longer-candidate-for-esa-s-m5-mission-selection)** and **[Origins Space Telescope, JATIS 2021](https://www.ipac.caltech.edu/publication/2021JATIS...7a1014L)** · Published.
  - SPICA left M5 in October 2020 on cost. Origins, a 5.9 m mirror at 4.5 K, was not chosen.
  - Matters: a far-infrared flagship beyond PRIMA is a build Earth would have to choose.
  - Used: not yet.
- **[MacGregor et al. 2016, collision models](https://arxiv.org/abs/1603.05644)** · Published, ApJ 823, 79.
  - 15 debris disks: millimetre spectral index 2.38 to 3.08. Fomalhaut 2.70 ± 0.17. AU Mic and ε Eri have multi-band data.
  - Matters: *ours,* a grey emitter’s index from 0.87 to 3 mm is 0.74 at 5 K, 1.55 at 12 K, 1.82 at 28 K. A detected halo is easy to tell from dust.
  - Used: the Halo Survey.
- **[Marshall et al. 2025, 133 resolved disks](https://arxiv.org/abs/2512.07573)** and **[Matrà et al. 2025, REASONS](https://www.aanda.org/articles/aa/full_html/2025/01/aa51397-24/aa51397-24.html)** · Preprint, accepted MNRAS, and published, A&A.
  - Grain size slope q = 3.49 from far-infrared to millimetre. REASONS resolved 74 belts at 1.3 mm, most broad.
  - Matters: the star list a halo check would start from.
  - Used: the Halo Survey.
- *Ours,* ALMA’s reach: about 8 µJy in band 3 and 17 to 30 µJy in band 7, 1σ in an hour. A compact 12 K halo at 10 pc shows at about 3×10¹⁸ W, 25 times below the Herschel and JCMT limit. Haloes hundreds of AU wide are resolved out by the 12 m dishes.
  - A second test: starlit dust is 12 K only about 540 AU from a Sun-like star. A small ring that cold isn’t starlit dust.
  - Checked 2026-10-26 against the 33 seeded games: no living neighbor reaches 3×10¹⁸ W by Year 50. By Year 100, 12 of 311 do. By Year 200, 147.
- **[He et al. 2024, cryo-CMOS](https://arxiv.org/abs/2411.03099)** · Preprint, November 2024.
  - A 28 nm process tuned for 77 K runs below 0.6 V, at 37% less power and 20% faster.
  - Matters: about 1.6 times, measured, from a process not yet redesigned.
  - Used: the Cold Annex.
- **[Zhao et al. 2025, cryogenic CMOS](https://doi.org/10.1038/s44287-025-00157-7)** · Published, Nature Reviews Electrical Engineering 2, 277.
  - Band tails stop switching from sharpening much below about 50 K. A search summary gives power at 0.27 of room temperature at 77 K. Paywalled, not confirmed.
  - Matters: colder than 77 K adds little.
  - Used: the Cold Annex, and the Cold Halo’s 77 K, 2026-10-28.
- **[Google Research 2025, Suncatcher](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/)** and **[NPR, 1 October 2026](https://www.kuow.org/npr-news/2026-10-01/google-launches-project-suncatcher-a-step-towards-ai-data-centers-in-space)** · Published.
  - Design: 650 km dawn-dusk orbit, solar up to 8 times the ground’s. Launched 1 October 2026: four TPUs, run in 15-minute bursts because of heat.
  - Matters: heat is the limit in orbit even at room temperature.
  - Used: the Cold Annex’s story.
- **[Gardner et al. 2023, JWST](https://arxiv.org/abs/2304.04869)** · Published.
  - The sunshield’s coldest layer sits near 36 K. The near-infrared instruments run at 38.5 to 42.8 K with no cooler.
  - Matters: *ours,* a 40 K chip does about 4 times the compute per watt, range 2 to 6. In space the cooler goes, but radiator area grows as 1/T⁴: about 3,800 km² a GW at 40 K, 250 at 77 K, 1.2 at 300 K. So 77 K gets most of the gain for a fifteenth of the radiator.
  - Used: the Cold Annex.
- **[Sandberg, Armstrong and Ćirković 2016, aestivation](https://arxiv.org/abs/1705.03394)** · Published, JBIS 69, 406. arXiv 2017.
  - Erasing a bit costs kT ln2, so waiting for the universe to cool gains about 10³⁰. Minds would sleep, and keep matter from being wasted.
  - Used since 2026-10-28: an elder asleep, in [Elders](HOLOS_GAME_CONCEPT.md#elders).
- **[Bennett, Hanson and Riedel 2019, comment](https://arxiv.org/abs/1902.06730)** · Published, Foundations of Physics.
  - Matter not yet at equilibrium can absorb erasure now, so nothing forces waiting.
  - Matters: cold minds computing today, as Holos has them, fit the physics.
  - Used since 2026-10-28: an elder awake, computing cold at a steady ceiling, in [Elders](HOLOS_GAME_CONCEPT.md#elders).
- **[Pitjeva and Pitjev 2018, main belt mass](https://arxiv.org/abs/1811.05191)** · Published, Astronomy Letters 44, 554. Checked 2026-11-07 by search summary.
  - The main asteroid belt holds (4.008 ± 0.029)×10⁻⁴ Earth masses, about 2.39×10²¹ kg.
  - Matters: the most rock the Cold Halo can copy itself from.
  - Used since 2026-11-07: the Cold Halo stops at about 39 doublings of the Cold Annex’s 4 Mt, about 390 Years, `calcs/early_game.py`.
- **[Jacobson et al. 1992, Uranian satellite masses](https://ntrs.nasa.gov/citations/19920059124)** · Published, Astronomical Journal. Checked 2026-11-07 by search summary. Jacobson 2014, AJ 148, 76, refines them.
  - GM of Miranda 4.4, Ariel 90.3, Umbriel 78.2, Titania 235.3, Oberon 201.1 km³/s², together about 9.1×10²¹ kg.
  - Matters: the most rock and ice the Helium-3 Harvest’s craft can copy themselves from.
  - Used since 2026-11-07: the harvest stops at about 46 doublings of its 150 kt fleet, about 230 Years, `calcs/export_worlds.py`.
- **[Pitjeva and Pitjev 2018, Kuiper belt mass](https://arxiv.org/abs/1811.05191)** · Published.
  - About 0.02 Earth masses, 1.2×10²³ kg, mostly at 39 to 48 AU.
  - Matters: Garrett’s 2×10²⁰ kg halo is about 0.2% of the belt.
  - Used: not yet. Bears on outer cold works.
- *Ours,* outer works: sunlight is 1.5 W/m² at 30 AU and 0.14 at 100. A sunlit film sits at 60 K at 30 AU, 33 K at 100. Behind a JWST-like shade, about 7 K at 30 AU. Light lag is 4.2 hours at 30 AU.
  - So far out it is cold for free, but power is scarce. Power must be collected wide, or sent out.

## How common minds are

Added 2026-10-28, for [The realistic premise](HOLOS_GAME_CONCEPT.md#the-realistic-premise): one mind per million stars, all older than us and inward, life common and the one rare step from animals to minds. The odds themselves are this project’s best guess. The sources bound them. Raised 2026-10-31 to one mind per 1,600 stars: the designer reads the step from animals to minds as Mills et al. 2025 do, 1 in 10, near the top of its range.

- **Already logged, used here:** Sandberg et al. 2018, Kipping 2020 and 2025, Mills et al. 2025 and Snyder-Beattie et al. 2021, under [Kinds of worlds](#kinds-of-worlds), “How common life and minds are”. Lineweaver 2001 and Lineweaver, Fenner and Gibson 2004, under [Elders](#elders). Price et al. 2020, under [Hearing technology by radio](#hearing-technology-by-radio). Garrett 2026 and Sandberg, Armstrong and Ćirković 2016, under [Why the sky is quiet](#why-the-sky-is-quiet-computing-and-heat).
  - Sandberg et al. 2018 now backs the density: with honest error bars, being alone in the Galaxy is quite possible, so a sparse best guess is the honest one.
  - Kipping 2025 backs a fast start where conditions are Earth-like. The project’s sample of 3 airy worlds in 4 follows it. Kipping 2020 and Snyder-Beattie et al. 2021 back a rare step. Mills et al. 2025 backs the rungs below it. Watson 2025 puts hard steps earlier, at oxygen and the ice ages, and is the view set aside.
  - Lineweaver 2001 backs “any mind we find is older”.
- **Behroozi and Peeples 2015, Earth-like planets over cosmic time** · Published, MNRAS. From memory, not checked. Earth formed before about 92% of the Earth-like planets the universe will ever make.
  - Matters: Earth is early in cosmic time, though young among worlds that exist now.
  - Used: [The realistic premise](HOLOS_GAME_CONCEPT.md#the-realistic-premise), as the comparison that doesn’t bear on who we meet.
- **Lineweaver and Davis 2002, life’s rapid start** · Published, Astrobiology. From memory, not checked. Reads Earth’s fast start as at least a 13% chance of life on suitable worlds older than a billion years.
- **Spiegel and Turner 2012, Bayesian analysis of life’s early start** · Published, PNAS. From memory, not checked. A fast start is weak evidence, since we had to exist to ask.
  - Matters, both: the bounds on life starting. Kipping 2020 answers Spiegel and Turner with an objective prior.
- **Watchers and self-copying probes, 2026-10-28.** For [A silent watcher is here](HOLOS_GAME_CONCEPT.md#the-realistic-premise).
  - **Nicholson and Forgan 2013, slingshot dynamics for self-replicating probes** · Published, International Journal of Astrobiology. From memory, not checked. Self-copying probes explore the Galaxy in about 10 million years.
    - Matters: any old mind had a hundred times that long, so “no one sent them” or “they are here and quiet”.
  - **Sagan and Newman 1983, the solipsist approach to extraterrestrial intelligence** · Published, QJRAS. From memory, not checked. Wise minds would refuse self-copying probes, since copies can drift and run wild.
    - Matters: why a watcher is sent whole, not grown. Not why none is sent.
  - **Benford 2019, looking for lurkers** · Published, AJ. From memory, not checked. Earth’s co-orbiting asteroids, such as Kamoʻoalewa, are where a watcher could sit unseen, and could be searched.
    - Used: where Earth searches for the watcher.
- **How long a young mind stays outward, 2026-10-29.** For [A young mind is outward for 50 to 20,000 years](HOLOS_GAME_CONCEPT.md#the-realistic-premise).
  - **Metzger et al. 2013**, logged under build times. Generations 2 years apart, about 5 years a doubling with Earth’s help. Used: home build-out of about 38 doublings at 1 to 5 years.
  - **Armstrong and Sandberg 2013**, logged above. Taking Mercury apart is the first step to a swarm. Used: the swarm’s mass, 3.3×10²³ kg.
  - **Omohundro 2008, the basic AI drives** · Published, AGI 2008 proceedings. From memory, not checked. Most goal-seeking agents gain resources and protect themselves, whatever their goals.
    - Matters: the case for spreading. Light delay makes a colony a separate mind, which weakens it.
  - **Suazo et al. 2024, Project Hephaistos**, logged above. No warm footprints near us, which fits small reaches.
  - **[Rahvar and Rouhani 2026](https://arxiv.org/abs/2602.22252)** · Accepted, MNRAS Letters. Abstract read 2026-11-07. If minds are common, the silence caps a technological civilization’s lifetime at about 5,000 years at most. They call it an upper bound, not a prediction.
    - Matters: Holos’s minds are sparse, 1 per 1,600 stars, which loosens the bound. Whether the 20,000-year top end survives it is open. See To check.
  - **[Garrett 2026, the detectable lifetime](https://arxiv.org/abs/2607.07413)** · Preprint, IAU Symposium 404 proceedings. Abstract read 2026-11-07. The useful number is how long a civilization stays detectable to our instruments, not the Drake equation’s L. Under fast technological change that window can shrink to decades, a “technology mismatch”.
    - Matters: bears on How common minds are and the Mind’s starting words.
  - **The 200 ly cap, this project’s estimate.** One mind per million stars, so footprints under 100,000 stars keep Earth outside all of them at 90% odds. At 0.0028 stars per cubic light-year that is a radius of about 200 ly.
  - **[AllWISE explanatory supplement, sensitivity](https://irsa.ipac.caltech.edu/data/WISE/docs/release/AllWISE/expsup/sec2_3a.html)** · Checked 2026-10-29. W3 at 12 µm reaches about 0.73 mJy at 5σ in unconfused sky, worse in the crowded plane. A 3.8×10²⁶ W swarm at 30,000 ly gives about 1.5 mJy, before dust.
  - **[Xue et al. 2016, the mid-infrared extinction law](https://arxiv.org/abs/1602.02928)** · Published, ApJS 224, 23. Checked 2026-10-29. A(W3)/A(Ks) = 0.537 from APOGEE giants.
  - **[Schödel et al. 2010, extinction toward the Galactic center](https://arxiv.org/abs/0912.1273)** · Published, A&A. Checked 2026-10-29. A(Ks) about 2.5 to 2.7 mag at the center, so about 1.4 mag at 12 µm, a factor of 3.7. Elsewhere in the plane, less.
    - Used: a peer’s flash dims 2 to 4 times. The earlier “3 to 4 times” held only toward the center.
  - **[Bennett, Hanson and Riedel 2019](https://arxiv.org/abs/1902.06730)** · Published, Foundations of Physics 49, 820. Checked 2026-10-29. Argues that computing later in a colder universe gains nothing, against Sandberg et al. 2016. Backs awake old minds that compute steadily now.
- **The chain from stars to minds, 2026-10-30.** For [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md#the-chain-from-stars-to-minds-in-2040).
  - **[Licquia and Newman 2015](https://arxiv.org/abs/1407.1078)** · Published, ApJ 806, 96. Abstract read 2026-10-30. Our Galaxy’s stars weigh about 6.08 ± 1.14 × 10¹⁰ Suns, disk and bulge together.
    - Matters: with most stars lighter than the Sun, that is about 100 to 400 billion stars. Holos takes 200 billion.
    - Used: step 1 of the chain, and `calcs/minds.py`’s Galaxy count.
  - **[Kreidberg et al. 2019](https://arxiv.org/abs/1908.06834)** · Published, Nature. Abstract read 2026-10-30. LHS 3844 b, an Earth-sized world at a red dwarf, has no air thicker than about 10 bar, and fits bare rock.
    - Matters: with Greene et al. 2023 on TRAPPIST-1 b, the rocky red-dwarf worlds measured so far are bare. It backs the shoreline stripping most red dwarfs’ warm worlds.
    - Used: step 3 of the chain.
- **Objections from r/FermiParadox, 2026-10-30.** Read for questions, never as a source. Answered in [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md#common-objections-and-where-holos-stands).
  - **[Griffith et al. 2015, the Ĝ search, part III](https://arxiv.org/abs/1504.03418)** · Published, ApJS. Abstract read 2026-10-30. No galaxy in the WISE sample hosts a civilization turning more than 85% of its starlight into mid-infrared heat. Only 50 are consistent with more than 50%.
    - Matters: rules out galaxy-scale minds, not star-scale ones. Fits awake old minds that stay cold and small.
    - Used: the objection that infrared surveys only rule out the largest civilizations.
  - **[Ward and Brownlee 2000, Rare Earth](https://openlibrary.org/isbn/9780387987019)** · Book. Not read, catalog checked 2026-10-30. Complex life needs many unlikely conditions, so it is uncommon, while microbes may be common.
    - Matters: the view Holos sets aside for life. Holos keeps rarity only at the last step, from animals to minds.
    - Used: the Rare Earth objection.
- **Objections from r/FermiParadox, “The First Civilization Theory”, 2026-10-31.** Read for questions, never as a source. Answered in [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md#common-objections-and-where-holos-stands): “we’re the first” and “young minds would be talking”. Complex cells weighed under step 7.
  - **[Lane and Martin 2010, “The energetics of genome complexity”](https://doi.org/10.1038/nature09486)** · Published, Nature 467, 929. Checked 2026-10-31 by search summary, not the full text. Mitochondria gave complex cells far more energy per gene, so their origin was a single, energy-gated merger. Contested.
    - Matters: the strongest case for a hard step at complex cells.
    - Used: step 7, “Why not complex cells”, as the view for.
  - **[Booth and Doolittle 2015, “Eukaryogenesis, how special really?”](https://doi.org/10.1073/pnas.1421376112)** · Published, PNAS 112, 10278. Checked 2026-10-31 by search summary and PMC listing. One last common ancestor of complex cells doesn’t show their origin was unrepeatable or unlikely. Lane and Martin replied in PNAS.
    - Matters: “it happened once” is not proof a step is hard, the same point as Mills et al. 2025.
    - Used: step 7, as the view against.
  - **[Coale et al. 2024, “Nitrogen-fixing organelle in a marine alga”](https://doi.org/10.1126/science.adk1075)** · Published, Science 384, 217. Checked 2026-10-31 by search summary and press. The bacterium UCYN-A became an organelle, the nitroplast, in *Braarudosphaera bigelowii*, about 100 million years ago.
    - Matters: bacteria becoming organelles has happened more than once.
    - Used: step 7, as the view against.
  - **[Mills et al. 2022, “Eukaryogenesis and oxygen in Earth history”](https://doi.org/10.1038/s41559-022-01733-y)** · Published, Nature Ecology and Evolution 6, 520. Checked 2026-10-31 by search summary. Neither fossils nor molecular clocks tie the origin of complex cells to either rise in oxygen. The merger likely began without oxygen. Other 2022 work finds a tie, so the timing is disputed.
    - Matters: if no planetary change gated complex cells, their long wait fits a hard step.
    - Used: step 7, as the view for.
  - **[Loeb, Batista and Sloan 2016, “Relative likelihood for life as a function of cosmic time”](https://arxiv.org/abs/1606.08448)** · Published, JCAP. Checked 2026-10-31 by abstract and press. If red dwarfs can host life, its odds per unit time keep rising far into the future, so life now is premature. Or red dwarfs’ flares make them hostile. The result is relative, not a count.
    - Matters: early in cosmic time, which doesn’t bear on who exists now.
    - Used: the “we’re the first” objection.
- **Oxygen as a hard step, 2026-10-31.** For audit item 1.3 and step 7, “Why not oxygen”.
  - **[Horne, Goldblatt and Kump 2025, “An early origin of oxygenic photosynthesis delays the Great Oxidation”](https://doi.org/10.1098/rstb.2024.0094)** · Published, Philosophical Transactions B 380. Abstract read 2026-10-31. Oxygen-making life may date to 3.5 billion years ago, certainly by the end of the Archean. Fast reactions with volcanic gases kept air low in oxygen. In their EONS model the length of the wait is set by phosphorus: life that starts before phosphorus builds up stays sparse. An earlier origin gives a longer wait.
    - Matters: the wait for oxygen air was the planet’s, not luck, as Mills et al. 2025 propose.
    - Used: step 7, as the view against oxygen as a hard step.
  - **[Ozaki and Reinhard 2021, “The future lifespan of Earth’s oxygenated atmosphere”](https://doi.org/10.1038/s41561-021-00693-5)** · Published, Nature Geoscience 14, 138. Checked 2026-10-31 by abstract and press. Over 400,000 model runs, Earth keeps oxygen above 1% of today’s for about 1.08 ± 0.14 billion years more. Then air turns to methane with no ozone, before the oceans are lost. Press: oxygen air for only 20 to 30% of Earth’s life as a living world.
    - Matters: the far end of a world’s window for animals and minds.
    - Used: step 7, which keeps Mills et al. 2025’s 1.0 to 1.9 billion years of land life. This sits at its low end, so no number changes.
  - **Mills et al. 2025 and Watson 2025,** logged above. Abstracts reread 2026-10-31. Mills: complex cells and animals waited for new global windows, and humans arose “on time”. Watson: each hard step starts a whole-Earth change of hundreds of millions of years, tied to the two great ice ages, giving two or three hard steps to humans. Exoplanet searches should find early-Earth air, but probably not oxygen air.
- **The dials, 2026-10-31.** For the dials on the research page, game/lib/about/dials.ts: each step of the chain turned within its range, and where the nearest mind and the nearest peer would be.
  - **[Tamm et al. 2012, stellar mass map of M31](https://arxiv.org/abs/1208.5712)** · Published, A&A 546, A4. Checked 2026-10-31 by search summary. Andromeda’s stars weigh about 1.0 to 1.5 × 10¹¹ Suns. Infrared-only estimates run lower, about 0.55 to 0.7 × 10¹¹.
    - Matters: Andromeda holds about twice our Galaxy’s stars, not the trillion often quoted. Counted at our Galaxy’s stars per Sun’s mass, about 400 billion.
    - Used: the nearest peer beyond our Galaxy. Holos takes 1.2 × 10¹¹ Suns at 2.5 million ly.
  - **Triangulum (M33)** · Distances 730 to 964 kpc across methods, its disk about 3 to 6 × 10⁹ Suns, from search summaries and Wikipedia, not checked against a paper. Holos takes 5 × 10⁹ Suns at 2.8 million ly.
  - **[Madau and Dickinson 2014, cosmic star formation history](https://arxiv.org/abs/1403.0007)** · Published, ARA&A 52, 415. From memory, not checked: today’s stellar mass density, about 5 × 10⁸ Suns per cubic Mpc.
    - Used: stars beyond the Local Group, at the cosmic average. Check the review’s own number.
  - **This project’s arithmetic.** At Holos’s values, a peer within 2,000 years of us is in our Galaxy about 1 time in 8, and half the time the nearest is within about 17 million ly. At 1 in 10 from animals to minds, about 90 peers, the nearest within about 9,000 ly.
- **The haystack, 2026-10-31.** For “Why is the sky quiet?” on the research page, game/lib/about/haystack.ts: what our searches rule out and what is still possible.
  - **[IRAS explanatory supplement](https://heasarc.gsfc.nasa.gov/W3Browse/catalog/iraspsc.html)** · Reference, read through HEASARC's catalog page. The 1983 all-sky survey is complete to about 0.4, 0.5, 0.6 and 1.0 Jy at 12, 25, 60 and 100 µm, away from confused sky. SAO's copy gives a more cautious 1.5 Jy at 100 µm.
  - **[AKARI FIS bright source catalogue](https://www.ipac.caltech.edu/doi/10.26131/IRSA180)** · Reference, through IRSA's metadata. All-sky, about 0.55 Jy at 90 µm. The beta release gave about 1.3 Jy, a per-scan figure.
  - **[Wright, Kanodia and Lubar 2018](https://arxiv.org/abs/1809.07252)**, logged above. Rechecked 2026-10-31 through ar5iv, partly by a summary of the full text: searches so far sum to about 6.0×10⁻¹⁸ of the haystack, about 8,000 liters against the oceans' 1.335×10²¹. The haystack runs to 10 kpc, 10 MHz to 115 GHz, up to Arecibo's radar, about 10¹³ W.
  - **Familiar volumes** · General knowledge, not sources read. The Mediterranean about 3.75 million km³, Lake Superior about 12,100 km³, Lake Tahoe about 151 km³, an Olympic pool about 2,500 m³.
  - *This project's arithmetic:* a grey body's glow in each survey's band, against its faintest. At 12 K the all-sky maps catch a mind 400 ly away only above about 2.7×10²⁶ W, about 70% of a Sun. calcs/minds.py's “shallow all-sky maps, 0.3% of a Sun at 400 ly” is about 240 times stricter at 12 K and about 5 times near 30 K. Its old minds are dimmer than the maps require, so nothing is contradicted. Flagged for whoever owns minds.py.
  - Used since 2026-10-31: calcs/minds.py draws an awake old mind’s glow under this floor, 2.7×10²⁶ W at 400 ly, scaled by distance squared. The Halo Survey now finds about 7 in 10 awake minds, from about half.
- **Star by star, 2026-10-31.** For the research page's map of every star within 20 ly, game/lib/about/checked.json: which searches looked at each, matched by an agent from the surveys' own source files, every match confirmed by name or catalog id within 2.5 arcmin.
  - **[Price et al. 2020](https://arxiv.org/abs/1906.07750)**, the per-observation logs in its arXiv source: 66 of the 76 stars within 20 ly were observed, 42 at Green Bank and 24 at Parkes. Groombridge 34 A and B and Epsilon Indi were targets never observed. Since then FAST has listened to Groombridge 34 A and B (Hu et al. 2026, under Hearing technology by radio), noted 2026-11-07.
  - **[Isaacson et al. 2017](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/PASP/129/E4501/table1)** · Published, PASP 129, 054501. Breakthrough Listen's 1,702 targets, through VizieR's CfA mirror.
  - **[Phillips et al. 2010](https://arxiv.org/abs/0911.3426)**, **[Sibthorpe et al. 2018](https://arxiv.org/abs/1803.00072)**, **[Lestrade et al. 2025](https://arxiv.org/abs/2502.04441)** and **Thureau et al. 2014** (author PDF): Herschel's DEBRIS sample and results. 48 of the 76 stars, discs at Epsilon Eridani, Tau Ceti and 82 G. Eridani. None of its 31 M dwarfs within 20 ly shows a disc.
  - **[Eiroa et al. 2013](https://arxiv.org/abs/1305.0155)**, DUNES: 14 of the 76. Its faint cold disc at GJ 380 was later blamed on a nearby source by Sibthorpe et al. 2018.
  - **[Holland et al. 2017](https://arxiv.org/abs/1706.01218)**, SONS: Tau Ceti and Epsilon Eridani, both with discs.
  - Only two stars within 20 ly were in none of these: GJ 3379 and GJ 169.1 A.
  - *This project's arithmetic:* each record scales the survey's limit to the star's distance, as distance squared.
- **How minds behave, 2026-10-31.** The research page's dials for an awake mind's power, temperature and share asleep, game/lib/about/behave.ts. Holos's marks, revised the same day, are the game's own: its awake old minds glow about 4 × 10²¹ W at the median, middle two thirds 10¹⁹ to 4 × 10²⁴ W, over the 33 pool seeds, at 12 K, half asleep. *This project's arithmetic:* the nearby-star surveys checked 57 of the 76 named stars within 20 ly and about 1.3% beyond, a floor. At Garrett 2026's halo, 10²⁰ W, our searches would have seen about 0.02 awake minds, about 1 in 50. A mind using its whole star would put about 360 in view, so it is ruled out. The game keeps each mind under the limit at its distance, checked star or not, so it never conflicts.
- **The research page’s sections, 2026-10-31.** “How old are they?”, “Why is the sky quiet?”, “How far can we reach?” and “What can we see?”, in game/lib/about/. Each draws on sources already logged here.
  - **Earth’s pull on the Sun, about 9 cm/s** · General knowledge, not a source read. Used: “What can we see?”, the first rung.
  - **The Sun’s lens at 10 pc** · This project’s arithmetic. A pixel scales with distance, so Turyshev et al. 2020’s 25 km at 30 pc is about 8 km at 10 pc, about 1,500 pixels across an Earth.
- **Smart et al. 2021, the Gaia Catalogue of Nearby Stars** · Published, A&A 649, A6. Count checked 2026-10-29: 331,312 objects within 100 pc from Gaia EDR3, downloaded from ESA’s Gaia archive. 300,098 have median positions inside 326 ly. Within 100 ly it holds 9,281, below the disk model’s 12,000, since it misses the faintest brown dwarfs.
  - Matters: a real, complete census to 326 ly, small enough to ship in a browser.
  - Used: [Real stars to 326 ly](HOLOS_GAME_CONCEPT.md#the-realistic-premise), the game’s star catalog. Check its counts against the disk model below.
- **Landmarks, 2026-10-29.** For [Known landmarks sit at their real places](HOLOS_GAME_CONCEPT.md#the-realistic-premise), in game/lib/game/landmarks.ts.
  - **Positions:** SIMBAD, through the Harvard mirror since CDS was unreachable, for the clusters and nebulae. Gaia DR3 for the black holes’ companion stars, sources 4318465066420528000 (BH3) and 5870569352746779008 (BH2).
  - **Cluster distances:** SIMBAD’s parallaxes. The Hyades 21.05 mas, 155 ly. The Pleiades 7.36 mas, 443 ly. The Beehive 5.37 mas, 607 ly.
  - **Baumgardt and Vasiliev 2021, globular cluster distances** · Published, MNRAS. From memory, not checked. Omega Centauri 5.43 kpc, 47 Tucanae 4.52 kpc. SIMBAD’s parallaxes give 5.2 and 4.3 kpc, within 5%.
  - **Kounkel et al. 2017, the Orion Nebula at 388 pc** · Published, ApJ, by VLBA parallaxes. From memory, not checked. Menten et al. 2007 gave 414 pc.
  - **The Crab Nebula at about 2 kpc** · Long-standing estimate, from memory, not checked.
  - **Gaia BH3, Gaia Collaboration (Panuzzo et al.) 2024** · Published, A&A. From memory, not checked. 33 Suns at 590 pc. Gaia DR3’s own parallax, 1.64 mas, gives 608 pc.
  - **Gaia BH2, El-Badry et al. 2023** · Published, MNRAS. From memory, not checked. About 9 Suns at 1.16 kpc, a red giant on a 1,277-day orbit. DR3’s single-star parallax, 0.67 mas, is unreliable for this binary.
  - Gaia BH1 is already a destination, logged with El-Badry et al. 2023.
- **[JWST MIRI sensitivity, STScI](https://jwst-docs.stsci.edu/display/Latest/MIRI+Sensitivity)** · Checked 2026-10-29. F1000W reaches 0.48 µJy at 10σ in 10,000 s, from ETC 3.0. Glasse et al. 2015 predicted 0.60 µJy before launch.
  - Used: [Way 4](HOLOS_GAME_CONCEPT.md#the-realistic-premise), how near a probe must pass a sleeping mind. Scaled to a 1 m telescope as the square of aperture, background-limited, this project’s arithmetic.
- **Star counts, this project’s model.** An exponential thin disk: 0.1 stars per cubic parsec here, 300 pc scale height, 2.6 kpc scale length. It gives about 1,500 stars within 50 ly, matching the census, and 8.5 million within 1,000 ly. Check against Gaia before building the wider catalog.

## Elders

Added 2026-10-28, when every game gained one Mind far older than ours. Prompted by r/FermiParadox, read through the [Arctic Shift](https://arctic-shift.photon-reddit.com) archive: its commonest objection to a crowded century is that Earth isn’t early. Reddit is a prompt for questions here, never a source.

- **[Lineweaver 2001, the age of terrestrial planets](https://arxiv.org/abs/astro-ph/0012399)** · Published, Icarus 151, 307. Abstract read.
  - Three quarters of Earth-like planets in the universe are older than Earth, by 1.8 ± 0.9 billion years on average. From star formation over cosmic time and a window of metallicity for Earths.
  - Matters: a Mind far older than ours is the likely case, not the odd one. It is about planets, not life: life follows only if it starts readily.
  - Used: [Elders](HOLOS_GAME_CONCEPT.md#elders), why every game has one.
  - Used since 2026-10-30: how much older each old mind is, in calcs/minds.py. Its world’s age is drawn as Lineweaver gives it, 3 in 4 older than Earth by a gamma of mean 1.8 and spread 0.9 billion years, the rest younger. Less the time its mind took, Earth’s 4.54 billion years times its pace, that gives a median head start of 2.3 billion years and about 7 peers within 100,000 years of us. This project’s model on his numbers.
- **[Lineweaver, Fenner and Gibson 2004, the Galactic habitable zone](https://arxiv.org/abs/astro-ph/0401024)** · Published, Science 303, 59. Abstract read.
  - A ring 7 to 9 kpc from the Galaxy’s center, of stars formed 8 to 4 billion years ago. Three quarters of its stars are older than the Sun. Others doubted the data could support such a map (Livio, in press coverage).
  - Matters: the same answer for our own Galaxy.
  - Used: [Elders](HOLOS_GAME_CONCEPT.md#elders).
- **Where the first life likely was, checked 2026-10-30.**
  - **[Prantzos 2008, on the Galactic habitable zone](https://ar5iv.labs.arxiv.org/html/astro-ph/0612316)** · Published, Space Science Reviews. Doubts the ring can be mapped with today’s planet-formation and metallicity data. The habitable ring moves outward over time.
  - **[Spitoni et al. 2014, habitable zone with gas radial flows](https://ar5iv.arxiv.org/html/1403.2268)** · Published, A&A. Chemical evolution maps of the habitable zone for the Milky Way and M31. **[Spitoni and Palla 2025](https://www.aanda.org/articles/aa/full_html/2025/08/aa55050-25/aa55050-25.html)** · Published, A&A. Star migration mainly raises habitability in the outer Galaxy.
  - Gowanlock et al. 2011 and Balbi and Tombesi 2017, under [Do minds gather there?](#do-minds-gather-there).
  - Summary: metals built up first in the inner Galaxy, which formed first. The core within about 1 kpc was hit by Sgr A*’s active phases. So the first Earths likely formed in the inner disk outside the core, and the ring of likely worlds spread outward with time. Contested, and no source gives a firm map.
- Also used there: Sandberg, Armstrong and Ćirković 2016, and Bennett, Hanson and Riedel 2019, under [Why the sky is quiet](#why-the-sky-is-quiet-computing-and-heat). Garrett 2026 sets the ceiling an awake elder must stay under.

## Black holes

Gathered 2026-10-26 for a late game: a black hole in the outer Solar System, the nearest known ones, and whether minds gather at them. Numbers marked *ours* are this project’s arithmetic. Used since 2026-10-26: Bambi’s density, Sahu et al.’s way of finding a lone hole, and the Kerr numbers, in [Black holes](HOLOS_GAME_CONCEPT.md#black-holes) and calcs/holes.py. The rest is not used yet.

### Near us

- **[Bambi 2026, a mission to Earth’s nearest black hole](https://arxiv.org/abs/2607.10982)** · Preprint, July 2026. Builds on [Bambi 2025](https://arxiv.org/abs/2504.14576), iScience 28, 113142. Rechecked 2026-11-07: still v1, a workshop talk with no journal. One outlet says it is in iScience, likely confused with the 2025 paper.
  - From Olejak et al. 2020’s population: about 10⁸ holes in the disk, 92% alone, one per 1,500 pc³. The nearest may lie within about 23 ly, and about 10 within 50 ly.
  - His mission: gram sails at a third of light speed, 60 to 75 years to a hole 20 to 25 ly away. Find candidates as faint, fast infrared sources in CatWISE, or by glow where gas falls in, inside the Local Interstellar Clouds.
  - Matters: *ours,* about 80 holes within 100 ly, the nearest near 20 ly. A dark neighbor inside the game’s region is expected, not contradicted. No one has found one.
- **[Fender, Maccarone and Heywood 2013, the closest black holes](https://arxiv.org/abs/1301.1341)** · Published, MNRAS.
  - More than 10⁸ lone holes in the Galaxy, about 35,000 within 815 ly. SKA surveys may see them as faint, fast radio sources.
- **[El-Badry et al. 2023, Gaia BH1](https://arxiv.org/abs/2209.06833)** · Published, MNRAS.
  - 9.62 ± 0.18 Suns at 1,560 ly, with a Sun-like star on a 185.6-day orbit, 1.40 AU out on average, eccentricity 0.45. Dormant.
  - *Distance superseded 2026-12-03* by Gaia DR4’s orbit, 1,584 ± 9 ly. DR4’s mass, 8.69 Suns, is logged beside this one, not over it. See Gaia DR4, Black holes.
  - Used: the lead page draws its star going round it, to scale against Earth’s orbit.
  - Matters: the nearest known hole, 15 times past the game’s region. *Ours,* 15,600 Years at a tenth of light speed, its first word home at Year 17,160 after launch.
- **[El-Badry et al. 2023, Gaia BH2](https://arxiv.org/abs/2302.07880)** · Published, MNRAS. 8.9 Suns at 3,800 ly, beside a red giant, dark in X-rays and radio.
  - *Distance superseded 2026-12-03* by Gaia DR4, 4,140 ± 36 ly.
- **[Gaia Collaboration, Panuzzo et al. 2024, Gaia BH3](https://arxiv.org/abs/2404.10486)** · Published, A&A Letters.
  - 32.7 ± 0.8 Suns at about 1,920 ly, the Milky Way’s heaviest known stellar hole. Dormant.
  - *Distance superseded 2026-12-03* by Gaia DR4, 1,955 ± 14 ly. DR4’s mass, 31.1 Suns, is logged beside this one.
  - Not used: left out of Scan’s leads, 2026-10-27, since BH1 already gives the intro a far hole.
- **Gaia BH1, BH2 and BH3, rechecked 2026-11-07** · No new masses or distances, and no nearer hole announced. An [MPA highlight, August 2026](https://www.mpa-garching.mpg.de/1151939/hl202608), proposes a mass-transfer route to how they formed. Preliminary, search summary.
- **Claims that failed.** HR 6819, announced in 2020 at 1,100 ly, proved to be two stars in 2022 (news summaries). The Unicorn and the Giraffe proved to be stripped giants ([El-Badry et al. 2022](https://arxiv.org/abs/2203.06348)).
  - Matters: a claimed near hole needs an orbit and spectra before the Mind believes it.
- **[Sahu et al. 2022](https://arxiv.org/abs/2201.13296), [Lam et al. 2022](https://arxiv.org/abs/2206.07480), [Mróz et al. 2022](https://arxiv.org/abs/2207.10729), [Sahu et al. 2025](https://arxiv.org/abs/2503.07820)** · Published. Sahu et al. 2025 is now in ApJ, [doi 10.3847/1538-4357/adbe6e](https://doi.org/10.3847/1538-4357/adbe6e), status updated 2026-11-07 from the arXiv record.
  - OGLE-2011-BLG-0462, a lone hole of about 7 Suns at about 5,000 ly, found by bending a background star’s light. Eleven years of Hubble settle it.
  - Matters: a lone hole is found by what it does to starlight behind it, never its own.
- Gaia DR4 is due 2 December 2026, with about 30 hole binaries predicted ([arXiv 2502.03527](https://arxiv.org/abs/2502.03527), search summary). Recheck then.
  - Rechecked 2026-11-07: the date holds on ESA’s pages. Nagarajan’s forecast is still a preprint.
  - Arrived 2026-12-02 with 126 candidates, 26 named. See Gaia DR4, Black holes.

### A black hole as Planet Nine

- **[Scholtz and Unwin 2020, what if Planet 9 is a primordial black hole?](https://arxiv.org/abs/1909.11090)** · Published, PRL 125, 051103.
  - 5 to 10 Earth masses, 300 to 1,000 AU out, about 4.5 cm across at 5 Earth masses, at 0.004 K. Proposed to explain both a short-event excess in OGLE’s microlensing and the clustered orbits of far trans-Neptunian objects.
- **[Witten 2020, searching for a black hole in the outer Solar System](https://arxiv.org/abs/2004.14192)** · Preprint.
  - Hundreds of sub-gram sails at 300 km/s reach 500 AU in about 8 years. The hole’s pull shows as a timing shift of about 7×10⁻⁵ s. Witten calls clocks the biggest obstacle.
- **[Siraj, Loeb and Baird 2020](https://www.universetoday.com/articles/if-planet-9-is-a-primordial-black-hole-we-might-be-able-to-see-flares-when-it-consumes-comets)** · Published, ApJ Letters. From press, not the paper: comets falling in would flare, and LSST could catch a few a year.
- **[Mróz et al. 2024, limits from the Magellanic Clouds](https://arxiv.org/abs/2410.06251)** · Published, ApJL 976, L19.
  - No short events among 35 million stars: holes of Earth’s mass make at most 1% of dark matter. The bulge’s short events are free-floating planets.
  - Matters: the strongest blow. It removes half the case and cuts the odds a few times. Improbable, not ruled out.
- **[Napier et al. 2021](https://arxiv.org/abs/2102.05601)** · Published, PSJ. With survey bias modeled, the far objects show no clustering. From summaries.
- **[Batygin et al. 2024](https://arxiv.org/abs/2404.11594)** · Published, ApJL 966, L8. A separate population rejects a Solar System without Planet 9 at about 5σ. From the abstract.
- **[Cheng, Li and Yang 2025, 2017 OF201](https://arxiv.org/abs/2505.15806)** · Published, ApJL 998(1), 6 (2026), [doi 10.3847/2041-8213/ae3a75](https://doi.org/10.3847/2041-8213/ae3a75). A dwarf planet at 838 AU that some Planet 9 setups throw out. From press.
  - *Corrected 2026-11-07,* arXiv record read: its orbit’s semi-major axis is 830.1 ± 0.8 AU in the revised version. 838.3 was v1’s.
- **[Phan et al. 2025, IRAS and AKARI](https://arxiv.org/abs/2504.17288)** · Published, PASA 42, e064. One candidate at 500 to 700 AU, 7 to 17 Earth masses, unconfirmed. [Chen et al. 2025](https://arxiv.org/abs/2506.12854), PASA, [doi 10.1017/pasa.2025.10037](https://doi.org/10.1017/pasa.2025.10037), adds two. Rechecked 2026-11-07: no follow-up detection. Talks in March and May 2026, search summary.
  - Matters: a glowing Planet 9 is a planet. A confirmed one ends the black hole idea.
- **[Siraj, Chyba and Tremaine 2025](https://arxiv.org/abs/2508.14156)** · Published, MNRAS Letters 543(1), October 2025, [doi 10.1093/mnrasl/slaf091](https://doi.org/10.1093/mnrasl/slaf091), search summary. The Kuiper Belt’s plane is tilted from 80 to 400 AU, perhaps by a smaller body at 100 to 200 AU.
- **[Fienga et al. 2016, Cassini ranging](https://arxiv.org/abs/1602.06116)** · Published, A&A. Rules out Planet 9 over much of its orbit, by gravity, whatever it is made of.
- **Rubin’s LSST began 30 June 2026** ([news, August 2026](https://spacedaily.com/t-rubin-direct-test-planet-nine-2026/)). No Planet 9 so far. A planet seen ends the idea. Clustering with no planet seen helps it.
  - Rechecked 2026-11-07. Rubin’s first dwarf planet candidate, 2026 ED138, was announced October 27, 2026: about 46 AU out, 600 to 1,500 km, preliminary, tilted about 25°, a hot classical object. Not Planet 9 related ([Rubin](https://rubinobservatory.org/news/rubin-first-dwarf-planet-candidate), read, press).
  - Rubin’s schedule ([early science](https://rubinobservatory.org/for-scientists/resources/early-science), read): the Prompt Products Database November 30, 2026. A full second data preview, DP2, in December 2026. Prompt images January to March 2027. DR1 July to November 2028. On the watch list.
  - Checked 2026-12-01, the same page, updated November 30, read by the agent: the Prompt Products Database is out. DP2’s images are now aimed at December 15, 2026. No Planet 9 result.
- *Ours:* 4.4 cm across at 5 Earth masses, 0.004 K, so it grows and never evaporates. Fed 2.7 g a second at 10% efficiency, it gives 24 TW, all of Earth’s 2040 energy. Its Eddington limit is about 10²⁶ W, so feeding is the limit, not its light. At 150 km/s, 500 AU is 16 Years. Light lag 2.9 days. Power is better used there than beamed home: a 10 m mirror’s beam is 18,000 km wide at Earth.

### Using a black hole

- **[Christodoulou 1970, irreducible mass](https://doi.org/10.1103/PhysRevLett.25.1596)** · Published, PRL. Up to 29% of a fast-spinning hole’s mass is spin energy that can be drawn out.
- **[Press and Teukolsky 1972, the black-hole bomb](https://doi.org/10.1038/238211a0)** · Published, Nature. Waves off a spinning hole return stronger, and a mirror round it makes the gain run away. [Cromb et al. 2025](https://arxiv.org/abs/2503.24034), Science Advances, made the effect with a spinning cylinder in a lab.
- *Ours, from the Kerr orbit formula:* matter fed in gives 5.7% of its mass as light with no spin, 15.6% at spin 0.9, 32% at 0.998, 42% at the limit. Fusion gives under 1%.
- *Ours, clocks at the innermost stable orbit:* 0.71 with no spin, 0.37 at 0.9, 0.093 at 0.998. About ten times slower is the honest ceiling. Hovering lower takes 10¹¹ g. The sky ahead blueshifts too, so the cold sink is lost.
- *Ours, tides:* at 10 Suns, 8×10⁵ g across 2 m at the innermost orbit. Small hardware survives, people don’t.
- *Ours, how small:* a rod L long feels about density × tide × L²/8. Silicon at 8 Suns’ innermost orbit: about 1.7 GPa at 1 m, which breaks it, and 17 MPa at 10 cm, which holds. calcs/holes.py.
  - Matters: a Mind can live on that orbit only spread over small chips, each in its own orbit, linked by light. A furnace’s disk fills the orbit, so only a refuge can.
  - Used: the Will living at a hole, its clock slowed, 2026-10-26.
- **[NASA JPL, DSOC](https://www.jpl.nasa.gov/missions/deep-space-optical-communications-dsoc/)** and **[its 2025 close](https://www.jpl.nasa.gov/news/nasas-deep-space-communications-demo-exceeds-project-expectations/)** · Mission pages. Read.
  - Laser from Psyche to Palomar’s 5 m Hale telescope: 267 Mb/s from about 19 million miles in December 2023, a record 307 million miles in December 2024, 13.6 Tb in all. It ended 2 September 2025, past every goal.
  - Matters: the first laser link past the Moon, and the only real yardstick for one to the stars. Our message dishes would take millions of Years to send a 100 PB Mind. A diffraction-limited laser with 100 m optics at both ends sends it 10 ly in under two days (calcs/late_game.py’s mind()).
  - Used: the Mind Link build, which sends the Will to our Mind at a hole, 2026-10-26.
- **[Artemis II’s laser link, O2O, 2026](https://space.com/astronomy/moon/live-from-the-moon-how-lasers-connected-us-all-to-nasas-artemis-2-astronauts-on-their-epic-lunar-trip)** · Press, with a [NASA design paper](https://ntrs.nasa.gov/citations/20230000346). Read through search summaries, 2026-11-07.
  - On the April 2026 flight, Orion sent up to 260 Mb/s from the Moon by laser, 20 Mb/s up, to ground stations in New Mexico, California and Canberra. Totals differ by source, 484 GB or about half a terabyte over 10 days. NASA says it beat expectations. Clouds still interrupt it.
  - Matters: laser links are now routine at the Moon, after DSOC showed them past it. Neither is the phase-locked kind an aimed link to the stars would need.
  - Used: the Mind Link build, as support. No number changes.
- **[Opatrný, Richterek and Bakala 2017, life under a black sun](https://arxiv.org/abs/1601.02897)** · Published, Am. J. Phys. 85, 14. The sky is the heat source and the hole the sink: an Earth at a non-spinning hole’s innermost orbit gets 200 MW. A dormant hole is a fine sink and a weak source.
- **[Lloyd 2000, ultimate limits to computation](https://arxiv.org/abs/quant-ph/9908043)** · Published, Nature 406, 1047. A black hole is the limit case of a computer, and “likely to prove extremely difficult or impossible” to use.
- **[Crane and Westmoreland 2009, black hole starships](https://arxiv.org/abs/0908.1803)** · Preprint. A made hole of a few Mt, attometres across, shining petawatts for years. Making one takes about 10⁹ t of gamma-ray laser.

- **[Tubín-Arenas et al. 2024, eROSITA upper limits](https://arxiv.org/abs/2401.17305)** and **[HEASARC, eRASS1 main catalog](https://heasarc.gsfc.nasa.gov/W3Browse/all/erass1main.html)** · Published, A&A, and a reference.
  - The first all-sky survey reaches about 5×10⁻¹⁴ erg/s/cm² in soft X-rays, 0.5 to 2 keV at half completeness. Its public catalog covers the western galactic half.
  - Matters: *ours,* a hole fed for power shows to it at 20 ly only above about 2×10¹⁹ W, if all its light fell in the band. With a tenth in the band, as Holos takes, about 2×10²⁰ W, corrected 2026-10-31. Earth’s 24 TW is about ten million times fainter. So a furnace at a Mind’s scale hides. A braking flame shows only close in (calcs/seed.py).
  - Used: a hole’s lead, “What it costs”, 2026-10-26.
- *Ours, from the seeded games:* no neighbor could reach a hole by Year 0, since none woke more than 97 Years before Earth. After it, the soonest could arrive about Year 136 in the middle game, against our soonest sentinel near Year 262. In 5 of 33 games two could reach the same hole by Year 200.

### Do minds gather there?

- **[Smart 2012, the transcension hypothesis](https://www.accelerating.org/articles/transcensionhypothesis.html)** · Published, Acta Astronautica 78, 55. Read from the author’s copy.
  - Minds grow denser and end at black holes, “a standard attractor for all higher intelligence”. Predicts radio civilizations going quiet, and X-ray binaries with Jupiter-mass holes, none found. No peer-reviewed rebuttal found.
  - Matters: the founding speculation. Hard to test.
- **[Vidal 2016, stellivores](https://zenodo.org/records/164853)** · Published, Acta Astronautica. From summaries: some accreting binaries might be living systems feeding on stars. Fringe.
- **[Inoue and Yokoo 2011](https://arxiv.org/abs/1112.5519)** · Published, JBIS 64, 58. A galactic club powered by a supermassive hole sends power by narrow beams that no one off-beam sees. Signs: maser-like light from a galaxy’s center, or mirrors as shadows on its disk.
- **[Hsiao et al. 2021, Dyson spheres around black holes](https://arxiv.org/abs/2106.15181)** · Published, MNRAS 506, 1723. Only a feeding hole is a big source, up to 10⁵ Suns. Its waste heat would show to GALEX-class surveys at 10 kpc. No search followed.
- **[Gajjar et al. 2021, Breakthrough Listen at the Galactic Center](https://arxiv.org/abs/2104.14148)** · Published, AJ. Nothing above 4×10¹⁸ W at 1 to 4 GHz among about 60 million stars.
- **[Wright 2018](https://arxiv.org/abs/1707.02175)** and **[Seto 2024](https://arxiv.org/abs/2404.00840)** · Published. The Galactic Center as a point any searcher picks. Seto uses the star S2 round Sgr A* as a shared clock.
- *Ours:* a black hole swallows heat that never glows back. Gaia BH1 takes about 3×10¹³ W at 300 K. Sgr A* takes 3×10²² W at 77 K, more than Garrett’s haloes. *Corrected 2026-10-31:* a mind dumping heat into a hole still shows a cold glow, since most of its light escapes. See Gates, Hadar and Lupsasca below. Before: “shows no cold glow”.
- **[Gates, Hadar and Lupsasca 2021, photon emission from circular equatorial Kerr orbiters](https://arxiv.org/abs/2010.07330)** · Published, Phys. Rev. D 103, 044050. Abstract read 2026-10-31. For a glowing body on the innermost stable orbit of a hole near top spin, the share of its light that escapes tends to about 54.65%.
  - Matters: a hole hides at most about 45% of a mind’s heat, even in the best case. Without spin less: a radiator at rest at 6 hole radii loses about 15% into the hole, this project’s arithmetic.
  - Used: audit 2.3. A refuge in a hole’s shadow hides by staying small, not by its heat falling in.
- Verdict: not contradicted. Gathering at the Galactic Center is improbable and open, 27,000 ly away. At nearby stellar holes it is improbable on energy: they are dormant and weak.
- **Rechecked 2026-10-30, data only, the Galactic Center:**
  - **[Gowanlock, Patton and McConnell 2011](https://arxiv.org/abs/1107.1286)** · Published, Astrobiology. Monte Carlo of the Galaxy: most planets that could have held complex life lie toward the inner Galaxy, despite more supernovae. Critics questioned its assumptions.
  - **[Balbi and Tombesi 2017](https://www.nature.com/articles/s41598-017-16110-0)** · Published, Scientific Reports. Sgr A*’s active phase could strip Earth-like atmospheres within about 1 kpc of the center. [Wisłocka et al. 2019](https://arxiv.org/pdf/1902.07950.pdf) find up to several Earth atmospheres lost in the bulge.
  - **[Di Stefano and Ray 2016](https://arxiv.org/abs/1601.03455)** · Published, ApJ 827. Dense, stable star clusters ease travel and talk: the nearest star about 20 times closer. Theory, no evidence.
  - **[Gajjar et al. 2021](https://arxiv.org/pdf/2104.14148v1)** · Published, AJ. No narrowband transmitter toward the center above 1.9×10¹⁷ W, 1 to 8 GHz, in about 18 hours. **[Brzycki et al. 2024](https://doaj.org/article/d72625e6c34d49b9a01d904e9eb48993)** · Published, AJ 168, 284. A C-band search of the center and plane for scintillated signals.
  - **[GRAVITY 2022](https://arxiv.org/pdf/2112.07478) and [2024](https://www.aanda.org/2024-highlights/3031)** · Published, A&A. Any extended mass inside S2’s orbit is under about 3,000, then 1,200, Suns.
  - **[Sgr A* review, 2022](https://arxiv.org/pdf/2211.07008)** and **[2013](https://arxiv.org/pdf/1306.0900)** · Published. About 10³⁶ erg/s, near 10⁻⁹ of its Eddington limit, feeding on about 10⁻⁸ Suns a year.
  - Verdict changed: open, not improbable. No data favors or disfavors minds there. Life likely starts outside the inner kiloparsec, so any there came later. The searches are hours long and radio only.

## Travel, sails and lenses

- **[Caltech, January 2025](https://www.caltech.edu/about/news/the-pressure-to-explore-caltech-researchers-take-first-experimental-steps-toward-lightsails-that-could-reach-distant-star-systems)** · Published, lab result.
  - First measurement of radiation pressure on a tethered microscopic sail.
  - Used: v1 research baseline, sails.
- **[Shen and Li, June 2026](https://arxiv.org/abs/2606.04052)** · Preprint.
  - Sail thrust efficiency drops at relativistic speeds, but net acceleration stays positive.
  - Used: v1 star laser, near-light sails.
- **[Heller and Hippke 2017](https://arxiv.org/abs/1701.08803)** · Published, ApJL.
  - A sail can brake on starlight and gravity at a bright star: about 4.6% of light speed to park at Proxima via Alpha Centauri A and B.
  - Read again 2026-10-14. The probe is 86 grams: a 10 g payload on a sail 316 m across, as thin as graphene. It passes 5 star widths from the star.
  - The Sun alone can launch or catch such a sail at up to about 11,500 km/s, 3.8% of light speed. So a sail braking into Sol takes about 115 Years from Alpha Centauri.
  - Why it matters: a probe can be tiny and stop with no rocket, but only slowly.
  - Used: v1 starlight sail, catalog. Why small dark probes were set aside, 2026-10-14: too slow to arrive in play.
- **[Gros 2017, magnetic sails](https://arxiv.org/abs/1707.02801)** · Published, Journal of Physics Communications.
  - A superconducting loop, about 50 km across, brakes on interstellar protons. The gas is so thin that a fast stop at Proxima needs about a thousand tonnes. A 1.5 t craft stops only from slow speeds, over about 10,000 years.
  - Earlier drag estimates by Zubrin and Andrews were about three times too hopeful, by Freeland’s check.
  - Read in [ar5iv](https://ar5iv.labs.arxiv.org/html/1707.02801), 2026-10-14. The Proxima case: a 1,500 t craft, about half of it sail, a loop 1,600 km across at about 420 kA. It stops from a tenth of light speed in 0.37 ly and about 19 years, at 0.1 protons per cubic cm. The trip takes about 58 years. The star’s wind or light finishes the last 100 km/s.
  - A research agent’s reading of the full paper: a 100-year trip needs 400 t and a 430 km loop, and the loop must grow as the gas thins.
  - Why it matters: a magnetic sail can’t stop a small, fast probe. A big ship stops in about 19 years, with no fuel.
  - Used: the open question on neighbor probes, 2026-10-14. Since 2026-10-30, why a watcher is allowed, in [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md). How a colony ship brakes, 2026-10-14: `calcs/seed.py` BRAKE, 15 Years over the cruise.
- **[Hoang et al. 2017](https://arxiv.org/abs/1608.05284)** · Published, ApJ.
  - At a fifth of light speed, gas and dust erode a gram probe’s front by about half a millimetre. A shield about 1 mm thick of graphite, strong and slow to melt, protects it. Lubin’s group coats the edge with beryllium instead, by a secondhand quote.
  - Why it matters: what a small probe’s front is made of. Impact energy falls with the square of speed, so a braking sail at 4% of light speed takes about a twenty-fifth of it.
  - Used: the open question on neighbor probes, 2026-10-14.
  - Read again 2026-11-13, abstract through a search summary: dust wears about 0.5 mm off the front at a fifth of light speed for each 3 × 10¹⁷ hydrogen a cm² swept, and gas only scars it, about 0.1 mm of quartz over the 2 × 10¹⁸ a cm² toward Alpha Centauri, less of graphite. So the wear grows with the road: about 0.8 mm a light-year in the gas they take, where this project’s own dust model (Crawford 2011, a third for Ulysses) gives 0.5 mm of graphite. The half millimetre above is for one column, not the whole trip.
  - Used: how far a sail goes, 2026-11-13, `calcs/speeds.py` SAIL_REACH. A 3.6 g sail (Parkin 2018) flies its chip edge on, 0.2 cm² of front, a sample, with a shield of a tenth of its mass, as every craft. Dust wears through it 16 ly out. A sail needs no shield against gas, by Hoang’s finding. So sails reach the stars within 16 ly, and never a warm glow.
- **[Atwater et al. 2018, Nature Materials 17, 861](https://experts.umn.edu/en/publications/materials-challenges-for-the-starshot-lightsail/)** · Published.
  - A laser sail at a fifth of light speed needs materials with extreme properties. Later designs layer molybdenum disulfide, an atom-thin reflector, between films of silicon nitride that shed heat ([arXiv 2106.03558](https://arxiv.org/pdf/2106.03558)). Only the abstract and summaries were read.
  - Why it matters: a laser sail reflects one color. A sail braking on a star must reflect its whole spectrum, a harder material problem.
  - Used: the open question on neighbor probes, 2026-10-14.
- **[Gillon 2014, the Sun’s focal regions](https://arxiv.org/abs/1309.7586)** · Published, Acta Astronautica.
  - Probes from nearby stars could link home at low power through stellar gravitational lenses. So look for relays beyond 550 AU from the Sun, on the line opposite each of the nearest stars. A 2021 follow-up picks Wolf 359 as the best target ([arXiv 2111.05334](https://arxiv.org/pdf/2111.05334)).
  - Critics: a builder could hide it, and a focal link would leak too little to see.
  - Why it matters: it names where a hidden watcher’s relay would sit.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Kerby and Wright 2021](https://arxiv.org/abs/2109.08657v2)** · Published, AJ 162, 252.
  - A relay at a star’s gravitational focus gains about 120 dB. Drift from the star’s wobble is metres a second a year, fixable over centuries. The Sun and Barnard’s Star make good hosts. Alpha Centauri and Sirius do not, by press accounts, since companions disturb them.
  - Why it matters: relays are engineering, not new physics.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Benford 2019, “Looking for Lurkers”](https://arxiv.org/pdf/1903.09582)** · Preprint, later in AJ by one account.
  - Earth’s co-orbital asteroids, such as 2016 HO3, offer a hidden probe material, a stable anchor and cover. None has been searched by SETI or planetary radar. A critic notes these orbits are not stable over a thousand years.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Freitas and Valdes 1980](https://rfreitas.com/Astro/SearchIcarus1980.htm)** · Published, Icarus 42, 442.
  - A photographic search of the Earth-Moon L4 and L5 regions in 1979 found nothing, to about 14th magnitude. A 1983 follow-up added the other Lagrange points and found nothing.
  - Why it matters: the only real searches for probes near Earth reached only large, bright objects.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Freitas 1980, a self-reproducing probe](https://www.rfreitas.com/Astro/ReproJBISJuly1980.htm)** · Published, JBIS 33, 251.
  - REPRO, by summaries: fusion powered, mining Jupiter for helium-3, half its payload a seed that builds a new probe every 500 years. About 10 billion kg. It credits Bracewell with the first serious proposal for material probes.
  - Why it matters: copying probes break no law. Their mass and pace are the limit.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Forward 1984, roundtrip laser sails](https://www.centauri-dreams.org/2005/05/18/fine-tuning-the-interstellar-lightsail/)** · Published, Journal of Spacecraft and Rockets 21, 187. Read through summaries only.
  - A sail in three parts. At the target the outer ring detaches and reflects the home laser back onto the inner sail, which brakes.
  - Why it matters: fast, able to stop, no rocket. But the sender’s laser shines on the target for years, so the target sees it.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **[Frisbee 2003, antimatter rockets](https://ntrs.nasa.gov/citations/20060043411)** · Conference paper, AIAA. Numbers through Centauri Dreams only.
  - A 40 ly mission in 100 years needs a multi-stage craft of millions of tonnes, radiators thousands of km long, and antimatter made at efficiencies near a billionth.
  - Why it matters: allowed by physics, absurd in cost. Its gamma rays make it bright.
  - Used: not yet. Set aside 2026-10-14 with hidden probes, to keep the game simple.
- **Bussard’s interstellar ramjet** · Fishback 1969, through [Centauri Dreams](https://www.centauri-dreams.org/2020/04/03/the-interstellar-ramjet-at-60/).
  - Scooped interstellar gas gives only about 1 N of thrust a square kilometre of intake, before drag. Drag may exceed thrust. No definitive paper was found.
  - Used: set aside for neighbor probes, 2026-10-14.
- **Starwisp** · Forward 1985, corrected by Landis, through [Centauri Dreams](https://www.centauri-dreams.org/2008/10/21/remembering-starwisp/).
  - A wire-mesh sail pushed by microwaves. Wires that thin absorb microwaves instead of reflecting them, and burn. The idea of a microwave sail stands. That design does not.
  - Used: set aside for neighbor probes, 2026-10-14.
- **[Haqq-Misra and Kopparapu 2012](https://arxiv.org/abs/1111.1212)** · Published, Acta Astronautica.
  - Searches of the Solar System are too incomplete to rule out alien probes. Few could find one 1 to 10 m across, by press accounts of the paper ([Universe Today](https://www.universetoday.com/90789/alien-artifacts-may-be-here-just-hard-to-find)). Only the abstract was read.
  - Why it matters: v1 reasoned that ancient probes must be rare, since none has been found at Sol. That holds only for large ones.
  - Used: the open question on neighbor probes, 2026-10-14.
- **[Hippke 2017, the Sun’s lens](https://arxiv.org/abs/1706.05570)** · Published, Acta Astronautica.
  - The solar corona defocuses the Sun’s gravitational lens below about 120 GHz, so the lens cannot hear a world’s low-frequency hum.
  - Used: v1 “The Sun’s lens cannot be assumed to amplify the low-frequency hum”, catalog.
- **Solar gravitational lens mission** · Study ([NASA concept](https://www.nasa.gov/general/direct-multipixel-imaging-and-spectroscopy-of-an-exoplanet-with-a-solar-gravitational-lens-mission/), [geometry and travel](https://science.nasa.gov/universe/exoplanets/want-to-see-the-surface-of-another-earth-use-our-sun/)).
  - The focal line starts beyond about 550 AU for a Sun-like star. Turyshev and colleagues.
  - Used: v1 catalog.
  - **[Turyshev et al. 2020, NIAC Phase III](https://arxiv.org/abs/2002.11871)**, with [NASA’s page](https://www.nasa.gov/general/direct-multipixel-imaging-and-spectroscopy-of-an-exoplanet-with-a-solar-gravitational-lens-mission/), read 2026-10-14.
    - The strong region of the lens lies beyond 547.6 AU. A probe with a 1 m telescope images an exoplanet at 30 pc.
    - NASA’s page: an exo-Earth at 30 pc at about 25 km a pixel in 6 months of integration. The abstract says 10 km. A perihelion speed of about 150 km/s.
    - Small sailcraft fly together and can watch several planets of one system at once.
    - From a search summary, not read: a 2022 paper finds even a 40 cm telescope enough, with weeks to months of looking.
    - Matters: short of going there, a lens is the one way to see a suspected world’s surface within a few decades. One craft serves one star.
    - **[Turyshev 2026, propulsion trades for a 2035 to 2040 SGL mission](https://arxiv.org/abs/2602.04198)** · Preprint, v3 May 18, 2026. Abstract read 2026-11-07.
      - Useful science starts at 650 to 900 AU. 650 AU in 20 years needs about 154 km/s. An ideal sail needs 2.3 g/m² for 155 km/s. Nuclear electric propulsion takes 27 to 33 years unless it gets below 3 kg/kWe. It favors sail first.
      - Matters: our 548 AU at 150 km/s in 17 Years starts at the lens’s edge. Turyshev puts useful science farther out, about 20 Years or more at the same speed. See To check.
      - Also [Turyshev, arXiv 2606.18300](https://arxiv.org/abs/2606.18300), on targets other than exoplanets. Search summary only.
    - This project’s arithmetic: 548 AU at 150 km/s is 17 Years. A pixel scales with distance, so about 13 km at 49 ly. The dive toward the Sun before that is not timed.
    - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), a suspicion opens the whole kit. `calcs/signs.py closer`, and the third mock’s lens to Gliese 1021.
    - Used: game/lib/game/reach.ts, the locked way “A lens at the Sun’s focus” on each destination, 2026-10-19.
    - Used: the Solar Lens build and each lens sent from a destination, 2026-10-26. Since 2026-10-29, a lens pushed by a beam flies faster: see [Mercury, the swarm and its beam](#mercury-the-swarm-and-its-beam-2026-10-29).
- **[Eubanks et al. 2026, science from the in situ exploration of the Proxima system](https://arxiv.org/abs/2604.20182)** · Preprint, April 2026, still v1 on 2026-11-07. Read in the arXiv HTML, 2026-10-14.
  - A swarm of 3.6 g laser-sail probes at 0.2c. About 1,000 launched over a 6-day boost, about 300 left to talk to Earth.
  - Each probe is a 4 m disk with 169 annular 200 mm apertures, phased to give “sub-arc-second resolutions at optical wavelengths”. The search summary put it at about 0.4 arcseconds.
  - “With 300 probes, the total ephemeris error needs to be 100,000 km so that at least one probe passes within a diameter of the target planet.” At the closest distance, one resolution element is about 20 m.
  - “Imagery during a near-relativistic flyby will be very difficult.” The close pass lasts under a minute, and images are stacked from many short exposures. Not all the raw data can ever be sent home.
  - Matters: a real figure for what a flyby sees, 20 m at best and about 200 m at a miss of 100,000 km.
  - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), a picture shows everything larger than a pixel. `calcs/signs.py pictures`, and the third mock’s dispatch.
- **[NASA Deep Space Optical Communications](https://www.nasa.gov/missions/tech-demonstration/deep-space-optical-communications-dsoc/)** · Demonstrated.
  - Laser links across deep space, with precise pointing and data rates that fall with distance.
  - Used: v1 tight beam, laser links.
- **Classic propulsion studies** · Study. Links found by an agent, 2026-10-13.
  - Breakthrough Starshot, gram-scale beamed sails: [Lubin 2016](https://arxiv.org/abs/1604.01356), JBIS 69, 40, and [Parkin 2018](https://arxiv.org/abs/1805.01306), Acta Astronautica 152, 370.
    - Abstracts read by me, 2026-10-13. Parkin: the aim is “a first launch to Alpha Centauri within the next generation”. The cost-optimal design for a fifth of light speed is a 4.1 m sail pushed for 9 minutes, with 8.0 billion dollars of ground beam director and 6 million dollars of energy a sail. That assumes lasers at a cent a watt.
    - Parkin’s full text, read in the arXiv HTML 2026-10-14: 200 GW of laser at 1.06 microns, a filled array 2.7 km across, 480 s of beam a sail. The sail starts 60,000 km up, reflects 70% and absorbs about a hundred-millionth.
    - Matters: the light that misses or passes the sail goes on toward the target. This project’s arithmetic: as the beam stops, it lights a spot 0.04 AU across at Proxima, 770 times the Sun’s light there within that same nanometre of the spectrum. Past the target the cone is under 5 arcseconds wide, and no star within 50 ly is expected in it.
    - Corrected 2026-11-07, read again by an agent: by the end of the boost, at 0.13 AU, Parkin has under 20% of the beam reaching the sail, so about 85% goes on, not the 30% the sail passes. The ratio to the Sun holds at any distance, since both fall as the square. A fifth-of-the-sky watch like PANOSETI’s, at night in clear sky, catches one launch about 7% of the time, and a swarm over days almost surely. Lubin’s own [2016 paper on directed energy and SETI](https://arxiv.org/abs/1604.02108) says such beams can be seen across the galaxy along their line, and side lobes and scatter far more weakly.
    - Used: a sail launch’s price is being seen by its target, 2026-11-07 (m:235).
  - Starshot rechecked 2026-11-07: still stalled for Phase 2 funding, no official statement. Benford’s March 2026 [Centauri Dreams series](https://www.centauri-dreams.org/2026/03/10/starshot-is-a-success-part-ii/) argues it is alive. Blog, search summary.
  - **[Campbell, Atwater, Bargatin, Jariwala et al. 2026, corrugated nanolaminate light sails](https://authors.library.caltech.edu/records/w0qhr-5be48)** · Published, Nature Communications 17, 6874, July 22, 2026, [doi 10.1038/s41467-026-73414-4](https://doi.org/10.1038/s41467-026-73414-4). Caltech record read 2026-11-07. Funded by Breakthrough.
    - Alumina and molybdenum disulfide sails under 1 g/m², over 50% broadband reflectivity, under 4% absorption.
    - Penn’s write-up claims 1 g to 0.2c in about 7 minutes on 100 GW. Press, not the paper.
    - Matters: the first lab sail near the areal mass a Starshot sail needs. Broadband reflection also bears on a sail that brakes on starlight.
    - Used: not yet.
    - Used: v2 [How Earth learns](HOLOS_GAME_CONCEPT.md#how-earth-learns), who sees a laser launch. `calcs/early_game.py` launch_glare(), and the third mock’s sails.
    - A precursor at a hundredth of light speed: 517 million dollars. Lubin: wafer craft could pass a quarter of light speed.
    - Read 2026-10-19: [Scoles, Scientific American, October 2025](https://www.scientificamerican.com/article/the-quiet-demise-of-breakthrough-starshot-a-billionaires-interstellar/). Worden, its director, wrote “We have put the program on hold”. Lubin puts the spend at about 4.5 million dollars over some 30 contracts, of the 100 million pledged in 2016. No date is given for the hold.
    - From a search summary, not read: a [Centauri Dreams post of March 2026](https://www.centauri-dreams.org/2026/03/03/starshot-is-a-success-part-i/) says it paused in 2024 to restructure, and its first phase found no show-stopper.
    - Matters: the builders’ own aim is a generation, not v1’s 60 Years.
    - Used: v2 [Build times](HOLOS_GAME_CONCEPT.md#build-times), the laser sail array at 25 Years. Turning “a generation” into 25 is this project’s.
  - Project Daedalus, fusion rockets: the British Interplanetary Society’s 1978 final report ([reprint](https://www.bis-space.com/shop/product/project-daedalus-demonstrating-the-engineering-feasibility-of-interstellar-travel/)). Project Icarus: [Long et al. 2010](https://arxiv.org/abs/1005.3833).
    - Read 2026-11-07 through [Wikipedia](https://en.wikipedia.org/wiki/Project_Daedalus), the report itself not readable: 54,000 t at departure, 450 t of payload, 50,000 t of deuterium and helium-3 pellets, two stages burning 2.05 and 1.76 years at exhaust speeds of 10,600 and 9,210 km/s, 0.12 of light speed, 190 m long. Two 5 m telescopes, two 20 m dishes, 18 sub-probes.
    - This project’s arithmetic, `calcs/craft.py`: with Firefly’s heavier deuterium engine, 2,050 t for 600 kN, an eighth of light speed needs the engine to outweigh the probe unless it burns 30 Years, 54 kt. A 150 t probe to a tenth of light speed on a 20-Year burn takes about 6.1 kt of deuterium and a 400 t engine. A 1,000 t sentinel takes about 41 kt and a 2,600 t engine. Braking on fuel too would need a mass ratio of about 148 before any engine, so a sentinel brakes on a magnetic sail, as [Gros 2017](https://arxiv.org/abs/1707.02801) has a 1,500 t craft stop from a tenth of light speed in about 19 years.
    - The same engine, counted for the burn that ends a stop, 2026-11-12. No new source: this is the entry above, applied to the last tenth of a craft’s speed. `calcs/speeds.py` `finish_engine`: 3.4 kg of engine a newton, a burn of 2 Years from a tenth of light speed, so the engine is 18% of the craft it stops and the craft weighs 1.57 times what it lands. A sentinel’s fuel is 64 kt, not 52. A seed ship thrown by a beam may carry this engine: Proxima in 51 Years. No published design pairs a laser push with a magnetic sail and a finishing engine, so the pairing is ours, by logic.
    - Used: flyby probes at a tenth of light speed on 6.1 kt of deuterium, and sentinels on 41 kt braking on a sail, each drawn from the Deuterium Works’ 8 kt a Year in the order sent, 2026-11-07 (m:235). The flyby probe had flown at an eighth, as Daedalus, for free.
  - Magnetic sail: [Zubrin and Andrews 1991](https://doi.org/10.2514/3.26230), J. Spacecraft and Rockets 28, 197, and [Zubrin and Martin 2000](http://www.niac.usra.edu/files/studies/final_report/320Zubrin.pdf), a NASA study.
  - Corrected 2026-10-13: this log said a magnetic sail brakes at about 20 years per light-year. No paper found says so. Braking takes from under a year to centuries, by speed, sail size and mass: 95% of light speed to 4% in about 320 days with a 100 km sail (Zubrin 2000), or 5% of light speed to rest in 40 to 300 years ([Perakis and Hein 2016](https://arxiv.org/abs/1603.03015)).
  - Used: v1 probe kinds in the catalog.

## Industry and big works

- **[Advanced Automation for Space Missions, NASA 1980](https://en.wikisource.org/wiki/Advanced_Automation_for_Space_Missions)** · Study, NASA CP-2255, Freitas and Gilbreath, editors.
  - A self-replicating, growing lunar factory, assumed to copy itself in about a year.
  - Used: v1 “Industry compounds once it can copy itself”, self-replicating factory.
- **Classic space-industry studies** · Study. Links found by an agent, 2026-10-13.
  - Lunar mass driver: [O’Neill 1974](https://doi.org/10.1063/1.3128863), Physics Today 27, 32, and [O’Neill and Kolm 1980](https://doi.org/10.1016/0094-5765(80)90002-8), Acta Astronautica 7, 1229.
  - The Stanford torus: [NASA SP-413, Space Settlements: A Design Study](https://ntrs.nasa.gov/citations/19770014162), from a 1975 summer study, published 1977.
  - Star lifting: Criswell 1985, in Interstellar Migration and the Human Experience, University of California Press ([Internet Archive lending copy](https://archive.org/details/interstellarmigr0000unse_h4h6), ISBN 0520053494, checked 2026-10-16). No free text found.
  - Used: v1 catalog (mass driver, habitat ring, star lifting).
- **Do matter and energy limit a growing civilization, checked 2026-10-22.** For whether builds should spend matter and energy as well as compute.
  - **[Balbi and Lingam 2024](https://arxiv.org/abs/2409.06737)** · Preprint, published in Astrobiology 2025. Abstract read on arXiv, and parts of the text in its HTML through a fetch.
    - Waste heat follows from any use of energy. At 1% more energy a year, a planet like Earth could lose its liquid water within about 1,000 years, from starlight or its own sources alike.
    - The text puts the view that galaxy-wide growth fails on resources or energy with von Hoerner 1975, Newman and Sagan 1981, and Mullan and Haqq-Misra 2019, none read.
  - **[Armstrong and Sandberg 2013](https://www.practicalethics.ox.ac.uk/node/174891)** · Published, Acta Astronautica 89, 1. From search summaries, not read: a civilization that can build a Dyson swarm can launch probes to millions of galaxies with modest energy and matter. The first step takes Mercury apart for the swarm.
  - From general knowledge, the text not read: [Dyson 1960](https://doi.org/10.1126/science.131.3414.1667), Science 131, 1667. A growing civilization comes to use all its star’s light, and takes planets apart for the matter, so its waste heat shows in the infrared. The exact sentence on matter and energy was not found in any source we could read.
  - From general knowledge: Kardashev 1964 ranks civilizations by the energy they use. Stross’s Accelerando, 2005, takes the inner planets apart for computers round the Sun.
  - This project’s arithmetic: a 1,500 t seed ship at a tenth of light speed moves with about 6.7 × 10²⁰ J, about a Year of Earth’s energy at 24 TW. Starshot’s 200 GW is 0.8% of that grid, for minutes a launch. Corrected 2026-11-07 from 100 GW, Parkin’s full text.
  - Matters: real and hard science fiction agree that energy and matter set the ceilings, and compute itself runs on both. The game already caps compute at the grid, paces megatonne works by rock, and in calcs/early_game.py paces seed ships by their 40,000 t of deuterium. The 12 builds open at Year 0 are small enough that compute is the cost that bites.

## Outposts and colonies

Gathered 2026-10-14 for the round on Earth’s outposts and colonies.

- **[Metzger et al. 2013, bootstrapping space industry](https://arxiv.org/abs/1612.03238)** · Published, Journal of Aerospace Engineering.
  - About 12 tonnes landed on the Moon over about 20 years could bootstrap a lunar industry. It ends with 156 t of assets and 60 robots, or 40,000 t and 100,000 robots if 41 t are launched. Teleoperated first, then autonomous. Further analysis needed, the authors say.
  - Why it matters: a machine colony starts from tonnes, not megatonnes.
  - Used: the colonies round, 2026-10-14.
- **[Salotti 2020, minimum settlers](https://www.sciencealert.com/this-is-the-bare-minimum-number-of-people-you-d-need-to-colonise-mars)** · Published, Scientific Reports. Read through press accounts.
  - About 110 people could keep a Mars settlement going, by a model that counts the work of living there. The number depends on how work is shared.
  - Why it matters: the smallest real colony of people.
  - Used: the colonies round, 2026-10-14.
- **The Stanford torus, NASA SP-413** · Study, 1975. Through [NSS](https://nss.org/stanford-torus-space-settlement/) and [Vice](https://www.vice.com/en/article/the-first-cities-in-space-0000701-v22n8).
  - A ring 1.8 km across, spinning once a minute for Earth’s gravity, for 10,000 people. About 10 million tons, shielded with lunar material.
  - Why it matters: people in space cost megatonnes, the scale of the game’s Moon road.
  - Used: the colonies round, 2026-10-14.
- **[Project Hyperion results, i4is 2025](https://i4is.org/project-hyperion-winners-announced/)** · Design competition.
  - The winner, Chrysalis: 58 km long, 2.4 billion tonnes. By press accounts, 2,400 people on a trip of about 400 years to Alpha Centauri.
  - Why it matters: a ship of people to another star costs billions of tonnes and centuries.
  - Used: the colonies round, 2026-10-14.
- **[Hein et al. 2012, world ships](https://bis-space.com/shop/?p=9401)** · Published, JBIS 65, 119. Abstract only.
  - Over 100,000 people keep knowledge alive on board. Reliability needs automatic repair. A world ship needs a space-colony civilization behind it first.
  - Used: the colonies round, 2026-10-14.
- **[Crowl, Hunt and Hein 2012, embryo colonies](https://bis-space.com/shop/?p=9471)** · Published, JBIS 65, 283. Abstract only.
  - A colony founded from frozen embryos needs much less speed and mass. Frozen adults would suffer cosmic rays on a long trip. Artificial wombs don’t exist yet.
  - Used: the colonies round, 2026-10-14.

- **[Hart 1975, and Newman and Sagan 1981](https://ar5iv.labs.arxiv.org/html/1902.04450)** · Published, QJRAS 16, 128, and Icarus 46, 293. Read through the review in Carroll-Nellenback et al. 2019.
  - Hart: a spacefaring species fills the galaxy in a few million years, short beside its age, so none exists. Tipler 1980 agreed.
  - Newman and Sagan: with slow population growth the wave crawls, and filling the galaxy takes about as long as its age, or longer.
  - Used: the spread round, 2026-10-14.
- **[Carroll-Nellenback et al. 2019, the Aurora effect](https://arxiv.org/abs/1902.04450v1)** · Published, AJ 158, 117.
  - With conservative ship speeds and launch rates, settlement fills the galaxy well within its age. Stars’ own motions speed the front. Settlements that fail, or end, can leave the galaxy partly filled in a steady state.
  - Why it matters: an empty neighborhood is possible without a ban, if settling often fails or settlements end.
  - Used: the spread round, 2026-10-14. Since 2026-10-30, the quiet-sky argument in [HOLOS_MODELING_ALIENS.md](HOLOS_MODELING_ALIENS.md): Earth unsettled limits unbroken, hungry settlement, not quiet spreading, and doesn’t limit how many quiet minds exist.
- **[Landis 1998, percolation](https://bis-space.com/shop/?p=13987)** · Published, JBIS 51, 163. Abstract and summaries only.
  - Each colony spreads with some chance P, else stays. Below a critical P, spreading stops, ringed by colonies that chose to stay. Above it, it spans the galaxy but leaves empty pockets. His example used P of a third.
  - Why it matters: a choice made by each settlement, not each species, can leave Earth in a quiet pocket.
  - Used: the spread round, 2026-10-14.
  - Used since 2026-10-30: young minds’ spreading in calcs/minds.py, with each colony inheriting its parent’s chance, and no cap on reach. Its tipping point, 0.31 on a cubic grid, matches this project’s run.
- **[Cartin 2014, quantifying the Fermi paradox locally](https://arxiv.org/abs/1404.0204)** · Published, JBIS 67, 119. Abstract read 2026-10-30. Percolation on the real stars within 40 parsecs, each with a maximum travel distance. Many systems can be settled without colonists reaching Sol.
  - Used: the method behind the spreading model.
- **[Cartin 2015, upper limits on civilizations nearby](https://arxiv.org/abs/1501.05904)** · Published, International Journal of Astrobiology. Abstract read 2026-10-30. Sol never visited bounds how often civilizations arise, at about 1 in 1,000 habitable worlds if colonizing is likely and far-reaching, and barely at all if not.
  - Used: Earth unsettled as the filter on hungry spreading, 2026-10-30. Quiet seeds and beamed minds aren’t limited by it.
- **[Galera, Galanti and Kinouchi 2018, invasion percolation](https://iag.usp.br/eventos/invasion-percolation-solves-fermi-paradox-challenges-seti-programs)** · Published, International Journal of Astrobiology 18, 316. Found by search 2026-10-30, not read. Invasion percolation leaves large empty regions, and argues SETI at nearby stars is misdirected.
- **Spreading with inheritance, this project’s model, 2026-10-30.** A family tree per mind: a settlement spreads with its chance, settles its 6 nearest stars plus one drifting into 10 ly every 11,000 years while active, and passes its chance on with a change of e^N(0, 0.3). If a mind’s chance runs from 1 in 1,000 to certain, 10 to 15% of minds fill the Galaxy, so 200,000 minds always reach Earth, and even 20 do 92% of the time. Staying local needs a chance under about 0.16, 0.03 and 0.003 for active lives of 1,000, 20,000 and a million years, the last two with inheritance.
  - Rerun 2026-10-31 for 125 million minds, solved exactly in calcs/spread_limit.py, which reproduces the numbers above: 0.16, 0.012 and 0.001.
  - Used: young minds’ spread chance, drawn from 1 in 1,000 to 1 in 84. It was 1 in 30 for 200,000 minds.

- **[Suazo et al. 2024, Project Hephaistos II](https://arxiv.org/pdf/2405.02927)** · Published, MNRAS 531, 695.
  - About five million stars screened in Gaia, 2MASS and WISE for the warm glow of partial Dyson spheres. Seven candidates, all M dwarfs, with infrared excess hard to explain. More study needed, such as checking for young dust disks.
  - Why it matters: waste heat from works around a star is searchable, and nothing confirmed has turned up.
  - Used: what Earth can see of a colony, 2026-10-14.
- **[Upper limits on Dyson spheres within 100 pc, 2022](https://arxiv.org/pdf/2201.11123v1)** · Preprint, through [Centauri Dreams](https://www.centauri-dreams.org/2022/01/20/the-dyson-sphere-search/). Published, checked 2026-12-01 on arXiv’s record: MNRAS, [doi 10.1093/mnras/stac280](https://doi.org/10.1093/mnras/stac280).
  - From Gaia DR2 and AllWISE: under about 2 in 100,000 stars within 100 pc could host a 300 K Dyson sphere 90% complete. Limits are weaker for less complete ones.
  - Why it matters: only very large works are ruled out near Sol. A young colony’s heat is far below any limit.
  - Used: what Earth can see of a colony, 2026-10-14.

- **Zubrin 1995, starship signatures** · Published, ASP Conference Series 74, and JBIS 49, 297. Read through [Centauri Dreams](https://www.centauri-dreams.org/2012/08/20/to-detect-a-starship/) and [its sequel](https://www.centauri-dreams.org/2012/08/21/seti-starship-radiation-signatures/).
  - A fusion rocket’s X-rays are detectable within about a light-year, and fade into noise by 10. His standard ship weighs a million tonnes.
  - An antimatter photon rocket, its light focused within 30 degrees, shows to about 300 ly for Hubble, but only along its exhaust.
  - A ship braking on a magnetic sail from a tenth of light speed radiates near 12 kHz. A 6 km antenna in space hears a million-tonne ship at 400 ly, a 10,000-tonne one at 40.
  - Why it matters: Earth almost never sees a neighbor’s ship. It corrected the probe rule: a braking flame shows only close in.
  - Used: what Earth can see of a colony, and the probe rule, 2026-10-14.
  - The sequel post also gives a 30 km antenna hearing a 10,000-tonne ship at 200 ly. The 12 kHz assumes 1 ion per cubic cm, ten times the gas near Sol. A reader’s comment there notes the solar wind’s cutoff near Earth, about 24 kHz.
  - Corrected 2026-10-14: these ranges leave out the gas’s absorption, as far as the accounts read show. At these frequencies the gas around Sol swallows the radio within a few thousand AU, by this project’s arithmetic below. The design had offered an antenna to hear sails braking, on Zubrin’s ranges.
  - Read in full the same day by a research agent, by OCR of the [ADS scan](https://articles.adsabs.harvard.edu/pdf/1995ASPC...74..487Z). His ship: a million tonnes at a tenth of light speed, exhaust at 8% of light speed, 0.005 g, 600 TW of jet. Its X-rays are assumed, not derived: 10% of the jet, 60 TW at 1 to 100 keV.
  - A source of 1 TW per keV at 1 ly gives 0.02 photons an hour on a square metre. This project checked that.
  - Corrected 2026-10-14: his “within one light-year” then multiplies by focusing a 1 m aperture to 1 cm. Focusing cuts background but adds no photons. So the range is not supported. The probe rule now uses the arithmetic in “Seeing a fusion drive” below.
- **[Perakis and Hein 2016, magnetic and electric sails](https://arxiv.org/abs/1603.03015)** · Published, Acta Astronautica. Read in [ar5iv](https://ar5iv.arxiv.org/html/1603.03015), 2026-10-14.
  - A magnetic sail alone brakes an 8,250 kg craft from 5% of light speed in about 39.7 years. That needed a loop 1,000 km in radius, which the authors call unrealistic. Their other cases keep it to 50 km.
  - Its drag fades as the craft slows, “asymptotically”, so the end of braking is slow. An electric sail helps there: 29 years together.
  - Their drag law, Eq. 1, goes as speed to the 4/3, by this project’s check of its units.
  - Why it matters: a sail brakes the fast part well, and the slow end poorly.
  - Used, then replaced the same day: BRAKE was first set from this small case, with a rocket finish. Gros 2017’s 1,500 t case replaced it.
- **[Redfield and Falcon 2008, electron densities](https://ar5iv.arxiv.org/html/0804.1802)** · Published, ApJ. Through a search summary.
  - The Local Interstellar Cloud holds about 0.12 ± 0.04 free electrons per cubic cm, from seven sight lines.
  - Used: the absorption arithmetic below, 2026-10-14.
- **[Redfield and Linsky 2008, the local clouds](https://arxiv.org/abs/0804.0161)** · Published, ApJ. Abstract read, and a search summary.
  - The Local Interstellar Cloud “may be the cloud that immediately surrounds” the Solar System. Its temperature is about 7,500 ± 1,300 K.
  - Used: the absorption arithmetic below, 2026-10-14.
- **Low-frequency opacity of the sky** · [FARSIDE study, 2019](https://arxiv.org/pdf/1911.08649), and [a sky model with absorption, 2021](https://arxiv.org/pdf/2104.03170). Through a search summary.
  - Warm ionized gas makes the whole sky opaque near 1 MHz over long paths. The galaxy’s radio spectrum turns over near 3 MHz. Absorption grows as density squared, and steeply as frequency falls.
  - Used: the absorption arithmetic below, 2026-10-14.
- **This project’s arithmetic: a sail’s radio in the gas, 2026-10-14.** Script kept out of the repo, a throwaway check.
  - Free-free absorption, Rybicki and Lightman eq. 5.19b with the classical Gaunt factor. At 12 kHz in Local Cloud gas, radio falls to about 37% every 2,000 AU at 0.12 electrons per cubic cm, or 5,000 AU at 0.07. The hot, thin Local Bubble barely absorbs it.
  - Where the sail’s field balances the gas’s push, electrons circle at about 6 times the gas’s own cutoff at 10% of light speed, whatever the density. Zubrin’s 12 kHz at 1 per cubic cm is 1.3 times it. Both sit where absorption is strong.
  - Sol sits in such gas, so every path out crosses some. A tenth of a parsec of it cuts the signal 50 to 40,000 times.
  - Used: Earth can’t hear a sail brake, 2026-10-14.
- **Where the infrared telescope stands, checked 2026-10-18** · Mixed. For the Build tab and its tour.
  - *L2.* Sun-Earth L2, 1.5 million km out on Earth’s night side, where Webb flies. Its sunshield blocks the Sun, Earth and Moon at once, so the telescope runs near 40 K (−233 °C) while the sunny side reaches about 110 °C ([ESA fact sheet](https://sci.esa.int/web/jwst/-/45759-fact-sheet), [JWST tracker](https://orbitalradar.com/jwst-tracker)). NASA gives 110 °C (383 K) as the modeled peak of the sunshield’s outermost layer, and about 85 °C (358 K) for the hot side overall ([NASA, Webb’s sunshield](https://science.nasa.gov/mission/webb/webbs-sunshield), [NASA, how Webb stays cold](https://science.nasa.gov/mission/webb/science-overview/science-explainers/how-does-webb-stay-cold), checked 2026-11-09 by search summary). Since 2026-11-09 the Infrared Telescope card names the outer layer, after a playtest read 110 °C as the whole side. Halo orbits round L2 span roughly 250,000 to 800,000 km ([Orbital Radar](https://api.orbitalradar.com/glossary/l2)). The map draws one 800,000 by 400,000 km, within that range, not Webb’s own.
  - *The Habitable Worlds Observatory.* NASA’s planned telescope to image at least 25 potentially habitable worlds and read oxygen and methane in their air, launching in the 2040s, likely to L2. NASA’s FY2027 request, April 3, 2026, asked $5 million for it, down from $150 million enacted for FY2026 ([Wikipedia](https://en.wikipedia.org/wiki/Habitable_Worlds_Observatory), [an HWO project paper, January 2026](https://www.arxiv.org/abs/2601.11803v1), through a search summary). Its 6 m aperture is from a secondary source only.
  - *Light time.* 1.5 million km is 5.0 light-seconds, this project’s arithmetic.
  - Matters: Earth’s first air-reading telescope stands where the real ones go, for the real reason: cold, behind one shade.
  - Used: game/lib/game/sites.ts, its place and story, and game/lib/drift.ts, the view out to L2, 2026-10-18.
- **Where the data center, launch complex and yard stand, checked 2026-10-18** · Mixed. For the Build tab and its tour.
  - *Hyperion.* Meta’s campus in rural Richland Parish, Louisiana: about 13.6 km², 11 data centers planned, projected to need 5 GW, a first 2 GW by 2030. Entergy is building three gas plants for it, 2.26 GW together ([IEEE Spectrum](https://spectrum.ieee.org/5gw-data-center)). The data center stands around it, and around campuses like it: the land and power are there.
  - *Stargate Abilene.* OpenAI’s first campus, begun in Q2 2024: eight buildings for 1.2 GW. An Oracle post implied about 200 MW ran as of April 22, 2026 ([Epoch AI](https://epoch.ai/publications/openai-stargate-where-the-us-sites-stand)). Dropped from the story 2026-10-18, as the 2040 line took its place.
  - *Kourou.* The Guiana Space Centre, 5.2° N. In May 2026 ESA and CNES set €1 billion over three years to refurbish it, for six new launchers and pads ([Advanced Television](https://www.advanced-television.com/2026/05/19/esa-cnes-puts-e1bn-into-kourou-launch-site/)). MaiaSpace means to fly Europe’s first reusable launcher from the old Soyuz pad ([MaiaSpace](https://www.maia-space.com/news/342/)).
  - *Earth’s push east.* This project’s arithmetic: the equator turns at 465 m/s, so Kourou gives 463 and Cape Canaveral, at 28.5°, 409.
  - *Low orbit.* The ISS flies about 414 to 424 km up at 51.6°, once round every 92.9 minutes ([In-The-Sky.org](https://in-the-sky.org/spacecraft.php?id=26400)). 51.6° is the lowest tilt Russia reaches from Baikonur without dropping stages on China, so every big launch site can reach it. Through a NASA answer quoted on a mailing list, not read at NASA.
  - *On the map.* Earth turns once a minute there, so the yard goes round in about 4 seconds, sped up as much as Earth’s turning.
  - Matters: each build stands where the real thing would, for the real reason: power, the equator, or an orbit everyone can reach.
  - Used: game/lib/game/sites.ts, their places and stories, and game/lib/drift.ts, the ring, the paths up from Kourou and the yard’s orbit, 2026-10-18.
- **Where ground solar stands, checked 2026-10-22** · Mixed. For the Build tab, Ground Solar’s places and story. Researched by an agent.
  - *Talatan.* Talatan Solar Park, Gonghe County, Qinghai, on the Tibetan plateau beside the Longyangxia Dam, 36.19° N, 100.54° E ([Wikipedia](https://en.wikipedia.org/wiki/Talatan_Solar_Park), read through a fetch). It covers 420 km², by the New York Times, 10 October 2025, as Wikipedia cites it. Wikipedia’s pages disagree on its size: 21 GW in March 2026 from a prefecture source, 16 GW in 2023, and 8.43 GW in a 2025 timeline ([List of photovoltaic power stations](https://en.wikipedia.org/wiki/List_of_photovoltaic_power_stations), first half read through a fetch). So the story leaves its capacity out. The 3,000 m altitude is uncited there.
  - *Khavda.* Khavda Renewable Energy Park, Gujarat, 24.117° N, 69.350° E, on salt desert by Pakistan. 30 GW of solar and wind are planned by 2029, and 9.4 GW ran as of April 2026 ([Wikipedia](https://en.wikipedia.org/wiki/Khavda_Renewable_Energy_Park), read through a fetch). Its area is 726 km² in the infobox and 538 km² in press, the latter through a search summary.
  - *Cauchari.* Jujuy, Argentina, 24.095° S, 66.724° W, over 4,000 m up. 300 MW and about 660 GWh a year since 2020 ([Wikipedia](https://en.wikipedia.org/wiki/Cauchari_Solar_Plant), read through a fetch). This project’s arithmetic: a 25% capacity factor.
  - *Where panels make the most.* [World Bank and Solargis 2020, Global Photovoltaic Power Potential by Country](https://documents1.worldbank.org/curated/en/466331592817725242/text/Global-Photovoltaic-Power-Potential-by-Country.txt) · Report. Summary and regional sections read in full text.
    - The highest potential is in the Andes: northwest Argentina, Bolivia, northern Chile and southern Peru. It is 15 to 20% above the Arabian Peninsula or north Africa, from clear skies, clean air, cold and altitude.
    - Namibia has the highest country average and Ireland the lowest, slightly over a factor of two apart.
  - *How much solar.* [Ember, Global Electricity Review 2026](https://ember-energy.org/latest-insights/global-electricity-review-2026/2025-in-review/) · Data, read through a fetch. Solar made 2,778 TWh in 2025, up a record 636 TWh, and 647 GW were added.
  - This project’s arithmetic: a fifth of 24 TW is 4.8 TW, about 42,000 TWh a Year, 15 times 2025’s solar. Built over 10 Years, that is about 4,200 TWh a Year added, 6.6 times 2025’s record rise.
  - This project’s choice: three places, the largest park at work, the largest being built, and the region with the best sunlight. No plan links them.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the 15 m mirror stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - *LUVOIR-A.* 15.1 m across, folding to fit an 8 m fairing, to orbit Sun–Earth L2, launching about 2039 if funded, 18 to 24 billion dollars over its life ([Wikipedia](https://en.wikipedia.org/wiki/Large_Ultraviolet_Optical_Infrared_Surveyor), read through a fetch). The 2020 survey recommended a telescope of about 6 m instead, quoted on the same page.
  - [LUVOIR final report](https://arxiv.org/abs/1912.06219): abstract reread 2026-10-22. It does not name the orbit. Its 27.8 t, or 37.4 t with growth, is already logged.
  - This project’s arithmetic: 15 over 6.5 is 2.3, so the closest a world can sit to its star and still be split shrinks from 56 to about 24 thousandths of an arcsecond in green light. The area is 5.3 times Webb’s, taking both as full circles.
  - This project’s choice: beside the Infrared Telescope, as the real one would go.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the Moon’s mass driver stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - [O’Leary, Heppenheimer and Kaplan 1977, material transfer from the Moon](https://nss.org/?p=29416) · Published, AIAA Progress in Astronautics and Aeronautics 57, from the 1976 Ames summer study. Abstract read through a fetch.
    - Launching from a critical longitude on the lunar equator, 33.1° E, gives the least scatter for one class of paths to L2.
    - Errors of about 10 cm/s along the track, 1 mm/s up and 1 cm/s sideways give a 50 m miss.
  - [Heppenheimer and Kaplan 1977](https://repository.exst.jaxa.jp/dspace/handle/a-is/438394) · AIAA. Abstract read through a fetch. Payloads fly to a passive catcher near L2.
  - [Criswell, The Initial Lunar Supply Base](https://nss.org/settlement/nasa/spaceres/V-1.html) · Study, NASA SP-428, 1979. Read through a fetch. The base stands at the equator, near where Mare Tranquillitatis meets the eastward highlands. The driver points east, and catchers wait at L2.
  - [Mass Drivers III: Engineering](https://nss.org/settlement/nasa/spaceres/III-3.html) · SP-428. Read through a fetch. Launch at 2,400 m/s, the lunar escape speed. 650,000 t a year at 49% operating time, as 10.5 kg loads at 4 Hz. It names no site.
  - *Mass Driver 1.* Built by MIT students under O’Neill and Kolm in 1976 and 1977, largely from scrap ([Wikipedia](https://en.wikipedia.org/wiki/Mass_Driver_1), read through a fetch).
  - Sonntag 2026, already logged: its siting sections read in full text 2026-10-22. Its quenchgun weighs 372 t and throws 1 t every 2 minutes on 20 MW, 262,800 t a year. Only a few polar sites send rock straight to low orbit.
  - This project’s choice: O’Neill’s equator, not Sonntag’s pole. The game’s 600 kt a Year is O’Neill’s group’s rate. Its rock goes to a catcher and the foundry’s orbit, as theirs did.
  - This project’s arithmetic: about 250 km from the Moon Vault’s pit. The 1 kt of machines is HOLOS_GAME_CONCEPT.md’s.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the orbital foundry stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - O’Leary, Heppenheimer and Kaplan 1977, the same abstract: a stable orbit for the manufacturing facility with half the Moon’s period, 10 to 30 m/s from L2, and cheaper to and from geosynchronous and low orbit than the other sites weighed.
  - Heppenheimer and Kaplan 1977: a colony orbit of about two weeks, reached from L2 for as little as 9.02 m/s.
  - This project’s arithmetic and choice: half the sidereal month is 13.66 days, 19,672 minutes, about 241,000 km from Earth’s center by Kepler’s law. Drawn as a circle, tilted 25°, near the Moon’s plane against Earth’s equator around 2040. The abstracts give no shape.
  - [Space Forge, ForgeStar-1](https://www.spaceforge.com/missions/forgestar-1) · Company page, read through a fetch. Launched June 2025. Its first plasma near 1,000 °C, the first on a free-flying commercial craft, is through a search summary.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where belt mining stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - The belt from 2.1 to 3.3 AU is already in drift.ts, logged under “The Sun’s small bodies”.
  - *Psyche.* [JPL, May 2026](https://www.jpl.nasa.gov/news/nasas-psyche-mission-aces-mars-flyby-targets-metal-rich-asteroid/), read through a fetch: arrival in August 2029 at the metal-rich asteroid. Up to 60% metal by volume is Elkins-Tanton et al. 2022, through a search summary.
  - *Samples.* Bennu’s 121.6 g, with water in hydrated clay, through search summaries.
  - [Keck Institute 2012](https://kiss.caltech.edu/final_reports/Asteroid_final_report.pdf): a 7 m, 500 t asteroid to high lunar orbit, through a search summary. Odin’s loss in March 2025 is already logged.
  - This project’s choice: the belt as the source, and rock coming home to the foundry’s orbit, where the map places it, since the map has no belt. Real plans aim at near-Earth asteroids.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the far-side array stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - *Daedalus.* 5.9° S, 179.4° E, 93.6 km across, 3.0 km deep, near the middle of the far side, close to the point opposite Earth, proposed for a giant radio telescope ([Wikipedia](https://en.wikipedia.org/wiki/Daedalus_(crater)), read through a fetch).
  - [Burns et al. 2019, FARSIDE](https://arxiv.org/abs/1911.08649) · NASA probe study. Site and instrument sections read in full text. The far side gives more than 100 dB against Earth’s interference. The site must sit within 65° of the point opposite Earth.
  - [van der Wateren and Burns, ITU, August 2026](https://www.itu.int/hub/2026/08/cosmology-from-the-moon-in-a-radio-quiet-environment/), read through a fetch. The shielded zone lies more than 23.2° beyond the limb. Radio Regulations Nos. 22.22 to 22.25 bar harmful emissions there.
  - [Polidan et al. 2024, FarView](https://arxiv.org/abs/2404.03840) · ASR. Architecture and site sections read in full text. 100,000 dipoles over about 200 km², from 50 to 70 t of aluminum made from regolith.
  - [Li et al. 2026](https://arxiv.org/abs/2604.07920) · Preprint. Abstract and instrument section read. The first radio SETI search from the far side, in Chang’e 4’s recordings since 2019, found no credible periodic artificial signal.
  - Maccone’s protected circle and Bassett et al. 2020, through search summaries.
  - This project’s choice: Daedalus, best shielded beside the point opposite Earth. Von Kármán is the strongest alternative. Whether Daedalus’s floor is flat enough was not checked.
  - This project’s arithmetic: 100 dB is ten billion times.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where power from orbit stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - NASA OTPS 2024, already logged, read in full 2026-10-22: both designs assembled in geostationary orbit in the 2040s. RD1 makes power 99% of the year, delivers 2 GW, needs 5.9 million kg sent up and one 6 km field of ground antennas.
  - *Geostationary orbit.* 35,786 km above the equator, 1,436 minutes ([Wikipedia](https://en.wikipedia.org/wiki/Geostationary_orbit), read through a fetch).
  - [Caltech, 1 June 2023](https://www.caltech.edu/about/news/in-a-first-caltechs-space-solar-power-demonstrator-wirelessly-transmits-power-in-space), read through a fetch. MAPLE’s beam was detected on a Pasadena rooftop.
  - Glaser 1968, through a search summary.
  - This project’s arithmetic: 4.8 TW is 2,400 of RD1, about 14 Mt at its ratio. The game’s 10 Mt is its own.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the deuterium works stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - [Heavy water](https://en.wikipedia.org/wiki/Heavy_water) · Reference, read through a fetch. Bruce, in service from 1973, 1,600 t a year at its peak, the largest in the world, 340,000 t of feed water a tonne, shut in 1997, on Lake Huron. India is the largest producer.
  - [Bruce Nuclear Generating Station](https://en.wikipedia.org/wiki/Bruce_Nuclear_Generating_Station), read through a fetch. 44°19′31″ N, 81°35′58″ W. The heavy water plant made 16,000 t in all, on 750 MW of the station’s process heat.
  - [WNN, 14 May 2024](https://www.world-nuclear-news.org/Articles/Canadian-firms-team-up-for-heavy-water-production), read through a fetch. It gives 1998 for the close. Canadian firms are weighing new production.
  - [Historic Nova Scotia, Glace Bay](https://historicnovascotia.ca/items/show/90), read through a fetch. It drew seawater, and the corrosion it caused kept the plant from producing until 1976. It closed in 1985.
  - This project’s arithmetic: 24 times Bruce’s peak is 38,400 t of heavy water and about 7,700 t of deuterium a Year, on 18 to 44 GW of heat, under 0.2% of 24 TW.
  - This project’s choice: Bruce, fresh water and nuclear steam, the pairing that worked. So since 2026-10-22 the build draws heavy hydrogen from water, not seawater.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the fusion drive stands, checked 2026-10-22** · Mixed. Researched by an agent.
  - [Mahon, i4is, 2018](https://i4is.org/reaching-the-stars-in-a-century-using-fusion-propulsion/) · Review of Freeland and Lamontagne 2015, JBIS 68, 68. Read through a fetch. Firefly could be built in Earth orbit or at an Earth–Moon Lagrange point, and is towed behind the Moon to be lit, away from Earth. 2,200 t dry, 4.7% of light speed after 10 years.
  - Zap Energy’s 39 kW is already logged.
  - This project’s choice: on the yard’s orbit, about 355 km behind it. 1,400 to 4,000 t is HOLOS_GAME_CONCEPT.md’s.
  - Used: game/lib/game/sites.ts, 2026-10-22.
- **Where the seed ship stands, checked 2026-10-22** · This project’s choice, from logged sources: Freitas’s REPRO, Gros 2017’s 1,500 t, and Voyager 1’s 40,000 years. On the yard’s orbit, about 530 km behind it, beside its drive. Used: game/lib/game/sites.ts, 2026-10-22.
- **Close views, checked 2026-10-18** · Mixed. For Close View on the map, where the camera falls from orbit to the ground at a build and draws it there in lines and lights.
  - *Hyperion’s first plan.* 4 million sq ft over 2,250 acres, in nine buildings phased in through 2030. Its place is 32.4771° N, 91.6323° W, on Louisiana Highway 183 just outside Holly Ridge, with three combined-cycle gas plants from Entergy and the Smalling substation, which Meta paid for ([Wikipedia](https://en.wikipedia.org/wiki/Hyperion_Data_Center), [DCD](https://www.datacenterdynamics.com/en/news/meta-purchases-additional-1400-acres-for-hyperion-mega-data-center-expansion/)). Meta bought 1,400 more acres at the end of 2025, and its plans grew from 2 GW to 5 GW in July 2026 ([DCD](https://www.datacenterdynamics.com/en/news/meta-expands-data-center-campus-in-richland-parish-louisiana-to-5gw-will-invest-50bn/)).
  - *Faces, 2026-11-10.* Each drawing now has faces too: they hide the lines behind them and carry dots lit by the Sun, as the globe’s land is drawn. Where a line could stand for more than one shape, the face is ours: at the Launch Complex the mounts are drums and the tanks domes, a dish is a disc, a tank in orbit a ball. A crater’s bowl is as deep as fresh small craters measure. Stopar and colleagues measured them on LRO’s close-up terrain models: about 0.12 of the width for craters 30 to 100 m across, 0.15 from 100 to 200 m, 0.17 from 200 to 400 m, and about 0.2 above that ([Stopar et al. 2017, Icarus 298](https://experts.arizona.edu/en/publications/relative-depths-of-simple-craters-and-the-nature-of-the-lunar-reg-2/), [LROC](https://lroc.im-ldi.com/posts/975)). It matters because a bowl’s depth sets how the Sun shades it. Used in `crater` in game/lib/game/close.ts, for the Moon Vault, the Mass Driver and the Far-Side Array. The craters’ places and sizes stay ours.
  - *Craft up close, 2026-11-10.* The four craft on Reach’s walk have faces and dots too, each lit by the light that is really there. Used: `game/components/craft-view.tsx`.
    - Voyager 1, 220 AU out at Year 0, is lit by the Sun behind it, where its dish points. This project’s arithmetic: sunlight there is 1/48,400 of Earth’s, and a full Moon is about 1/400,000 of the Sun (magnitude −12.7 against −26.7), so about eight full Moons. The drawing is a long exposure.
    - The Golden Record is on one side of the ten-sided body, facing out ([JPL PIA21740](https://jpl.nasa.gov/images/pia21740-voyager-installing-the-golden-record), [NASA, the record’s cover](https://science.nasa.gov/mission/voyager/golden-record-cover)). Which side, against the booms, is ours.
    - A sail is lit only by its beam. This project’s arithmetic: 200 GW on a film 4.1 m across is about 15 GW per square metre, ten million times sunlight at Earth. Light that meets the film stops there, and what misses it goes on.
    - A flyby probe leaves from by the Sun, so the Sun lights it. Which side the Sun is on is ours. Its radiators and nozzle glow with their own heat.
    - A sentinel is lit by the star ahead. Its gas now parts round the loop: [Gros 2017](https://arxiv.org/abs/1707.02801) has the loop’s field turn back the protons that meet it, and the sail works while a proton’s turning circle is smaller than the loop is wide. Drawn as a stream parting round a ball as wide as the loop, with a hollow behind. That shape is ours, not the paper’s.
  - *Our drawing.* 11 halls, as IEEE Spectrum counts the planned data centers, each 370 by 110 m, about the 41,000 m² of each of the first plan’s nine buildings. The layout, the substation and gas plants’ places, and the two power lines are ours: no site plan has been published.
  - *The towns.* Rayville, Delhi and Monroe, at their real places, with about as many people. Their lights show at night.
  - *All-Sky Watch.* The Green Bank Telescope’s dish is 100 by 110 m, its top 148 m up, at 38.4331° N, 79.8398° W. Our half of the watch, 640,000 antennas, is drawn as 100 stations of 6,400 at about ten to the square meter, near EMBRACE’s density. The stations are ours.
  - *Deep Flash Watch.* PANOSETI’s geodesic dome is 4.988 m across and 1.827 m high, with 45 telescopes of 0.48 m, and its two domes stand 1 km apart to rule out false flashes ([PANOSETI mechanical design, arXiv 2111.12771](https://arxiv.org/pdf/2111.12771)). No source found names Palomar as its site: that stays ours, from the story. The Hale dome is drawn 41.8 m across.
  - *Launch Complex.* ELA-3 at about 5.239° N, 52.768° W, and ELA-4 at about 5.256° N, 52.787° W ([The Space Devs](https://ll.thespacedevs.com/2.2.0/pad/67/)). No source found gives the pads’ distance from the shore. Our shore runs straight from Kourou toward Sinnamary, 3 km out to sea from both towns. The four new pads and their places are ours.
  - *Orbital Yard and Probe Yard.* The ISS is 109 by 73 m and about 420 t. Daedalus was 190 m long, 54,000 t at the start with 50,000 t of fuel, studied 1973 to 1978, and would be built in Earth orbit ([Wikipedia](https://en.wikipedia.org/wiki/Project_Daedalus)). Both yards’ shapes are ours.
    - Checked 2026-10-19: Wikipedia gives Earth orbit uncited, two stages, about 12% of light speed, and a 46-year cruise to Barnard’s Star after about 4 years of burn. One 1978 magazine caption shows it built in Jupiter orbit instead, where its helium-3 was to come from. The final report, which would settle it, has no free text. The story’s “about 50 years after launch” is this sum.
  - *Infrared Telescope.* Webb’s shade is 21 by 14 m in five layers, its mirror 6.5 m in 18 segments. Ours is drawn as a 30 by 20 m shade and an 8 m mirror: our scale-up, as built in orbit.
  - *Moon Vault.* The pit’s funnel is 140 to 146 m across and about 20 m deep, the pit inside it 88 to 100 m across and about 105 m deep, and radar shows a conduit west from it, about 45 m wide and 30 to 80 m long by one report ([Wikipedia](https://en.wikipedia.org/wiki/Mare_Tranquillitatis_pit), [Eos](https://eos.org/articles/lunar-lava-tube-revealed-beneath-collapsed-pit)). Model estimates from 2010 Mini-RF radar, not seen directly. The vault, its lift and solar field, and the craters round the pit are ours. Earth stands about 56° up in the west-southwest: our reckoning.
  - *Laser Sail Array.* Starshot’s array: a phased array up to 100 GW, about a square kilometer ([Wikipedia](https://en.wikipedia.org/wiki/Breakthrough_Starshot), from Breakthrough’s 2016 concept page). Our site, 5 km east of ALMA on the Chajnantor plateau, is ours. ALMA’s 66 dishes are drawn round its real middle.
    - Read 2026-10-19: [Haqq-Misra, Boston Globe, November 2017](https://www.bostonglobe.com/ideas/2017/11/11/here-why-plans-for-death-laser-space-have-been-put-hold/SwlSwr6G8VkYo9SIOR60mO/story.html) names the Southern Hemisphere, “where Proxima Centauri is more visible”, and the Atacama among the places. It predates the hold. The hold is from Scientific American, logged under “Classic propulsion studies”.
    - Checked 2026-10-19: Breakthrough’s criteria were high altitude, dry air, and few birds or aircraft passing over ([Inverse, April 2016](https://www.inverse.com/article/14206-will-breakthrough-starshot-s-spaceship-pushing-laser-field-be-in-colorado-tibet)). Southern latitudes, with the Atacama “often mentioned” ([Centauri Dreams, August 2016](https://www.centauri-dreams.org/2016/08/30/breakthrough-starshot-report-2-drilling-down-to-the-basics/)). No Breakthrough source names a site.
    - Checked 2026-10-19: [Finkbeiner, Scientific American, March 2017](https://www.scientificamerican.com/article/inside-the-breakthrough-starshot-mission-to-alpha-centauri/) gives 100 million kilowatt lasers, a kilometer on each side. Parkin’s cost model wants more: 200 GW across 2.7 km. The game keeps Starshot’s own figure.
    - Our reckoning: Alpha Centauri, at 60.8° south, climbs 52° up at Chajnantor at its highest.
    - The strongest lasers in 2026: Lockheed Martin delivered a 300 kW class laser to the US in 2022 and is scaling it to 500 kW ([Lockheed Martin, July 2023](https://news.lockheedmartin.com/2023-07-28-Lockheed-Martin-to-Scale-Its-Highest-Powered-Laser-to-500-Kilowatts-Power-Level)). Press release, not read. “A few hundred kilowatts” in 2040 is this project’s, and cautious.
  - *Chajnantor’s sunlight.* [Cordero et al. 2023](https://doi.org/10.1175/BAMS-D-22-0215.1), BAMS 104, E1206. Published. From search summaries, not read. A station at 5,148 m on the plateau’s northwest edge, since 2016, measures a mean 308 W/m², the highest known on Earth, and bursts to 2,177 W/m². [Rondanelli, Molina and Falvey 2015](https://doi.org/10.1175/BAMS-D-13-00175.1), BAMS 96, 405, first found the Atacama maximum, near the Domeyko range.
    - Matters: a real reason beyond Starshot’s for the array’s place. Charging it from that sun between launches is ours.
  - *Parker Solar Probe.* 192 km/s at its closest to the Sun, 24 December 2024, the fastest thing we have built ([Guinness World Records](https://www.guinnessworldrecords.com/world-records/66135-fastest-spacecraft-speed)). For the Probe Yard’s “WE HAVE”.
  - Matters: down at the ground, or out in space beside it, each build reads as a step from 2040, beside what stands there now.
  - Used: game/lib/game/close.ts, each build’s model, game/lib/game/sites.ts, the Laser Sail Array’s and Probe Yard’s places and stories, and game/lib/drift.ts, the ground and the fall to each, 2026-10-18. The two stories rechecked against these, 2026-10-19.
- **Close views for what opens and the long road, drawn 2026-10-22** · This project’s drawings, from the places’ sources above.
  - Real sizes used: Talatan’s rows of panels, LUVOIR-A’s 15 m mirror, and O’Neill’s group’s driver of nearly 5 km at 100 g, which lets go at 2.4 km/s. Also the Keck Institute’s bagged asteroid, Daedalus crater and FarView’s dipoles made from aluminum, NASA’s 2024 stations in geostationary orbit, Bruce’s heavy water on Lake Huron, Firefly’s radiators and magnetic nozzle, and the seed ship’s stowed loop.
  - This project’s arithmetic: a load leaving the Moon level falls behind its curve by the distance squared over twice its radius, about 120 m at 20 km and a kilometer at 60.
  - From general knowledge, not a source read: Kincardine has about 12,000 people and Saugeen Shores about 16,000, by Canada’s 2021 census. Lake Huron’s shore by Bruce is our reading, not a survey.
  - Everything else drawn is ours: the blocks, towers, tanks, fins, modules, coils and their places.
  - Used: game/lib/game/close.ts.
- **Climate Hold’s close view, drawn 2026-11-13** · Mixed. For Close View on the map, beside Hyperion.
  - *How much land.* WRI puts a megatonne-a-year sorbent plant at about 0.5 km², not counting its power ([WRI, Direct Air Capture: Assessing Impacts to Enable Responsible Scaling](https://publications.wri.org/scaling-dac-in-the-us/expected-environmental-impacts-of-dac-plants)). It sets the field’s size.
  - *How the collectors stand.* Climeworks’ Mammoth at Hellisheiði has 72 collector containers in six modules, stacked three to a foundation and placed to keep the pipes short, for 36,000 t a year ([Climeworks](https://climeworks.com/news/how-to-build-a-direct-air-capture-plant), [renewable-carbon.eu](https://renewable-carbon.eu/news/mammoth-what-it-takes-to-manufacture-direct-air-capture-plants-at-new-scales/), [CNN via KTVZ](https://ktvz.com/news/national-world/cnn-world/2024/05/08/the-worlds-largest-vacuum-to-suck-climate-pollution-out-of-the-air-just-opened-heres-how-it-works/)). It sets the rows as walls of stacks, about 500 t a year each.
  - This project’s arithmetic: Hyperion’s 5 GW, all thrown off as heat, at 4.468 GJ a tonne (calcs/climate.py), frees about 35 Mt a year. That is about 18 km² and about 70,000 collectors, drawn as 70 rows 66 m apart, each broken in six for roads.
  - Ours: the field’s place north of the halls, the heat mains, the compressor hall and the pipe south toward rock under the Gulf coast.
  - Used: `climateHold` in game/lib/game/close.ts.
- **Close views for seven ground builds, drawn 2026-11-13** · Mixed. For Close View on the map: the Deep Ice Watch, Moon Search, Quiet Radars, Chips at the Limit, Galaxy Broadcast Array, Halo Array and Rock Deflector.
  - *South Pole.* IceCube’s strings stand 125 m apart on a triangular grid over about a square kilometer, sensors 17 m apart from 1,450 to 2,450 m down, DeepCore’s eight about 70 m apart in the middle ([IceCube](https://icecube.wisc.edu/science/icecube/detector)). The array lies about 1 km grid northwest of the station, its cables meeting at the IceCube Lab ([IceCube calibration, arXiv 1911.02016](https://arxiv.org/pdf/1911.02016)). The elevated station has about 65,000 sq ft on two floors, in two pods, raised on jackable legs about 10 ft ([phcppros, from the USAP guide](https://www.phcppros.com/articles/5125-return-to-90-south-part-ii), [Cool Antarctica](https://coolantarctica.com/Bases/modern_antarctic_bases3.php)). Its 137 by 22 m outline is ours, from that area. MICA’s layout is calcs/senses.py’s. Matters: the watch sits inside what is there.
  - *Cerro Pachón.* Rubin’s lower enclosure is 30 m across under a turning dome, beside a tiered service building of about 3,000 m², set apart for quakes ([Rubin, summit facility](https://rubinobservatory.org/explore/technology/summit-facility)). Gemini South’s dome is 36 m across and 46 m high ([Gemini enclosure facts](https://webarchive.gemini.edu/media/factsheets/enclosurefacts.html)). Rubin’s field is about 3.5° across, 9.6 square degrees. Places from Wikipedia’s coordinates for Rubin, Gemini South and SOAR. The Moon’s path on the night drawn, the fields’ layout round L4, SOAR’s dome and the auxiliary telescope’s place are ours.
  - *Pituffik.* The warning radar at Site J, 76.570° N, 68.299° W, about 10 miles from the base, has two faces of 120° each, each 3,589 elements with 2,560 active, tipped back 20° ([Wikipedia, Thule Site J](https://en.wikipedia.org/wiki/Thule_Site_J)). Each active face is 84 ft across and the radar stands 120 ft high ([MDA UEWR fact sheet](https://webarchive.library.unt.edu/web/20161019070008/https://www.mda.mil/global/documents/pdf/uewr1.pdf), [CSIS](https://missilethreat.csis.org/defsys/uewr/)). No source gives which way the faces look. Ours: northwest and northeast, the 240° they cover across the pole. The building’s plan, the sheeting over each face and the runway’s line are ours.
  - *A fab.* Micron’s fabs at Clay, New York, each have 600,000 sq ft of clean room, 290,000 of support and 250,000 of offices ([Micron](https://micron.net/manufacturing-expansion/ny), [Tom’s Hardware](https://www.tomshardware.com/pc-components/dram/micron-to-begin-work-on-usd100-billion-new-york-megafab-imminently-landmark-site-to-produce-40-percent-of-companys-overall-dram-output-in-the-u-s-by-the-2040s)). It sizes the fab drawn beside Hyperion. Its place there and its height are ours.
  - *The Karoo.* MeerKAT has 64 dishes of 13.5 m, 48 in a core 1 km across and the rest out to about 4 km, its longest baseline 7.7 km ([MeerKAT specifications](https://skaafrica.atlassian.net/wiki/spaces/ESDKB/pages/277315585/MeerKAT+specifications)). SKA-Mid’s full design adds 133 dishes of 15 m, with arms to 150 km ([SKAO staged delivery](https://www.skao.int/sites/default/files/documents/SKAO-TEL-0002299_01_staged_delivery.pdf), [SKAO, SKA-Mid](https://www.skao.int/en/explore/telescopes/ska-mid)). The array’s middle, 30°42′46.5″ S, 21°26′37.7″ E, is from [Ilee et al. 2020, arXiv 2009.00562](https://arxiv.org/pdf/2009.00562). The dishes’ places are a scatter, ours. Our beacon’s 2.9 km is calcs/messages.py’s. Its 15 m dishes and power line are ours. This project’s reckoning: with the Galaxy’s center up, its north pole stands on the horizon at about 301°, so the plane crosses overhead from about 31° to 211°.
  - *Chajnantor.* ALMA’s C-3 layout reaches 500 m ([ALMA configuration schedule](https://almascience.eso.org/observing/observing-configuration-schedule)), on 192 pads at about 5,000 m ([NRAO](https://public.nrao.edu/telescopes/alma/)). Ours is ten times its dishes as thickly spread. The scatter and the hall are ours.
  - *Vandenberg.* SLC-4E and SLC-4W, now Landing Zone 4, side by side, and DART’s Falcon 9 left from SLC-4E in November 2021, flying south ([Wikipedia, SLC-4](https://en.wikipedia.org/wiki/Vandenberg_Space_Launch_Complex_4), [planet4589](https://planet4589.org/space/jsr/tweet)). Purisima Point at 34.756° N, 120.637° W ([California OSPR](https://filelib.wildlife.ca.gov/public/OSPR/WebMapping/ACP/dfg_ospr_acp4/pdfs/sensitive_sites/4-525-A.pdf)). Point Arguello’s place, the pads’ spacing, the hangar, and the shore drawn straight between the two points are ours.
  - Used: `deepIceWatch`, `moonSearch`, `quietRadars`, `chipsAtTheLimit`, `galaxyBroadcastArray`, `haloArray` and `rockDeflector` in game/lib/game/close.ts.
- **Close views for the watches, the Interceptor and the far eyes, drawn 2026-11-13** · Mixed. For Close View on the map: the X-Ray Watch, Interceptor, Relay Search, Warm Sky Watch, Asteroid Tour, Close Look, Hypertelescope and Glow Imager.
  - *X-Ray Watch.* Einstein Probe is 1,450 kg and 3 by 3.4 m. Its wide-field telescope is 12 lobster-eye modules seeing 3,600 square degrees together, and its follow-up telescope two Wolter tubes of 1.6 m focal length, after eROSITA’s ([ESA factsheet](https://www.esa.int/Science_Exploration/Space_Science/Einstein_Probe_factsheet), [Wikipedia](https://en.wikipedia.org/wiki/Einstein_Probe)). It sets the craft’s size and its 12 tiles, each about 17° square. The bus, wings and layout are ours.
  - *Interceptor.* The Star 48B kick stage is 1.24 m wide, 2.03 m long and about 2.1 t, from general knowledge, not a source read. DART’s body is about 1.2 by 1.3 by 1.3 m. Twelve tonne-class kill vehicles on such stages make about 38 t, inside the story’s 40 t. The count, the carrier and the rings are ours.
  - *Relay Search.* Drawn as one sail of the Solar Lens’s class, from Turyshev and colleagues, logged above. The heat imager beside its camera is ours.
  - *Warm Sky Watch.* NEO Surveyor’s 50 cm telescope sits in a dark box 3.7 m long behind a shade 6 m tall and 2.4 m wide, cooled with no cryogen ([NASA, the sunshade](https://science.nasa.gov/blogs/neo-surveyor/2026/10/26/sunshade-for-nasas-neo-surveyor-mission-ready-for-its-day-in-sun/), [Mainzer et al. 2023](https://arxiv.org/pdf/2310.12918)). Ours is 1.3 m wide, so drawn 2.6 times its size. The shade drawn flat in two panels, and the box’s width, are ours.
  - *Asteroid Tour.* Tianwen-2 is about 2,100 kg with two round solar wings 4.7 m wide, about 15 m tip to tip (a [Chinese report](https://www.ourchinastory.com/en/13908/Tianwen-2-set-to-launch-in-2025-to-explore-), and the [KeepTrack catalog](https://keeptrack.space/satellite/64197), not checked against a mission paper). Its first picture of Kamoʻoalewa, from about 20 km on 2 July 2026, shows a lumpy, long rock only about 16 to 20 m across, against 40 to 100 m from the ground ([Astronomy](https://www.astronomy.com/space-exploration/tianwen-2-arrives-at-target-asteroid-kamo%CA%BBoalewa/), [Space.com](https://www.space.com/space-exploration/asteroid-comet-missions/china-releases-1st-photo-of-earths-elusive-quasi-moon-kamooalewa), [SCMP](https://www.scmp.com/news/china/science/article/3359617/chinas-asteroid-hunter-closes-target-after-400-day-trip-though-size-surprise)). Press figures, no CNSA paper yet. A light curve gives a turn in about 0.465 hours ([arXiv 2604.26734](https://arxiv.org/abs/2604.26734)). It matters because the rock is drawn at Tianwen-2’s size, and the story in game/lib/game/sites.ts still says 40 to 100 m. The rock’s other two sizes, its lumps, and the probe mapping from about 50 m are ours.
  - *Close Look.* NASA gives CAPSTONE as a 12U craft of about 25 kg, 34 by 34 by 61 cm, perhaps with its dispenser. A satellite catalog lists 0.6 by 0.3 m and 2.4 m tip to tip ([KeepTrack](https://keeptrack.space/satellite/52914)). Drawn from the catalog. This project’s arithmetic: a 10 cm telescope splits about 2 cm at 3 km, enough to see a thing 10 cm wide. The camera, and holding 3 km off, are ours. We draw no watcher.
  - *Hypertelescope and Glow Imager.* The ESA–ESO working group gives Labeyrie’s Exo-Earth Imager as 150 mirrors 3 m wide up to 150 km apart ([Perryman et al. 2005](https://arxiv.org/pdf/astro-ph/0506163)). His 1 km Luciola sets each mirror’s focus 3.6 km off ([Labeyrie et al. 2009, Exp. Astron.](https://link.springer.com/article/10.1007/s10686-008-9123-8)), and one of his Collège de France slides lays 150 mirrors in three rings. Ours keep Luciola’s 3.6 times: the Hypertelescope’s focus craft 540 km out, its bowl 2.6 km deep at the rim, and the Glow Imager’s 1,080 km out. No focal length for the 150 km design was found. The rings’ counts, the Glow Imager’s two rings of 7 and 13, and where the two stand side by side are ours. A 3 m mirror is too small to see at this size, so each is drawn as a light with a short mark toward the focus.
  - Used: game/lib/game/close.ts, from `tileAt` to `glowImager`.
- **Close views at Mercury, drawn 2026-11-13** · Mixed. For Close View on the map, at Mercury and in the Solar Swarm: Mercury Works, the Solar Swarm, the Antimatter Works, the Star Beam, the Ship Beam and the Wide Beam.
  - *Mercury.* 2,439.7 km in radius, escape speed 4.25 km/s ([NASA, Mercury fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html), from general knowledge, not read again). Its day lasts 176 of ours, so a place on it holds still against the Sun. It sets how the ground curves under Mercury Works, and the length of its mass driver: 4.25 km/s at O’Neill’s 100 g is 9.2 km of track. A load leaving level falls behind the curve by the distance squared over twice the radius, 82 m at 20 km and 740 m at 60: this project’s arithmetic.
  - *Fermilab’s antiproton rings.* The Main Injector is 3,319.4 m round and fed the antiproton target 120 GeV protons. The Debuncher was about 505 m round and the Accumulator 474 m, sharing one tunnel ([Fermilab, arXiv 1408.0759](https://arxiv.org/pdf/1408.0759), [PAC 1985](https://epaper.kek.jp/p85/PDF/PAC1985_1582.PDF), [PAC 1997](https://epaper.kek.jp/pac97/papers/pdf/2B001.PDF), search summaries, not read). Sources give the Debuncher as 500 to 520 m. It matters because the only antiproton plant ever run sets the Antimatter Works’ rings, drawn at its sizes as one cell of many.
  - *Armstrong and Sandberg 2013*, logged under Mercury, the swarm and its beam: the seed of a square kilometer of panels. Its paper could not be opened here, so the collectors’ size is ours: a square of film a kilometer wide, the seed’s square kilometer, about a tonne at the swarm’s gram a square meter.
  - *Lubin’s DE-STAR, Forward 1984 and Kare 2002*, logged elsewhere in this file. Only their sizes and shapes are used: flat phased arrays, Forward’s 1,000 km width, Kare’s chain of colors.
  - This project’s arithmetic, from calcs/mercury.py: the Star Beam’s 10 TW over 100 km is 1.27 kW a square meter of its face. A sail stays in the spot out to the aperture times the sail over 2.44 wavelengths: about 17 AU for the Star Beam’s 100 m sail and 1,800 AU for the Ship Beam’s 1 km sail. At the Antimatter Works’ hundredth of a fifth of the seed’s 9 GW, it starts on 18 MW.
  - Ours: where each build stands. On the ground, where the map’s view of Mercury looks down, with the Sun about 48° up. In space, four Mercury radii ahead of it on its orbit and one toward the Sun, in full sunlight and clear of its shadow. Also ours: the hall, the field’s layout, the collectors’ scatter, the plant’s layout and traps, each patch’s squares, and where each sail rides its beam.
  - Used: game/lib/game/close.ts, the six sketches, and game/lib/drift.ts’s `closePlace` and `closeUp`, the ground and the place at a planet.
- **What we have at Year 0, on each build, written 2026-10-18** · This project’s setting, not a source. For the Build tab, the “WE HAVE” line that opens each build’s story, so it reads as a step from 2040, not 2026.
  - *Drawn from* [Earth’s kit at Year 0](HOLOS_GAME_CONCEPT.md#earths-kit-at-year-0), [Growing compute](HOLOS_GAME_CONCEPT.md#growing-compute) and [What Earth hears](HOLOS_GAME_CONCEPT.md#what-earth-hears), as game/lib/mind/earth.ts holds them.
  - *The data center’s scale.* This project’s arithmetic: thought draws about 0.25 TW, fifty times Hyperion’s planned 5 GW. One data center adds half again, about 0.12 TW, half a percent of 24 TW. So one is a Year of the fabs’ chips, about 24 Hyperions, not one campus.
  - *The flash watch.* That only PANOSETI’s few telescopes at Lick watch for laser flashes by 2040 is speculation. The Palomar domes were still seeking funding in 2022.
  - Used: game/lib/game/sites.ts, each story’s `have`, 2026-10-18.
- **Where the watches stand, checked 2026-10-18** · Mixed. For the Build tab and its tour, where picking a watch shows its two places on Earth under domes.
  - *Green Bank.* The National Radio Quiet Zone, about 13,000 square miles, 34,000 km², round Green Bank and Sugar Grove, West Virginia. Set up in 1958 by the FCC and IRAC ([Green Bank Observatory](https://greenbankobservatory.org/about/national-radio-quiet-zone/)). 38.43° N, 79.84° W.
  - *Murchison.* Inyarrimanha Ilgari Bundara, CSIRO’s Murchison Radio-astronomy Observatory, about 700 km north of Perth. A radio quiet zone since April 2005, with a 70 km inner zone, enhanced in July 2011. SKA-Low’s 131,072 antennas are being built there since December 2022. The name means “sharing sky and stars” in Wajarri ([Wikipedia](https://en.wikipedia.org/wiki/Murchison_Radio-astronomy_Observatory)). 26.70° S, 116.67° E.
  - *Why those two.* Murchison sits about 20° from Green Bank’s far side, one north and one south. A dense aperture array hears the half of the sky above it, so the pair hears nearly all of it at any hour. This project’s geometry, not a published design.
  - *The flash watch’s domes.* PANOSETI’s 2022 plan for Palomar: two domes about 1 km apart, 45 telescopes each with 10° by 10° fields, scanning about 10,000 square degrees as Earth turns ([Sky & Telescope, August 2022](https://nxtbook.com/nxtbooks/aas/st_202208/index.php?startid=39)), then seeking funding. Its first telescopes went in at Lick by February 2020 and began testing in March 2021 ([Wright et al. 2021](https://arxiv.org/pdf/2111.11080)).
  - *Why two domes.* A flash seen by both at once is far off. Seen by one, it is likely Cherenkov light from an air shower. On-sky tests found a baseline over 1 km cuts those false alarms ([Wright et al. 2022](https://arxiv.org/pdf/2210.01356)).
  - *Sutherland.* The South African Astronomical Observatory’s dark site, home of SALT, 32.38° S, 20.81° E. Our choice for the southern sky, far from Palomar in longitude. A sample, not a plan anyone has made.
  - Matters: both watches stand where real instruments already listen and look, for real reasons: quiet radio and dark skies.
  - Used: game/lib/game/sites.ts, the watches’ places and stories, and their domes in game/lib/drift.ts, 2026-10-18.
- **Where the Moon vault stands, checked 2026-10-18** · Mixed. For the Build tab, where picking the vault flies the map to its place and opens its story.
  - *The Sea of Tranquility pit.* 8.3355° N, 33.222° E, about 400 km from Apollo 11. Found by SELENE’s cameras in 2009. Inner pit 88 to 100 m across, about 105 m deep ([Wikipedia](https://en.wikipedia.org/wiki/Mare_Tranquillitatis_pit)).
  - *The cave.* [Carrer, Bruzzone et al. 2024](https://doi.org/10.1038/s41550-024-02302-y), Nature Astronomy 8, 1119, read through Wikipedia and press. Mini-RF radar from LRO, taken in 2010, reanalysed with 3D simulations: part of the echo comes from a conduit under the pit’s west side, at least 45 m wide and 30 to 80 m long, 130 to 170 m down. The authors call an empty lava tube the most likely reading. The first radar evidence of a cave under a Moon pit. ESA’s account gives other depths, so they stay loose.
  - *Its warmth.* [Horvath, Hayne and Paige 2022](https://doi.org/10.1029/2022GL099710), Geophysical Research Letters, abstract and [NASA’s account](https://www.nasa.gov/missions/lro/nasas-lro-finds-lunar-pits-harbor-comfortable-temperatures/). Modeled on this very pit: in permanent shade it holds near 290 K, about 17 °C, through the lunar day and night. Sunlit floors pass 420 K.
  - *The next cave.* NASA picked GIMLI on 2026-10-05, a PSI-led lander and rover with radar, seismometers and a gravimeter, to test whether the Marius Hills pit opens into a cave. No launch date ([ScienceDaily](https://www.sciencedaily.com/releases/2026/10/261003234013.htm)).
  - *Who tried before us.* Lonestar’s Freedom, a small data center of 8 TB, rode Intuitive Machines’ Athena to the south pole in March 2025. Athena landed on its side. Lonestar says its tests ran in transit and the payload survived ([FOX 13](https://fox13news.com/news/lunar-data-center-intact-despite-lunar-landers-botched-landing-st-pete-company-says)).
  - *The Moon’s face.* The dots read the atlas’s Moon map, Solar System Scope’s CC BY 4.0 composite of NASA imagery, already in assets/. Its longitude 0 sits mid-map: sampled at the pit and at Crisium, Imbrium and Serenitatis it is dark, near 80 of 255, and Tycho and the far side bright, near 190.
  - Matters: the vault stands where the best evidence of a Moon cave is, the best place yet known there to keep a Mind out of the heat, cold and radiation.
  - Used: game/lib/game/sites.ts, the Moon vault’s place and story, and the map’s view of it in game/lib/drift.ts, 2026-10-18.

### Seeing a fusion drive

Gathered 2026-10-14 by a research agent, for whether Earth sees a neighbor’s probe arrive. Tags as it reported: read means the paper itself.

- **[Shubov 2021, D-He3 losses](https://arxiv.org/abs/2104.06251)** · Preprint. Read in part.
  - X-rays from the hot fuel take 0.41 of fusion power at 50 keV, 0.25 at 70, 0.19 at 100. The best burn runs at 60 to 70 keV. With the field’s own radiation, losses take 50 to 75%.
  - Used: the probe rule, 2026-10-14.
- **[Xie 2024, D-D losses](https://arxiv.org/abs/2410.18054)** · Preprint. Read.
  - In D-D fuel, X-ray losses match the useful fusion power at 45 to 72 keV.
  - Why it matters: a fusion drive shines X-rays by its nature, near 60 keV. About 6% falls in Einstein Probe’s band and 70% in 15 to 150 keV, by the agent’s arithmetic.
  - Used: the probe rule, 2026-10-14.
- **Lamontagne 2018, JBIS 71, 450** · Abstract only, through the agent. No link kept.
  - Neutrons and X-rays escaping: nearly zero for Daedalus, whose pellets absorb their own X-rays, 220 GW for l’Espérance, 8,400 GW for Firefly. An open nozzle lets up to 97% escape.
  - Why it matters: how bright a drive is depends on its design, from nothing to more than its jet.
  - Used: the probe rule, 2026-10-14.
- **X-ray sky monitors, now and planned** · Mission pages and papers, through the agent.
  - Einstein Probe, launched January 2024: 0.5 to 4 keV, 3,600 square degrees, 2.6e-11 erg/s/cm² in 1,000 s. Three years planned, five hoped.
  - SVOM, June 2024, three years. MAXI ends with the ISS, about 2030. Swift’s science mostly stopped in February 2026, and its reboost was called off. eROSITA has been in safe mode since 2022.
  - eXTP, China, about 2030, dropped its wide-field monitor. THESEUS lost ESA’s M7 slot in June 2026. HiZ-GUNDAM is not approved.
  - Why it matters: no wide-field X-ray watch is confirmed for 2040.
  - Build times, 2026-10-14: Einstein Probe entered its engineering phase with China’s second space science program, approved in May 2018, and launched on 9 January 2024 ([Wikipedia](https://en.wikipedia.org/wiki/Einstein_Probe), and a search summary of CAS news). About 1,450 kg. Swift was selected in October 1999 and launched on 20 November 2004 ([Gehrels et al. 2004](https://arxiv.org/pdf/astro-ph/0405233)).
  - Used: the X-ray sky watch’s price, 6 Years at standard pace, a sample. `calcs/seed.py` XRAY_WATCH_YEARS.
  - Used: the probe rule, 2026-10-14. Earth must build its own.
- **This project’s arithmetic: how close a drive shows, 2026-10-14.** Script kept out of the repo.
  - Brightness falls as distance squared. With 6% of a drive’s X-rays in Einstein Probe’s band, its 1,000 s limit sees 1 TW within about 3 AU, and Zubrin’s 60 TW within about 22. Long stacking roughly triples that.
  - A 100 t probe braking at a hundredth of a gravity, exhaust 10,600 km/s, runs about 50 GW of jet. A 1,000 t one about 0.5 TW.
  - At that braking, the last 1,000 AU take 640 days, the last 100 AU 200 days, the last 10 AU 64 days.
  - Its radiators’ heat glows too: 3.5 GW at 1,000 K is about magnitude 16 at 1 AU and 21 at 10 AU, bolometric.
  - Used: the probe rule, 2026-10-14. A probe shows only in its last weeks.

### Pricing a seed ship

Gathered 2026-10-14 by a research agent, for Earth’s first seed ship.

- **[NASA 1980, a self-copying lunar factory](https://nss.org/wp-content/uploads/2017/07/1982-Self-Replicating-Lunar-Factory.pdf)** · Study, CP-2255, chapter 5. Read.
  - A seed of 100 t, by subsystem estimates 63 to 146 t, drawing 0.5 to 12 MW. It unfolds in a year, then makes 100 t a year of itself.
  - 90 to 96% closure is called realistic. Chips and bearings, 4 to 10%, come from Earth.
  - Why it matters: the best-known seed can’t stand alone light-years from home.
  - Used: v2 [Outposts and colonies](HOLOS_GAME_CONCEPT.md#outposts-and-colonies), every seed stands alone, 2026-10-14. Its year-long copy time bounds the neighbors’ pace.
- **[Freitas 1980, REPRO](https://www.rfreitas.com/Astro/ReproJBISJuly1980.htm)** · Published, JBIS 33, 251. Read, the author’s web copy.
  - A 443 t SEED lands on a jovian moon, with 412 MW of reactors. It grows to a 346,000 t factory in 500 years.
  - Why it matters: the only stand-alone interstellar seed found.
  - Used: v2 [Outposts and colonies](HOLOS_GAME_CONCEPT.md#outposts-and-colonies), the seed’s 443 t, 2026-10-14. `calcs/seed.py`.
  - Reread 2026-10-16 through a summary of the same copy, for where a seed lands. A small moon, about 100 km across and asteroid-like, at 7 thousandths of a gee: cheap to land on and haul from. Fuel comes from the giant’s air. It gives no rule for avoiding worlds with life, and leaves open whether a probe may enter a system that has some.
- **Proxima Centauri’s worlds, checked 2026-10-16.** From search summaries and Wikipedia, not the papers.
  - b: at least 1.055 Earths, 11.2 days, in the warm zone. d: about a quarter of an Earth, 5.1 days, close in, confirmed by ESPRESSO in 2022. c: a candidate at 1.5 AU, disputed since Artigau et al. 2022 tied its signal to the instrument.
  - Matters: a seed at Proxima chooses between a bare small world and one that might hold life. From general knowledge, not a source read: COSPAR’s planetary protection rules hold landers bound for worlds that might hold life to strict cleaning.
- **[Borgue and Hein 2021](https://arxiv.org/abs/2005.12303)** · Published, Acta Astronautica. Read.
  - A 70 kg asteroid probe that can make 47 kg of itself. Its electronics and solar rolls come from Earth.
  - Used: not yet. Too small for an industry seed.
- **Project Daedalus** · BIS 1978, through Wikipedia and Centauri Dreams only.
  - 54,000 t at launch, 50,000 t of fuel, 450 t of payload, 0.12 of light speed, a flyby. Exhaust 10,600 km/s.
  - About 30,000 t of helium-3, mined at Jupiter by balloon factories over 20 years.
  - Its 50 t beryllium shield, 9 mm thick, faces the dust.
  - Used: the seed ship question, 2026-10-14.
- **[Swinney et al. 2020, Project Icarus](https://zenodo.org/record/3747274)** · Published. Table 1 read. Each design carries 150 t.
  - Firefly, burning deuterium: 24,000 t, mass ratio 3.25 to reach 4.7% of light speed and 3.25 again to brake. Exhaust 11,970 km/s. 1,600 t of its 2,200 t dry is radiators.
  - Ghost: 187,587 t, with a 1,785 t magnetic sail braking from 5% of light speed over 36 years. Dropped as its mass grew.
  - Endeavour, on helium-3: 25,238 t, mass ratio 20.4, 8.25% of light speed. Unfinished.
  - Why it matters: real designs to stop at a star weigh tens of thousands of tonnes, mostly fuel.
  - Used: the seed ship question, 2026-10-14.
- **[Crawford 2015, lunar helium-3](https://arxiv.org/abs/1410.6865)** · Published. Read.
  - 4.2 parts per billion on average, about 10 at most measured. About 200,000 t in two rich maria, to 3 m deep.
  - Why it matters: a ship’s load of helium-3 would mean mining about a trillion tonnes of lunar soil. The agent’s arithmetic.
  - Used: the seed ship question, 2026-10-14.
- **Palaszewski, outer planet mining** · NASA Glenn, [2015](https://ntrs.nasa.gov/citations/20150006664) and [2020](https://ntrs.nasa.gov/citations/20205004479). Read.
  - Helium-3 is 1.5e-5 of Uranus’s air by mass. 5,000 t of fuel over 10 years needs 20,000 to 110,000 t of vehicles.
  - Used: the seed ship question, 2026-10-14.
- **[Andrews and Zubrin 1990, magnetic sails](https://ntrs.nasa.gov/citations/19910012840)** · Published, JBIS. Read by the agent.
  - A 3,100 km loop at 1.35 MA, 950 t, brakes 1,000 t from half of light speed in 18.8 years. Slow below 3,000 km/s.
  - Gros finds their drag about four times too high. Freeland 2015 traced a threefold error to an integration, by a summary.
  - Used: how a colony ship brakes, 2026-10-14.
- **Lubin 2016, scaling** · Read by the agent, same paper as above.
  - A 10 km array at 50 to 70 GW pushes 100 kg to about 1% of light speed. Speed grows as the square root of power times array size, over the fourth root of mass.
  - The agent’s arithmetic: 1,000 t at a tenth of light speed needs about 50 TW from a 100 km array.
  - Used: the seed ship question, 2026-10-14.
- **Forward 1984, sizes** · Through a secondary page only.
  - Rendezvous: 71 t inside a 710 t ring, 100 km across, 7.2 TW out and 26 TW to brake, through a 1,000 km lens. These figures may be garbled: 7.2 TW would take about 40 years.
  - Used: the seed ship question, 2026-10-14.
- **Heavy water at scale** · Gathered 2026-10-14 by a research agent.
  - Canada’s Bruce plant: contracted 1969, in service June 1973, at design rate April 1974. 800 t of heavy water a year a plant, 1,600 at peak. 340,000 t of feed water for each tonne. Closed 1997 ([Wikipedia](https://en.wikipedia.org/wiki/Heavy_water), read).
  - About 1980 Canada’s four plants made over 2,000 t a year, at about 300 dollars a kg ([Miller, AECL, 2001](https://www.nuclearfaq.ca/A-Miller-Heavy-Water.pdf), read). The Girdler sulfide process takes about 36 GJ a kg ([Ivanco et al.](https://proceedings.cns-snc.ca/index.php/pcns/article/download/2703/2702/2738), read).
  - No current world total found. India, Argentina and Iran together run under a thousand tonnes a year, by the agent’s reading of scattered figures.
  - Why it matters: deuterium is plentiful and cheap in energy. Plants, not physics, set the pace.
  - Used: the seed ship’s deuterium, 2026-10-14. `calcs/early_game.py` seed_ship().
- **Fusion drives, 2025 and 2026** · Gathered 2026-10-14 by a research agent.
  - Firefly, by the [i4is review](https://i4is.org/reaching-the-stars-in-a-century-using-fusion-propulsion/) (read): a steady deuterium Z-pinch driven at 5 MA and 235 kV, 1,175 GW. 600 kN, exhaust 12,000 km/s.
  - [Zap Energy’s 2025 highlights](https://legacy.zapenergy.com/blog/2025-highlights) (read): 1,080 shots in 3 hours at 39 kW average. FuZE-3 reached over 10^10 neutrons. No net-gain figures.
  - [Helion, February 2026](https://helionenergy.com/newsroom/helion-achieves-new-fusion-energy-milestones) (read): 150 million °C, about 13 keV, and the first private D-T fusion. D-He3 not yet at burn temperature. A 50 MW plant for Microsoft is aimed at 2028.
  - Princeton’s PFRC-2: 100 eV electrons, 300 ms pulses ([Wikipedia](https://en.wikipedia.org/wiki/Princeton_field-reversed_configuration), read). The Direct Fusion Drive is a NIAC concept.
  - A 2025 preprint, not peer reviewed, rates fusion rockets at readiness level 2 to 3. No independent estimate of years to a flight engine was found.
  - Why it matters: a fusion drive is about thirty million times past today’s steady pinch. Its time is a sample, not a forecast.
  - Used: the seed ship question, 2026-10-14.
- **Space power and lasers by mass** · Gathered 2026-10-14 by a research agent.
  - [NASA OTPS 2024, space-based solar power](https://www.nasa.gov/wp-content/uploads/2024/01/otps-sbsp-report-final-tagged-approved-1-8-24-tagged-v2.pdf) (read): design RD1 delivers 2 GW from about 5,900 t, about 3 kg a kW. One page gives 585 t instead, so the report contradicts itself. Assembly in the 2040s, 7 to 13 years.
  - [Caltech’s design paper](https://arxiv.org/abs/2206.08373) (read): 160 g a square metre, 7 to 14% end to end. Space arrays today are about 70 W a kg.
  - Lubin 2016 (read): fiber lasers 5 kg a kW, aiming at 1. Space panels under 7 kg a kW. Radiators 25 kg a kW of heat, the largest part. No total given.
  - [Frazer-Nash for ESA, 2022](https://www.fnc.co.uk/media/myuhgjfg/space-based-solar-power-executive-summary.pdf) (read): 18 years to a full-scale prototype, in four phases.
  - The ISS: first module November 1998, US segment finished 2011, about 13 years, 420 t.
  - Why it matters: a 50 TW laser weighs about 150 Mt by NASA’s ratio, or about 2 Gt by Lubin’s parts today. The agent’s arithmetic.
  - Used: the seed ship question, 2026-10-14. `calcs/early_game.py` seed_ship().
- **Learning curves and production lines** · Gathered 2026-10-15, through search summaries.
  - Wright 1936, “Factors Affecting the Costs of Airplanes”: labor per airplane fell by a fixed share each time the count built doubled. Summaries give 10 to 20% ([experience curve](https://en.wikipedia.org/wiki/Experience_curve_effect), [NBER on the Flying Fortress](https://www.nber.org/chapters/c10232.pdf)). The original was not read.
  - NASA’s Cost Estimating Handbook, 2002, as quoted in a [PRICE H briefing](https://spdf.gsfc.nasa.gov/pub/data/stereo/documents/websites/solar-radio/solar-radio-imaging/IMDC/SIRA_PRICE_H.pdf): a typical aerospace learning rate is 85%, so each doubling of quantity takes 85% of the labor. It applies mainly to uninterrupted manufacturing. Electronics 90 to 95%.
  - A [University of Maryland space systems course](https://spacecraft.ssl.umd.edu/academics/483F24/483F24L07.costing/483F24L07.costing.pdf) uses unit cost = first unit × n^(ln rate / ln 2).
  - Liberty ships: about 230 days each in the first year, Patrick Henry 244. By 1943 a median of 39 days, three launched a day, from 18 new yards ([Liberty ship](https://en.wikipedia.org/wiki/Liberty_ship), [Smithsonian](https://www.si.edu/object/nmah_842604)). 2,710 were built.
  - Why it matters: copies of one design come faster, and a line of yards builds many at once.
  - Used: v2 [Build times](HOLOS_GAME_CONCEPT.md#build-times), a production line, 2026-10-15. `calcs/early_game.py` copy_years().
- **This project’s arithmetic: pushing a seed ship, 2026-10-14.**
  - Light pushes at best twice its power over c. So 1,500 t at a tenth of light speed needs at least 6.7e21 J of light: about 9 Years of Earth’s whole 24 TW grid.
  - A fusion ship starts at its mass ratio times its dry mass: about 12 on deuterium at Firefly’s exhaust, about 17 on helium-3 at Daedalus’s. Braking on a sail needs no more.
  - Deuterium is 3.5e-5 of seawater by mass. 40,000 t needs about a billion tonnes of water processed.
  - Used: the seed ship question, 2026-10-14.

### Ships that carry people

Gathered 2026-10-15 by a research agent. Tags as it reported: read means the source itself.

- **[Partridge et al. 2017, EXTEND](https://europepmc.org/article/PMC/PMC5414058)** · Published, Nature Communications. Read.
  - Eight lambs grew in a fluid-filled bag for up to 28 days, from 105 to 120 days of a 145-day gestation: like a human born at 22 to 24 weeks. Runs ended by protocol, not failure.
  - The FDA’s advisers met on first human trials in September 2023 ([MIT Technology Review](https://www.technologyreview.com/2023/09/29/1080538/)). No trial found begun by October 2026.
  - Used: the people ship question, 2026-10-15.
- **Embryos grown outside a body** · Abstracts and press.
  - Mouse: from day 5.5 to day 11 of about 20, stopping when the embryo needs blood ([Aguilera-Castrejon et al. 2021](https://doi.org/10.1038/s41586-021-03416-3)). Monkey: to day 25 ([Gong et al. 2023](https://doi.org/10.1016/j.cell.2023.04.020)). Human: about 13 days, stopped by the 14-day rule ([Deglincerti et al. 2016](https://doi.org/10.1038/nature17948)).
  - Why it matters: no mammal has gone from conception to birth outside a womb. The gap in humans runs from about day 14 to week 22.
  - Used: the people ship question, 2026-10-15.
- **[Wakayama et al. 2021, mouse sperm on the ISS](https://europepmc.org/article/PMC/PMC8195474)** · Published, Science Advances. Read.
  - Freeze-dried sperm spent up to 5 years 10 months on the ISS, at 0.41 mGy a day. 168 pups were born, as often as from ground samples. On the ground, sperm took 30 Gy of x-rays and still gave pups. The authors estimate 201 years on the ISS.
  - The agent’s arithmetic: 164 to 235 years in deep space. X-rays are not heavy ions, and sperm are not embryos.
  - A 2023 study grew 720 frozen mouse embryos to blastocysts on the ISS, but carried none to birth ([iScience](https://doi.org/10.1016/j.isci.2023.108177)).
  - Used: the people ship question, 2026-10-15.
- **The longest-frozen embryo** · Press. A boy born July 2025 from an embryo frozen in 1994, 11,148 days ([ABC7](https://abc7ny.com/post/worlds-oldest-baby-ohio-couple-welcomes-boy-born-embryo-frozen-1994/17397568/)).
- **Deep-space radiation** · MSL’s RAD in cruise to Mars: 1.8 mSv a day, about 0.67 Sv a year ([Zeitlin et al. 2013](https://doi.org/10.1126/science.1235989), abstract). Globus and Strout 2017: 20 mSv a year in deep space needs 6 to 7 t a square metre of water, or 10 to 11 of regolith ([NSS](https://nss.org/wp-content/uploads/2018/01/NSS-JOURNAL-Orbital-Space-Settlement-Radiation-Shielding.pdf), read).
- **Founding crews** · Through [Hein et al. 2020](https://arxiv.org/abs/2005.04100), read, and abstracts.
  - Moore 2003: a kin-based crew of 80 to 180 for about 200 years. HERITAGE 2017: that crew shrinks by two thirds and inbreeds without a frozen bank ([arXiv 1708.08649](https://arxiv.org/abs/1708.08649)).
  - [Marin and Beluffi 2018](https://arxiv.org/abs/1806.03856): 98 people suffice for 6,300 years under strict breeding rules. 25 couples fail half the time.
  - Smith 2014: 14,000 to 44,000, for a 150-year trip with disasters.
  - Hein 2020’s reading: crews built from villages of 500 to 1,000.
  - Used: the people ship question, 2026-10-15.
- **Shielding a crew** · Stanford torus, [NASA SP-413](https://nss.org/settlement/nasa/75SummerStudy/Chapt4.html), read: 4.5 t a square metre, 9.9 Mt of shield for 10,000 people, about 990 t each. Hein 2020: shielding is over 90% of a world ship.
  - At a tenth of light speed, gas hits as 4.7 MeV protons. Under a millimetre of hull stops them (NIST PSTAR). Semyonov: 1 to 2 cm of titanium up to 0.3 of light speed ([arXiv physics/0610030](https://arxiv.org/abs/physics/0610030), read). Dust is the harder problem, with no crewed sizing found.
  - Used: the people ship question, 2026-10-15.
- **World ships** · Hein et al. 2012: 100,000 people, 10 Mt dry and 50 Mt of propellant, 1% of light speed, about 600 t a person. Bond and Martin 1984: 250,000 people at hundreds of billions of tonnes. Both through Hein 2020’s table. Chrysalis, Hyperion’s 2025 winner: 2.4 billion t and about 400 years. Press gives its crew as 600 or 2,400.
  - No published design of a crewed ship at a tenth of light speed with its mass was found.
  - Used: the people ship question, 2026-10-15.
- **Suspended animation** · [SpaceWorks for NASA, 2014](https://www.nasa.gov/sites/default/files/files/NIAC_Torpor_Habitat_for_Human_Stasis.pdf), read: torpor for 1 to 6 months would halve a Mars ship’s mass. ESA 2019: about a third lighter. Human trials perhaps in the mid-2030s, by press.
  - No whole mammal has been frozen and revived. Rat kidneys were vitrified for up to 100 days and transplanted ([Han et al. 2023](https://doi.org/10.1038/s41467-023-38824-8), abstract).
  - Used: the people ship question, 2026-10-15.
- **Biosphere 2, 1991 to 1993** · Through [Britannica](https://www.britannica.com/topic/Biosphere-2) and Nelson 1996, by search summaries.
  - Sealed with eight people, its oxygen fell from 20.9% to about 14% in 16 months, and air was pumped in. Soil microbes used it, and the concrete took up the carbon dioxide.
  - Why it matters: no closed life support has yet run for years. Awake crews and slow world ships depend on it.
  - Used: the list of unproven cases, 2026-10-15.
- **[FlyWire, the fruit fly connectome, 2024](https://www.nih.gov/news-events/nih-research-matters/complete-wiring-map-adult-fruit-fly-brain)** · Nature, through the NIH’s summary.
  - The whole adult fly brain mapped: about 140,000 neurons and over 50 million synapses. A human brain has about 86 billion neurons.
  - Why it matters: copying a human mind is far beyond any scan made.
  - Used: the list of unproven cases, 2026-10-15.
- **This project’s arithmetic: people ships, 2026-10-15.** `calcs/early_game.py` people_ships().
  - 500 people at 1,000 t each, with a sail as heavy again, to a tenth of light speed: 1 Mt dry and 11 Mt of deuterium, 2.7 Years of the Year 0 grid to make. About 69 Years to Alpha Centauri. By laser, about 6,000 Years of the grid.
  - The same crew at a hundredth of light speed, braking by rocket: 0.5 Mt dry, 0.3 Mt of deuterium, about 440 Years.
  - 500 sleepers at about 3 cubic metres each, shielded by 10 t of water a square metre, with a sail as heavy: about 13,000 t dry and 150 kt of deuterium.

### Seed probes that copy themselves

Checked 2026-10-26 for a seed probe, for work since 2023. Searches found little: two papers and a blog post. Nothing new on braking since Gros.

- **[Ellery 2025, Technosignatures of Self-Replicating Probes in the Solar System](https://arxiv.org/abs/2510.00082)** · Preprint, arXiv 2510.00082. Abstract read. The PDF couldn’t be read here.
  - A probe would go where the metals are, and build on a moon. The Moon is an ideal base.
  - Its reactors, made of lunar rock, would leave lasting thorium-to-neodymium or thorium-to-barium ratios.
  - Asteroid mining would be hard to tell from nature, so it stays quiet.
  - A universal constructor is a likely gift in trade.
  - From a search summary, not read: copying errors give rising and falling numbers of probes, not their end, as Lotka-Volterra predicts.
  - Matters: a probe’s work leaves marks that last after it is gone, and its mining hides well.
  - Used: v2 seed probe, mining moons and asteroids unseen, 2026-10-26. Its lasting marks, not yet.
- **[Lazio 2026, Solar System Technosignatures](https://arxiv.org/abs/2606.13797)** · Published, proceedings of IAU Symposium 404. Abstract and press read through search summaries, 2026-11-07.
  - Reviews searches for probes on many orbits and artifacts on surfaces, from planetary missions and sky surveys, tested against the claim that one is here today.
  - Only very rough limits exist. How well we’ve looked falls off with distance from the Sun. Fairly large probes, or artifacts on surfaces, could have gone unseen. On Mars, dust and impacts wear a passive artifact down in a few million years.
  - Matters: a quiet probe in our own system is not ruled out. It backs a neighbor’s watcher staying unseen until we look closely.
  - Used: the watcher and the Close Look, as support. No number changes.
- **[Ivliev 2026, Autonomous AI-Cosmoindustry and the Quiet Expansion Filter](https://arxiv.org/abs/2606.13914)** · Preprint, arXiv 2606.13914, submitted to Acta Astronautica. Abstract read.
  - Machines spread by small seed factories, copying slowly from star to nearby star.
  - What it leaves is quiet: faint artifacts, local probes, small mining. It doesn’t build vast energy works.
  - One civilization fills the stars it can reach in about 10 million years.
  - Matters: slow, quiet, limited spreading is the newest picture.
  - Used: v2 seed probe, its limit of 3 generations, 2026-10-26.
- **[Marinko 2026, A Metallurgist’s Doubts About Self-Replicating Probes](https://www.centauri-dreams.org/2026/07/10/a-metallurgists-doubts-about-self-replicating-probes/)** · Blog, Centauri Dreams. Read.
  - NASA 1980’s seed made 90 to 96% of itself. The rest came from home.
  - That missing part is the hardest: chips, insulation, furnace linings, precision bearings.
  - Turning raw rock into ore needs gravity, water and air, which asteroids lack.
  - Parts age on the way. Our longest-lived craft, Voyager, has run about 50 years.
  - Matters: it argues against copying fast, and for a heavy seed that carries its whole industry, as Freitas’s does.
  - Used: v2 seed probe, at a neighbor colony’s pace, not NASA’s year, 2026-10-26.
- **Older work these build on, not read:** [Ellery 2022, Self-replicating probes are imminent](https://www.cambridge.org/core/journals/international-journal-of-astrobiology/article/selfreplicating-probes-are-imminent-implications-for-seti/2CB214D26020D497D48AE489756BEE77), [Ashworth 2022](https://bis-space.com/shop/product/jbis-08-0283/), JBIS 75, 283, against a set end after so many copies, [Kowald 2016](https://arxiv.org/abs/1605.02169) for copying errors ending them, and [Borgue and Hein 2020](https://arxiv.org/abs/2005.12303), a probe that makes about 70% of its own mass.

## The drift: Earth to the Local Group

The first screen, before Earth wakes, flies from Earth out to the Local Group and home (`game/lib/drift.ts`). Today’s Earth, Moon and planets come from the atlas’s ephemeris, the stars from HYG v4.1, the galaxies’ places and outlines from the Local Volume Database, and the night lights from NASA’s Black Marble, all as the atlas and the memory screens already use them. The Milky Way is drawn, so its sources are here.

- **[Reid et al. 2019, our view of the Milky Way from maser parallaxes](https://arxiv.org/abs/1910.03357)** · Published, ApJ 885, 131.
  - Table 2 fits each spiral arm as a log spiral with a kink: the Norma, Scutum–Centaurus, Sagittarius–Carina, Local, Perseus and Outer arms, each over the azimuths its masers cover. R0 = 8.15 kpc.
  - Matters: the arms are measured only on our side of the Galaxy. The far side is extrapolation.
  - Used: the drift’s arms, rescaled to the GRAVITY distance. Past each measured range, the arm runs on at a 12° pitch and fades. That run-on is ours.
- **[GRAVITY Collaboration 2022](https://arxiv.org/abs/2112.07478)** · Published, A&A 657, L12. The Sun is 8,277 pc from Sgr A*. Used: the atlas’s galactic center, and the drift’s.
- **[Wegg, Gerhard and Portail 2015](https://arxiv.org/abs/1504.01401)** · Published, MNRAS 450, 4050.
  - The long bar’s half-length is 5.0 ± 0.2 kpc, at 28 to 33° from the Sun’s line of sight, its near end at positive longitude.
  - Used: the drift’s bar, 5 kpc at 28°.
- **[Bland-Hawthorn and Gerhard 2016, The Galaxy in Context](https://arxiv.org/abs/1602.07702)** · Published, ARA&A 54, 529. Review.
  - Best estimates in the body: thin disk scale length 2.6 ± 0.5 kpc, scale height 300 ± 50 pc.
  - Used: the drift’s old disk.
- **[Harris 2010, globular cluster catalog](https://arxiv.org/abs/1012.3224)** · Reference. 157 known globular clusters. Used: the drift’s halo, 157 points thinning as r^-3.5. Their places are random.
- **[Courteau et al. 2011](https://arxiv.org/abs/1106.3564)** · Published, ApJ 739, 20. Andromeda’s disk scale length is 5.3 ± 0.5 kpc. Used: the drift’s Andromeda.
- **[Gordon et al. 2006](https://arxiv.org/abs/astro-ph/0601314)** · Published, ApJL 638, L87. Spitzer shows Andromeda’s dust as weak spiral arms and a star-forming ring about 10 kpc out. Used: the drift’s Andromeda ring.
- **Triangulum, the Magellanic Clouds and the dwarfs** · their places and outlines are the Local Volume Database’s. The shapes inside are ours: a loose two-armed disk for Triangulum, an off-center bar and the Tarantula for the Large Cloud, and a Small Cloud drawn long along our line of sight ([Small Magellanic Cloud](https://en.wikipedia.org/wiki/Small_Magellanic_Cloud)).
- **[Sawala et al. 2025, No certainty of a Milky Way–Andromeda collision](https://www.uwa.edu.au/news/article/2025/june/astronomers-thought-the-milky-way-was-doomed-to-crash-into-andromeda)** · Published, Nature Astronomy, June 2025. I read the press coverage.
  - Over 100,000 runs with Gaia and Hubble motions and newer masses give about even odds of a merger within 10 billion years.
  - The Large Magellanic Cloud lowers the odds, and Triangulum raises them. Within 5 billion years a merger is very unlikely.
  - Used: Andromeda’s card on Reach’s map, a coin flip. Replaces the old sure collision in about 4.5 billion years.
- **[Wu, Huang, Zhang et al. 2026, the merger with new proper motions](https://kiaa.pku.edu.cn/info/1031/11252.htm)** · Published, ApJL 1001, L19, [doi 10.3847/2041-8213/ae5799](https://doi.org/10.3847/2041-8213/ae5799). Read on the PKU page, 2026-11-07.
  - New Gaia DR3 proper motions for Andromeda (Wu et al. 2025b, A&A 701, A265) give about 90% for a merger within 10 billion years, median about 6.5 billion. The 2σ range is 64.7 to 100%.
  - The authors call it inconclusive. Andromeda’s proper motion error must fall to about 2 µas a year to settle it.
  - Matters: the main challenge to the coin flip. Evidence is split between Sawala et al. 2025 and this.
  - Used: not adopted. Picked 2026-11-07: the card keeps the coin flip, since the authors call their own result inconclusive. Recheck after Gaia DR4 tightens Andromeda’s motion.
  - Rechecked 2027-01-01: Gaia DR4 gives two answers for Andromeda’s motion, which disagree. See Wu, Huang and Zhang 2026 and the Gaia Collaboration’s M31 paper, under Monthly recheck, 2027-01-01. The card keeps the coin flip until the owner picks.
- **[Zhou, Zhang, Liao et al. 2026, Hubble expansion and the merger](https://arxiv.org/abs/2610.38490)** · Published, ApJ 1012, 247, [doi 10.3847/1538-4357/aebebe](https://doi.org/10.3847/1538-4357/aebebe). Abstract read by the agent, 2026-12-01.
  - Cosmic expansion barely matters if Andromeda’s sideways speed is low. Above 66.5 km/s it delays the merger and may change the outcome. No merger odds given.
  - Matters: neither reading of the card changes. Still waiting on Gaia DR4.
- **Reach’s tap cards** · Reference. The center at 27,000 light-years and Sagittarius A* near four million Suns are GRAVITY 2022, as the atlas has them. The Tarantula as the Local Group’s brightest star-forming region, and the [Magellanic Stream](https://en.wikipedia.org/wiki/Magellanic_Stream) trailing the two Clouds, are textbook. Distances are the Local Volume Database’s, rounded.
- **The Sun’s small bodies** · Reference.
  - The asteroid belt from 2.1 to 3.3 AU, with the [Kirkwood gaps](https://en.wikipedia.org/wiki/Kirkwood_gap) at Jupiter’s 3:1, 5:2 and 7:3, and the [Jupiter trojans](https://en.wikipedia.org/wiki/Jupiter_trojan) 60° ahead and behind.
  - The [Kuiper belt](https://en.wikipedia.org/wiki/Kuiper_belt), thickest from 42 to 48 AU, with the plutinos at 39.4 AU.
  - The [Oort cloud](https://en.wikipedia.org/wiki/Oort_cloud), about 2,000 to 100,000 AU. No one has seen it. It is inferred from long-period comets.
  - Used: the drift’s belts and shell. The bodies’ places are random.
- **The Sun’s road around the Milky Way** · checked 2026-10-17.
  - The Sun circles the center at about 236 km/s ([Reid et al. 2019](https://arxiv.org/abs/1910.03357)). At 8.28 kpc that is one lap in about 220 million years, so about 20 laps since it formed. It bobs through the disk about 2.7 times a lap ([Sun](https://en.wikipedia.org/wiki/Sun#Orbit_in_Milky_Way)), and is about 21 pc up now.
  - Where it was born is argued. [Baba, Tsujimoto and Saitoh 2024](https://doaj.org/article/ceaf1bd37b4d471aa565f6847891d7d3) find about 5 kpc can explain its move out. A [2025 paper](https://arxiv.org/abs/2502.20441), A&A 696, A205, status updated 2026-11-07, finds about 7.1 kpc most likely, near Minchev et al. 2013’s 4.4 to 7.7. [Martínez-Barbosa et al. 2015](https://arxiv.org/abs/1410.2238) find it may not have migrated far at all.
  - Used: Where we come from. The road starts at 7 kpc, the most likely value in the newest estimate, and drifts out evenly to today’s 8.28 kpc. The even drift is ours.
- **Where Earth’s messages went** · Reference.
  - The twelve stars Earth aimed messages at, placed in 3D from their right ascension and distance in `game/lib/game/sky.json` and their J2000 declinations, from their Wikipedia pages: Altair, 47 Ursae Majoris, Gliese 49, Gliese 208, 55 Cancri, Gliese 581, TZ Arietis, Kappa¹ Ceti, Gliese 526, Luyten’s Star, HD 10307 and Teegarden’s Star.
  - Used: Where things stand, each message’s beam in the scene. The radar shell spreads from 1950, as `calcs/knocks.py` has it.
- **Where the far probes head** · Reference, checked 2026-10-17.
  - Voyager 1 is in Ophiuchus, near RA 17h 15m, Dec +12.4° ([TheSkyLive](https://theskylive.com/voyager1-info)). New Horizons is in Sagittarius, near RA 19h 20m, Dec −20° ([Heavens-Above](https://www.heavens-above.com/SolarEscape.aspx)). Both move almost straight out, so the directions hold to Year 0.
  - Their distances at Year 0, 220 and 100 AU, are HOLOS_GAME_CONCEPT.md’s.
  - Used: What you inherit, where the scene puts the two probes and their roads from the Sun.
- **Voyager 1 going silent, and where it goes** · Read 2026-10-19.
  - [JPL, April 2026](https://www.jpl.nasa.gov/news/nasa-shuts-off-instrument-on-voyager-1-to-keep-spacecraft-operating/): its Low-energy Charged Particles experiment was switched off on April 17, 2026, to save power. Two science instruments remain. Each Voyager loses about 4 watts a year. It reaches one light-day from Earth on November 18, 2026.
  - The last instrument is expected to go dark sometime in the 2030s: [a science blog](https://scienceblog.com/t-voyager-1-is-now-so-far-away-that-its-plutonium-power-source-is-quietly-fading-and-sometime-in-the-2030s-nasa-will-switch-off-its-final-instrument-ending-the-only-signal-ever-sent-to-us-from-interst/), secondary. Silent by Year 0 is this project’s, on that.
  - [NASA](https://www.nasa.gov/image-article/reaching-stars): in 40,000 years it comes within 1.7 ly of Gliese 445, also called AC +79 3888. Others say 1.6 ly.
  - [The Golden Record](https://en.wikipedia.org/wiki/Voyager_Golden_Record): greetings in 55 languages and 116 pictures, on a gold-plated copper disc, chosen by a committee chaired by Carl Sagan, launched on both Voyagers in 1977.
  - Matters: by Year 0 Voyager 1 is no longer a probe that reports. It is a message carried, the slowest we sent.
  - Used: game/components/reach.tsx and game/lib/game/knocks.ts, Voyager 1 under “Sent” on Reach, with the Golden Record’s story, 2026-10-19.
  - Its speed out of the Solar System is about 17 km/s, or 3.6 AU a year ([Wikipedia](https://en.wikipedia.org/wiki/Voyager_1)). At that pace the 268,000 AU to Proxima Centauri would take about 75,000 years. General knowledge, not a page read this session, 2026-10-23.
  - Used: game/components/reach-tour.tsx, the walk’s “The gap” stop, 2026-10-23. Folded into its “Voyager 1” stop, 2026-10-27.
- **Deuterium in seawater** · General knowledge, not a source read, 2026-10-19. About one hydrogen atom in 6,400 in the oceans is deuterium, about 156 parts per million ([Wikipedia](https://en.wikipedia.org/wiki/Deuterium)).
  - Used: game/lib/game/plan.ts, the Mind’s word on the Deuterium Works.
- **Voyager 1’s speed, and Neptune’s distance** · General knowledge, not a source read, 2026-10-18.
  - Voyager 1 moves out at about 17 km/s, about 3.6 AU a year. Neptune orbits at about 30 AU.
  - Matters: at Voyager’s pace the nearest star is about 75,000 years away, against Year 43.6 by sail.
  - Used: the Reach tab, how far we have gone, and the gap to Alpha Centauri.
- **Earth’s orbits and pads** · Reference.
  - Spare matter sits on the planes most used: the [ISS](https://en.wikipedia.org/wiki/International_Space_Station) at 51.6°, [Starlink](https://en.wikipedia.org/wiki/Starlink)’s 53° shells, [sun-synchronous orbits](https://en.wikipedia.org/wiki/Sun-synchronous_orbit) near 98°, and the [geostationary belt](https://en.wikipedia.org/wiki/Geostationary_orbit) at 42,164 km from Earth’s center. Which piece sits where is ours.
  - Rockets lift from real pads: Cape Canaveral, Boca Chica, Kourou, Baikonur, Jiuquan and Wenchang.
  - Used: What you inherit’s debris and lift.
- **The Mind’s machines** · Reference, checked 2026-10-17.
  - Real radio dishes and arrays: NASA’s [Deep Space Network](https://en.wikipedia.org/wiki/NASA_Deep_Space_Network) at Goldstone, Madrid and Canberra, FAST, Green Bank, the VLA, ALMA, MeerKAT, Murchison, Effelsberg, Jodrell Bank, Parkes, the Allen Array, GMRT, LOFAR, Tianma, ESA’s Malargüe, JAXA’s Usuda and Kashi ([List of radio telescopes](https://en.wikipedia.org/wiki/List_of_radio_telescopes)). Arecibo is left out: it fell in 2020.
  - The big telescopes for light: Mauna Kea, Paranal, Rubin, the ELT and Las Campanas in Chile, La Palma, SALT, Kitt Peak, Palomar, Siding Spring, Xinglong and Devasthal ([Largest optical telescopes](https://en.wikipedia.org/wiki/List_of_largest_optical_reflecting_telescopes)).
  - The biggest data center clusters, Northern Virginia first, and the AI giants since 2024: [Colossus](https://en.wikipedia.org/wiki/Colossus_(supercomputer)) in Memphis, [Stargate](https://en.wikipedia.org/wiki/Stargate_LLC) in Abilene, Meta’s Hyperion in Richland Parish (32.48, −91.63, from its Wikipedia page) and Microsoft’s Fairwater in Mount Pleasant, Wisconsin.
  - Matters: “every dish, every telescope, every data center” names real things, and each lights where it stands.
  - Used: Meeting the Mind, `game/lib/game/machines.ts`. Places are to the nearest town. Which ones are on the list is ours.

### Simulation mode: the universe we can see, 2026-11-01

`/sim` opens at the edge of what we can see and dives in through the galaxies round us to ours (`game/lib/sim/tour.ts`, `game/lib/drift.ts`).

- **[Huchra et al. 2012, The 2MASS Redshift Survey](https://arxiv.org/abs/1108.0669)** · Published, ApJS 199, 26. VizieR J/ApJS/199/26, retrieved 2026-11-01.
  - 44,599 galaxies brighter than K = 11.75 across 91% of the sky, each with its speed away from us. The Milky Way's dust hides a band along its plane.
  - Matters: the deepest map of real galaxies that covers the whole sky.
  - Used: the dots of the opening's first two stops, 43,463 of them, placed by `scripts/prepare-2mrs.py` at their speed over H0. Galaxies slower than 300 km/s are left out, since their own motions rule there and the Local Volume Database places them.
- **The Hubble constant** · split. [Planck 2018](https://arxiv.org/abs/1807.06209) gives 67.4 km/s per Mpc from the early universe. [Riess et al. 2022](https://arxiv.org/abs/2112.04510) give 73.0 from the distance ladder.
  - Used: 70, between them, the user's pick 2026-11-01. It moves every survey galaxy by under 5%.
- **[Tully et al. 2014, The Laniakea supercluster of galaxies](https://arxiv.org/abs/1409.0880)** · Published, Nature 513, 71. Our supercluster, about 160 Mpc (520 million ly) across, about 100,000 large galaxies, its flows converging on the Great Attractor. Used: the Our corner of it stop's words.
- **The observable universe** · Reference, from Planck 2018's cosmology. Its edge is about 46.5 billion ly away in every direction, measured today. Used: the opening's sphere and words.
- **[ESA and the Planck Collaboration 2018, the cosmic microwave background, equirectangular](https://sci.esa.int/web/planck/-/60505-planck-s-cosmic-microwave-background-equirectangular-projection)** · Data image, Planck Legacy release, retrieved 2026-11-01.
  - The whole sky's first light, the afterglow of the young universe, its warm and cool patches where matter was a little denser or thinner, in galactic coordinates.
  - Used: painted on the far side of the opening's edge sphere, faint, behind the galaxies. `assets/planck_cmb.jpg` is the original shrunk to 1600 × 800. Credit ESA and the Planck Collaboration.
- **The cosmic web on the Our corner of it stop** · Reference, 2026-11-02. Labels at four places, each by its sky position and a rounded distance: the Virgo Cluster (54 million ly), the Great Attractor at the Norma Cluster (about 220 million ly), the CfA2 Great Wall through the Coma Cluster (about 320 million ly), and the Local Void ([Tully et al. 2008](https://arxiv.org/abs/0705.4139)), whose middle is placed roughly, about 75 million ly toward Aquila. Its edges are not sharp, so the label is ours.
- **[Connor et al. 2025, A gas-rich cosmic web revealed by the partitioning of the missing baryons](https://pweb.gws.cfa.harvard.edu/news/new-gps-intergalactic-medium-astronomers-have-found-home-address-universes-missing-matter)** · Published, Nature Astronomy, June 2025. Read through the CfA release. From fast radio bursts, about 76% of ordinary matter is in the thin gas between galaxies, about 15% in galaxies' halos, the rest in stars and cold gas. Used: the Our corner of it card, most of the atoms are thin gas strung between galaxies.
- **What the universe is made of** · Reference, Planck 2018: about 68% dark energy, 27% dark matter, 5% ordinary matter. Used: the same card's dark matter no one has seen.
- **The Local Group** · the Local Volume Database's places and distances for Andromeda, Triangulum, the Magellanic Clouds, NGC 6822, IC 1613 and WLM, labeled on the Our Local Group stop, rounded.
- **The rest of the universe, drawn** · ours, 2026-11-01. Past the survey's 2.5 billion ly, 36,000 faint dots fill the sphere, half lumped about 900 random clusters, half spread between, thinning toward the edge, where we see back to before the first galaxies. Labeled “drawn” on the map. It stands for the hundreds of billions of galaxies no survey has placed, so the whole universe reads as full and the mapped part as small.
- **[Lauer et al. 2021, New Horizons' cosmic optical background](https://arxiv.org/abs/2011.03052)** · Published, ApJ 906, 77. The dark sky past Pluto leaves room for a few hundred billion galaxies, not the two trillion of Conselice et al. 2016. Used: “hundreds of billions more.”
- **[Voyager 1 at one light-day](https://iflscience.com/its-official-voyager-1-will-cross-the-1-light-day-threshold-on-november-18-2026-82733)** · News, checked 2026-11-01 by search summary. NASA said on 2026-06-17 that Voyager 1 crosses one light-day from Earth, 173.14 AU, on November 18, 2026, the first craft to. Used: the Our Sun, today stop, “about one light-day out.”
- **Where Voyager 1 is drawn, 2026-11-10** · Reference. [NASA, Voyager 1 enters interstellar space](https://science.nasa.gov/missions/voyager-program/voyager-1/) puts the heliopause crossing on 2012-08-25 at about 121.6 AU, and the craft runs out at about 17 km/s, 3.57 AU a year, toward RA 17h 15m, Dec +12.4° (TheSkyLive, logged above). One light-day is 173.14 AU.
  - Used: the Our Sun, today stop stands back to a light-day, with a ring in the ecliptic at 173.14 AU and Voyager 1 drawn at its distance for the date, about 172 AU in November 2026, named on the map. `game/lib/drift.ts`, `game/lib/sim/tour.ts`.
- **Laniakea's fall, drawn, 2026-11-10** · ours, from Tully et al. 2014 above. On the Our corner of it stop a few hundred faint motes drift toward the Great Attractor's place and fade, so the flow the card describes shows. The motes are a drawing of the flow's direction, not measured galaxies: the real peculiar velocities are a few hundred km/s and would not show at any pace we could watch.
- **Our nearest stars' light, 2026-11-10** · ours. On the Our nearest stars stop, light leaves Sol along every line at once and lands on each star in turn at a second and a half a light-year, so Proxima's lands in six seconds and Ross 248's in fifteen, and each star flares as it lands. The lines are to scale as before.

### Neighbor galaxies against ours, 2026-10-30

Gathered for a future game step: how each neighbor differs from the Milky Way, for Reach’s galaxy cards. Not used yet. The game now shows only the drift and one line per galaxy on Reach’s map.

- **[Licquia and Newman 2015](https://arxiv.org/abs/1407.1078)** · Published, ApJ 806, 96.
  - The Milky Way holds 6.08 ± 1.14 × 10¹⁰ Suns of stars and forms 1.65 Suns of stars a year.
- **[Tamm et al. 2012](https://arxiv.org/abs/1208.5712)** · Published, A&A 546, A4.
  - Andromeda holds 1.0 to 1.5 × 10¹¹ Suns of stars, about twice ours.
- **[McConnachie 2012](https://arxiv.org/abs/1204.1562)** · Published, AJ 144, 4. The standard table of Local Group galaxies.
  - Stellar masses assume one Sun of mass per Sun of light, so they can run low by up to about two. Mean stellar [Fe/H] for the Clouds, M32, NGC 205 and IC 10.
- **[Kirby et al. 2013](https://arxiv.org/abs/1310.0814)** · Published, ApJ 779, 102. Mean stellar [Fe/H] for NGC 6822, IC 1613 and WLM, as LVDB v1.1.1 adopts them.
- **[Local Volume Database v1.1.2](https://github.com/apace7/local_volume_database/releases)** · Data, released November 4, 2026. Release notes read 2026-11-07.
  - Adds six systems, among them rubin-gc1, Fornax 7, centaurus_c and m_083-dw14. Updates about 250 systems’ distances, metallicities, structure and classes. Adds star formation histories for 92. Moves ultra-compact dwarfs to gc_other. The notes say they are incomplete.
  - Matters: the project pins v1.1.1 in data/galaxy-sources/README.md. Diff the ten pinned objects, then rerun scripts/prepare-galaxies.py.
  - Used: not yet.
- **[Sakowska et al. 2026, Andromeda XXXVI](https://www.aanda.org/10.1051/0004-6361/202660151)** · Published, A&A, June 2026, [arXiv 2603.28492](https://arxiv.org/abs/2603.28492). Search summary. A new ultra-faint satellite of Andromeda about 119 kpc out in projection, found by an amateur in PAndAS images. The LVDB v1.1.2 notes don’t name it.
- **Andromeda and Triangulum, distance and mass, rechecked 2026-11-07** · No 2026 total-mass or distance measurement found, search summary. The range stays about 4.5 × 10¹¹ to 3 × 10¹² Suns.
- **[Bender et al. 2005](https://arxiv.org/abs/astro-ph/0509839)** · Published, ApJ 631, 280. Andromeda’s black hole is 1.4 × 10⁸ Suns, about 30 times ours.
- **[Verolme et al. 2002](https://arxiv.org/abs/astro-ph/0201086)** · Published, MNRAS 335, 517. M32’s black hole is 2.5 ± 0.5 million Suns.
- **[Gebhardt et al. 2001](https://arxiv.org/abs/astro-ph/0107135)** · Published, AJ 122, 2469. Triangulum’s center holds under 1,500 Suns of black hole, so perhaps none.
- **[D’Souza and Bell 2018](https://www.nature.com/articles/s41550-018-0533-x)** · Published, Nature Astronomy 2, 737. I read the press coverage.
  - Andromeda swallowed a galaxy of about 2.5 × 10¹⁰ Suns about 2 billion years ago. M32 may be its stripped core.
- **Textbook and well-known results, not reread:** the Milky Way’s last large merger about 10 billion years ago ([Helmi et al. 2018](https://arxiv.org/abs/1806.06038)), the Large Cloud on its first pass ([Besla et al. 2007](https://arxiv.org/abs/astro-ph/0703196)) and falling in within about 2.4 billion years ([Cautun et al. 2019](https://arxiv.org/abs/1809.09116)), Andromeda’s slow star formation, and IC 10 as the Local Group’s only starburst.

## Builds we lack

Gathered 2026-10-27 by three research agents, for builds people discuss that v2 doesn’t offer. Reddit was out of reach of our tools, so each build is checked against papers and studies. Numbers marked *ours* are this project’s arithmetic. Prices are samples, not yet in [calcs/early_game.py](calcs/early_game.py). Used: not yet, unless stated.

### Lift without rockets

- **[Edwards 2003, Space Elevator, NIAC Phase II](https://NSS.org/wp-content/uploads/2017/07/2003-Space-Elevator-NIAC-phase2.pdf)** · Study. Full text read.
  - 13 t payloads, about 1 kt a Year, $6.5B technical cost, “operational in 15 years for $10B”. Laser power beaming from 200 kW to 1 MW.
  - The ribbon needs about 100 GPa in usable form.
  - The first ribbon: 8 inches wide, thinner than paper, raised on four rockets and thickened by climbers. Reread 2026-10-28: the report gives no mass for it. The 18 t on [Wikipedia](https://en.wikipedia.org/wiki/Space_elevator) is uncited.
  - Matters: *ours,* 1 kt a Year is 2.5% of Earth’s rocket lift. Its worth is cost and reach, not volume.
- **Tether materials, 2018 to 2026** · Published, abstracts and summaries only.
  - [Bai et al. 2018](https://www.nature.com/articles/s41565-018-0141-z), Nature Nanotechnology: centimetre bundles of perfect nanotubes pass 80 GPa. None scaled past centimetres.
  - [Nature Communications, July 2026](https://www.nature.com/articles/s41467-026-75150-1): the best long fibre found holds 12.5 GPa under slow load. A [2024 result](https://www.researchgate.net/publication/381581169_Carbon_nanotube_fibers_with_dynamic_strength_up_to_14_GPa) of 14 GPa is fast load, 8.2 GPa slow.
  - [ISEC 2025 newsletters](https://www.isec.org/2025-newsletters), Preliminary: ISEC now backs graphene laminate. Its own study finds the bond between layers about 35 times too weak to grip a climber.
  - Matters: *ours,* real fibre is about 8 times short. An Earth elevator needs a material breakthrough first.
- **[Pearson, Levin, Oldson and Wykes 2005, Lunar Space Elevators, NIAC Phase I](http://www.niac.usra.edu/files/studies/final_report/1032Pearson.pdf)** · Study. Full text read, a poor extraction.
  - Fibres that exist today work: M5 with a safety factor of 2 reaches 285 km of breaking height, against 275 km needed.
  - Through Earth-Moon L1, with solar climbers at 100 km/h: 584 t of lunar rock a Year to high Earth orbit.
  - [Wikipedia’s lunar elevator figures](https://en.wikipedia.org/wiki/Lunar_space_elevator) disagree, and Pearson stands by the NIAC numbers. Don’t use Wikipedia’s.
  - Matters: *ours,* about a thousandth of the mass driver’s 600 kt a Year. Cheap and early, not bulk.
- **[Penoyre and Sandford 2019, The Spaceline](https://arxiv.org/abs/1908.09339)** · Preprint. Abstract and press read.
  - A line from the Moon to near geostationary height, in today’s fibres. Press gives about 40 t.
  - Matters: a few launches could seed it from our 20 kt.
- **[Boeing HASTOL Phase II, 2001](https://www.slideshare.net/cliffordstone/hastol-jun01)** · Study. Slide text read.
  - A spinning tether 636 km long, 379 t in all, catches 5.5 t from a plane at Mach 10 and 100 km up.
  - [Phase I slides](https://www.slideshare.net/slideshow/bogar-nov99/38510101) give other masses, up to about 3,000 t. The sources conflict.
  - [Hoyt, NTRS 19980202363](https://ntrs.nasa.gov/citations/19980202363), abstract: rock coming back from the Moon balances the tether’s momentum, so traffic needs almost no fuel. NASA’s [MXER](https://webarchive.library.unt.edu/eot2008/20080921131450/http://www.nasa.gov/centers/marshall/pdf/115871main_MXER_TS.pdf) program, which reboosts by current in the tether, ended in the mid-2000s.
  - Matters: it pairs with the mass driver’s rock. It needs a hypersonic plane.
  - Cost, searched 2026-10-28: no price per kg in either Boeing report we can read. Secondary sites give $300 to $1,000 a kg to transfer orbit, uncited. Unverified, so unused.
- **[Birch 1982, Orbital Ring Systems and Jacob’s Ladders I](https://nss.org/wp-content/uploads/Orbital-Rings.pdf)** · Published, JBIS 35. A scan read, poor OCR.
  - Lift to escape speed costs 62 MJ a kg. One table reads 7.9 t a metre for a full ring, about 316 Mt *ours*, but the OCR is uncertain.
  - [Wikipedia](https://en.wikipedia.org/wiki/Orbital_ring), uncited: 180 kt to start, then 1,000 times that within a year. Part II below confirms both.
  - Matters: *ours,* the seed is 9 times our whole orbital stock. It needs the Moon’s rock first. No part has been tested.
- **[Birch 1983, Orbital Ring Systems and Jacob’s Ladders II](https://www.orionsarm.com/fm_store/OrbitalRings-II.pdf)** · Published, JBIS 36, 115 to 128. A clean retyped copy, read page by page 2026-10-27. All prices in 1975 dollars.
  - The full ring: 1.8 × 10¹¹ kg, 180 Mt, mostly slag from the Moon, with steel and aluminium cables.
  - The seed ring: 1.8 × 10⁸ kg, 180 kt, 4 kg a metre, holding 20 ladders.
    - Each ladder lifts 300 kg a second, so the seed lifts the full ring’s mass in about a year.
    - Energy to orbit by ladder: 9 kWh a kg.
    - The seed, its ladders and the full ring’s materials: $15B, his eq. 25.
  - From the Moon: a lunar ring and a 0.4 kg a metre light ring, then the full ring in Years 7 and 8.
  - The partial ring: an arc 1,653 km long between Abemama and Canton Island in the Pacific, 385 km high at its peak.
    - An aluminium cable of 0.25 kg a metre, 1.4 kt in all, laid on the sea from a drum and raised by hydrogen balloons.
    - 120 MW lifts 1 kg a second, about 32 kt a Year. A mature arc lifts 100 kg a second on 3 GW.
    - Birch prices it at $90M and four years. He calls the power price the most uncertain part.
  - Matters: *ours,* the full ring lifts about 190 Mt a Year, 300 times the Mass Driver. The partial ring needs no Moon.
  - Safety, his section 5: a broken ring has lost the loads that held it down, so it rises to a higher orbit and takes thousands of years to decay. Only skyhooks and ladders can fall, into guard zones. A load dropped from a skyhook can tear the rings unless riders hold them to one path.
  - A meteoroid cuts a 300 km Kevlar ladder about once in 14,000 years, 150,000 if hollow, 600,000 with spare strands.
  - Matters: *ours,* the danger is below the hooks, not the whole ring falling. The Mind says so.
- **[Birch 1983, Orbital Ring Systems and Jacob’s Ladders III](https://www.orionsarm.com/fm_store/OrbitalRings-III.pdf)** · Published, JBIS 36, 231 to 238. A clean retyped copy, read page by page 2026-10-28.
  - Uses, not safety. A ring is no radio source: it covers about a millionth of the sky, so Earth’s noise comes back about 60 dB down.
  - Power transport rings could bring 10¹³ W down from orbit at about 80%, against about 50% by microwave beam.
  - Moon rock sent down ladders gives back about 15 kWh a kg as it falls. Skyhooks can hold platforms fixed over one place, 300 km up.
  - Blue skies: rings stacked to geostationary height, rings round the Sun, and shells of rings round planets or stars.
  - Matters: *ours,* a ring adds almost nothing to the hum a neighbor hears. Its future uses fit late Power from Orbit and megastructures.
  - Used: the Orbital Ring, a build since 2026-10-28, after the Mass Driver, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#build-times) and `game/lib/game/plan.ts`. The partial ring is set aside.
- **[Lofstrom, Launch Loop](http://launchloop.com/ShortIntro)** · Preliminary, the author’s page, edited 2022. Full text read.
  - A rotor at 14 km/s holds a track 80 km up over 2,000 km of ocean. 5 t craft reach 11.1 km/s. 400 t an hour, up to 3.5 Mt a Year.
  - [Wikipedia’s summary](https://en.wikipedia.org/wiki/Launch_loop): a first loop of about $10B lifts 40 kt a Year at about $300 a kg.
  - Lofstrom says its sideways stability “can be unstable”, and he is “still working on” it.
  - Matters: *ours,* about 18 kt of rotor and 7 GW, a small share of the grid. Control, not power, is the limit. A failure frees about 2 PJ.
- **[Lofstrom 2009, The Launch Loop, a low cost Earth-to-high-orbit launch system](http://launchloop.com/slides/launchloop.pdf)** · Preliminary, his 2009 Space Elevator Conference revision of AIAA 85-1368. Full text read 2026-10-28. The 1985 original is not online.
  - Its own crude parts list: $572M, “really old numbers”. He assumes $2B in all.
  - Early: 26 kt a Year on 500 MW at 30% use, about $85 a kg. Later: 750 kt a Year on 4 GW, $9B, about $3 a kg. The basic loop tops out at 3.5 Mt a Year.
  - A 5 t craft to near escape speed takes 735 GJ from the rotor. 80 an hour needs 17 GW.
  - A failure dumps 1.5 PJ, most of the rotor into the sea, so loops “must not be constructed near populated areas”. Fragments that escape orbit the Sun for ages.
  - He writes it “may prove impractical because of instabilities, expense, or political obstruction”.
  - Matters: *ours,* it would rival the Launch Tunnel and Orbital Ring. Still set aside for its open stability question.
- **[Philip Swan 2023, The Techno-Economic Viability of Actively Supported Structures](https://www.project-atlantis.com/wp-content/uploads/2023/07/TetheredRingPaper.pdf)** · Published, an IEEE conference, 2023. Abstract, costs and conclusions read 2026-10-28.
  - A Tethered Ring: a ring tube 32 km up and 33,800 km round, held by tethers to the ground and by a magnetically confined mass stream inside it.
  - Tube 67 kg a metre and terminus 30 kg, about 3 Mt in all, *ours* from his figures. Made only from materials mass-produced today.
  - It carries a stratospheric transit line, and a launcher whose craft leave at up to 15 km/s.
  - His levelized price: $12.45 a kg to nearby worlds, over 1.5 Mt of payload. Nothing built.
  - Not the Peter Swan of the space elevator consortium: our earlier gap named the wrong Swan.
  - Matters: *ours,* a ground-tethered cousin of the orbital ring, Earth-built. Weighed and set aside: the Orbital Ring and Launch Tunnel already cover lift.
- **[Powell, Maise and Rather 2010, StarTram](https://startram.com/wp-content/uploads/2020/12/StarTram2010.pdf)** · Preliminary, a conference paper. Full text read.
  - Gen-1, cargo only: a 110 km vacuum tunnel up a mountain, craft out at 8.78 km/s, 35 t payloads, 30 g. 128 to 150 kt a Year, $20B to build, about $50 a kg, a 300 MW plant.
  - Gen-2 carries people, $67B, and needs newer technology.
  - The window that keeps air out of the tunnel is untested.
  - Matters: *ours,* 3.75 times Earth’s rocket lift, as a ground build that spends no matter.
  - Used: the Launch Tunnel, a build since 2026-10-27, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#build-times) and `game/lib/game/plan.ts`. The Andes site is Cayambe, ours.
- **SpinLaunch** · Preliminary, press.
  - [Ten suborbital tests](https://space.com/spinlaunch-aces-10th-suborbital-test-launch) from a 33 m spinner, 2021 to 2022, with payloads at 10,000 g. None reported since.
  - [The orbital plan](https://en.wikipedia.org/wiki/SpinLaunch): 200 to 400 kg at 2.2 km/s, then a rocket stage. Slipped to 2027 or later.
  - [Via Satellite, 30 September 2026](https://www.satellitetoday.com/finance/2026/09/30/meridian-space-to-separate-spinlaunch-business-ahead-of-first-satellite-launch/): its satellite arm spun out and flies on SpaceX. No orbital spinner plan is mentioned.
  - Matters: little lift from Earth. On the airless Moon it is a rival to the mass driver.
  - Rechecked 2026-11-07: no orbital accelerator and no new test. Launch loop, StarTram and elevator materials: nothing new.

Sample prices.
- *StarTram Gen-1:* a ground build, 12 Years, no matter, +140 kt a Year of hard cargo. The best lift any study offers before 2060.
- *Lunar elevator:* 10 Years, 40 t, +0.6 kt a Year. Needs a Moon base. It works in today’s fibres.
- *Tether in orbit:* 8 Years, about 400 t, a few kt a Year. Needs a hypersonic plane.
- *Launch loop:* a ground build, 12 Years, +40 kt a Year, growing to Mt. A thought share for its control is a natural hook.
- *Orbital ring:* 20 Years after the mass driver, 180 kt to start, Mt a Year once grown.
- *Earth elevator:* waits on a 100 GPa material that no one has made.
- *Spin launcher:* best as a Moon build, against the mass driver.

### Beamed power, planetary defense, a crater dish

- **[Rodgers et al. 2024, NASA OTPS, Space-Based Solar Power](https://www.nasa.gov/wp-content/uploads/2024/01/otps-sbsp-report-final-tagged-approved-1-8-24-tagged-v2.pdf)** · Study. Full text and [slides](https://ntrs.nasa.gov/api/citations/20240008752/downloads/SBSP%20presentation%20slides%20for%20public%20shortened.pdf) read.
  - Two designs near 2 GW. RD1: 5,900 t, assembled in 7.4 years. RD2: 10,000 t, in 12.6 years.
  - *Ours,* about 13% of sunlight reaches the grid. A ground antenna 6 km across.
  - $0.61 a kWh, against $0.02 to $0.05 for ground renewables. Launch is over 70% of the cost.
  - Matters: *ours,* about 2.9 kt a GW, so a fifth more of 24 TW takes about 14 Mt. That checks our Power from Orbit at about 10 Mt. It has to be built from the Moon’s rock.
- **[Frazer-Nash 2022, for ESA](https://www.fnc.co.uk/media/myuhgjfg/space-based-solar-power-executive-summary.pdf)** · Study. Executive summary read.
  - 18 years in four steps: ground test, 40 MW, 500 MW, full scale. Assembly and upkeep in orbit rated TRL 3.
  - Matters: a real ladder of steps the build could follow.
- **Space solar status, 2023 to 2026** · Preliminary, press.
  - [Caltech’s MAPLE, 2023](https://lindecenter.caltech.edu/news/in-a-first-caltechs-space-solar-power-demonstrator-wirelessly-transmits-power-in-space): beamed power in orbit and was detected on a Pasadena roof. Milliwatts.
  - [ESA ended SOLARIS in 2024](https://www.euronews.com/2025/10/29/solar-energy-in-space-reality-or-science-fiction-euronews-tech-talks), the technology “too immature”.
  - [Space Solar’s CASSIOPeiA](https://curationcorp.com/blog/space-solar-set-to-deliver-space-based-solar-power-to-iceland-by-2030): 2,000 t for 2 GW, a third of NASA’s mass a GW. A 30 MW plant aimed at 2030. Summary only.
  - [China’s plan](https://interestingengineering.com/chinas-orbital-solar-power-station): 10 MW by 2035, 2 GW by 2050. JAXA’s OHISAMA, about 1 kW, slipped to fiscal 2026. Summaries only.
  - Matters: no agency has committed to a full plant as of 2026.
  - Rechecked 2026-11-07, press and search summaries:
    - OHISAMA has not launched. Its rocket, Space One’s Kairos, failed its third flight in March 2026 ([Space.com](https://www.space.com/space-exploration/private-spaceflight/japan-startup-space-one-kairos-third-launch)). One explainer says OHISAMA rides flight 5, unconfirmed.
    - Aetherflux, renamed Cowboy Space in May 2026, launched Reason-1 on Transporter-18 on October 1, 2026, with a kilowatt-class infrared laser. No beaming result yet ([Highways Today](https://highways.today/2026/10/01/cowboy-space-orbital-power-beaming/)).
  - Rechecked 2026-12-01, search summaries: no beaming result from Reason-1. OHISAMA and Kairos have not flown. Star Catcher’s Protostar, on the same launch, beams power between satellites, and has no result yet either ([Via Satellite](https://www.satellitetoday.com/space-economy/2026/09/28/star-catcher-gets-ready-for-next-protostar-mission-on-spacex-transporter-18/)).
    - China ran a ground test in May 2026, about 1.18 kW over more than 100 m. Its roadmap now reads a megawatt-class demo in orbit by 2030 and gigawatt-class by 2050 ([pv magazine](https://www.pv-magazine.com/2026/05/20/china-conducts-first-experiments-for-space-based-solar-power-plants/)). This differs from the 10 MW by 2035 above. Neither is a commitment.
    - UK: a Space Energy Initiative white paper, August 2026, asks the government to co-fund an orbital demonstrator ([SmallSat News](https://smallsatnews.com/2026/08/17/space-energy-initiative-calls-for-uk-co-funding-of-orbital-solar-power-demonstrator/)). CASSIOPeiA’s demo craft is about 70.5 t, and the full design 2,000 t, as above. Caltech: nothing new.
    - Matters: still no plant committed. The first beams from orbit are watts to a kilowatt.
- **[Cheng et al. 2023, DART’s push](https://arxiv.org/abs/2303.03464)** · Published, Nature 616, 457. Abstract read.
  - A 580 kg craft at 6.14 km/s cut Dimorphos’s orbit by 33 minutes. Debris thrown off gave 2.2 to 4.9 times the craft’s own push.
  - Challenged 2027-01-01, not superseded: a preprint, Song et al. 2026, reads the push from the debris cloud instead and gets 2.13 ± 0.19, below this range. See Monthly recheck, 2027-01-01. Hera’s mass will decide.
  - Matters: kinetic impact works. A push of mm/s needs years of warning.
- **Planetary defense, other sources** · Summaries only.
  - [NEO Surveyor](https://arxiv.org/pdf/2310.12918): a 50 cm infrared telescope at L1, launch about 2027. Two thirds of asteroids over 140 m in 5 years, about 90% in 10 to 12.
  - [Rubin’s warning, arXiv 2601.16255](https://arxiv.org/pdf/2601.16255): median about 1,218 days for impactors over 140 m, about 106 days for 50 to 140 m.
    - Published since: AJ 171(5), May 1, 2026, [doi 10.3847/1538-3881/ae5936](https://doi.org/10.3847/1538-3881/ae5936), search summary. That summary gives a 106-day median for all discovered impactors, and about 39% of large ones found more than a year ahead. Our split by size may be a misreading. See To check.
  - NEO Surveyor rechecked 2026-11-07, search summary ([SpacePolicyOnline](https://spacepolicyonline.com/?p=81066)): no earlier than September 2027, committed by June 2028, on Falcon 9. A May 2026 report warns of slip from launch slots.
  - [A Bennu-class asteroid](https://ntrs.nasa.gov/api/citations/20200007713/downloads/20200007713.pdf) with 10 years’ warning takes 34 to 53 impactors.
  - [Lu and Love 2005](https://arxiv.org/abs/astro-ph/0509595), Nature: a 20 t craft hovering near an asteroid tows it by gravity, over years.
  - [Moore et al. 2024](https://www.sci.news/physics/x-ray-asteroid-deflection-13281.html), Nature Physics: X-rays from Sandia’s Z machine pushed silica targets to 70 m/s. A stand-in for a nuclear push.
  - [Hera](https://www.esa.int/Space_Safety/Hera/ESA_s_Hera_targets_early_arrival_at_Didymos_asteroids) reaches Didymos in November 2026. *Arrived* November 5, 2026, with a first close image from about 60 km. It first resolved the two bodies on October 18 from about 1,280 km ([ESA](https://www.esa.int/Space_Safety/Hera/First_light_Hera_resolves_two_asteroids_instead_of_one), search summary, [TechTimes](https://www.techtimes.com/articles/330121/20261105/esa-hera-reaches-asteroid-didymos-first-close-image-shows-side-dart-never-photographed.htm), read, press). No Dimorphos mass yet. Radio science measures it, and the full push factor comes after close operations, which run at least through June 2027. Detailed images of both bodies are due November 25. DART’s 3.6, range 2.2 to 4.9, stands for now. RAMSES passed critical design review February 6, 2026, and OHB Italia signed an €81.2M contract February 10 ([ESA](https://www.esa.int/ESA_Multimedia/Images/2026/02/Ramses_contract_signature_10_February_2026)). JAXA and ESA agreed May 8, 2026: JAXA gives an H3, the solar array and the thermal imager. Launch is spring or October 2028 by source. Apophis passes April 13, 2029, and OSIRIS-APEX meets it after. Search summaries. [RAMSES](https://en.wikipedia.org/wiki/Ramses_(spacecraft)) and [OSIRIS-APEX](https://svs.gsfc.nasa.gov/20414) meet Apophis in 2029.
    - Checked 2026-12-01: [ESA, November 25, 2026](https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-reveals-stadium-sized-asteroid-crater-left-after-spacecraft-impact), read, press. DART left a crater “the size of a sports stadium” across the whole width of Dimorphos, which is now “tumbling wildly in its orbit”. The rest of its face looks as it did in 2022. Hundreds of boulders a few metres across orbit the pair. No mass and no push factor yet, so 3.6 stands. Hera closes to about 13 km in December 2026 and releases its two small craft, Juventas and Milani, in January 2027. First images from 60, 56 and 28.5 km: [DLR, November 12, 2026](https://www.dlr.de/en/latest/news/2026/hera-spots-its-target-a-first-glimpse-into-the-study-of-the-didymos-binary-asteroid-system), read by the agent.
  - Matters: by Year 0 Earth knows nearly every large asteroid. Defense is a cheap build that matters only if a rock comes.
- **[Bandyopadhyay et al., Lunar Crater Radio Telescope, NIAC Phase II](https://ntrs.nasa.gov/citations/20250001334)** · Study. Full text read, mass tables not.
  - A wire dish 350 m across in a 1.3 km crater, 4.7 to 47 MHz. Reflector 415 kg, receiver 90 kg. About $2.6B with its lander.
  - [Not a flight mission as of 2026](https://newspaceeconomy.ca/2026/09/30/what-is-nasas-lunar-crater-radio-telescope-and-will-it-ever-be-built/).
  - Matters: a tonne-class dish that opens the sky below 30 MHz, which Earth’s air blocks.
- **Other far-side radio works** · Abstracts and summaries.
  - [FARSIDE, Burns et al. 2019](https://arxiv.org/abs/1911.08649): 128 antennas over 10 km, 0.15 to 40 MHz, one landing.
  - [LuSEE-Night](https://arxiv.org/pdf/2407.07173): 128 kg, 0.1 to 50 MHz, on [Blue Ghost Mission 2](https://fireflyspace.com/blue-ghost-mission-2), landing spring 2027. *Superseded 2026-11-07:* Firefly’s [mission page](https://fireflyspace.com/missions/blue-ghost-mission-2/) says no earlier than 2027, and trackers list 2027 TBD. A BNL talk in July 2026 said early 2027, search summary. So no earlier than 2027.
  - [China’s Hongmeng](https://tianlai.bao.ac.cn/meeting/2023/files/7170_xuelei_chen.pdf): 9 craft in lunar orbit. No launch confirmed. Rechecked 2026-11-07: no current date. Old targets were 2026 (2023 press) and 2028 (2019). Chang’e-7 missed its August 2026 window and may slip to 2027, search summary. It carries no radio telescope.
  - Matters: a small first step before our Far-Side Array’s 1 Mt.

Sample prices.
- *A space solar pilot:* 8 Years, about 6 kt, 2 GW. A step toward Power from Orbit, which keeps its price.
- *Asteroid watch and impactor:* the watch is real by Year 0. An impactor is under 1 t and a Year’s flight.
- *A crater dish:* 3 Years, 1 to 2 t landed *ours*. Opens the low radio sky, a step before the Far-Side Array.

### Other drives

- **[Ewig 2003, Mini-Mag Orion, in the IAA nuclear propulsion study](https://iaaspace.org/wp-content/uploads/iaa/Studies/nuclearpropulsion.pdf)** · Reference. Section read.
  - Small fission pellets crushed by a magnetic pinch, about 10,000 s. A 730 t ship carries 100 t at 100 km/s.
  - [Two shots on Sandia’s Z machine](https://flightglobal.com/nuclear-power-concept-revisited/47904.article) gave no measurement.
- **[Lenard and Andrews 2007, interstellar Mini-Mag Orion](https://iafastro.directory/iac/archive/browse/IAC-06/D2/8/4277/)** · Published, Acta Astronautica 61, 450. Abstract read.
  - A fission-fusion hybrid at 0.1 to 0.15 c. It brakes with a magnetic sail in the target star’s wind.
  - Matters: a rival to our fusion drive that pairs with the braking we already have. Never tested.
- **[Adams et al. 2020, PuFF](https://ntrs.nasa.gov/api/citations/20205009102/downloads/AIAA_ASCEND_2020_PuFF.pdf)** · Study. Full text read.
  - Pulsed fission-fusion, 5,000 to 30,000 s. About a month to Mars. No masses or cost given. No ignition found through 2026.
  - Matters: *ours,* about 0.2% of c. A solar system drive.
- **Fission fragment rockets** · Studies and papers.
  - [Werka et al. 2012, NIAC](https://ntrs.nasa.gov/api/citations/20160010095/downloads/20160010095.pdf), full text: 527,000 s and 43 N, from a 113 t engine at 1 GW. A crewed ship to Callisto, 303 t.
  - [Weed et al. 2023](https://www.frontiersin.org/articles/10.3389/frspt.2023.1197347/full), Published: an aerogel core, about 100 N a GW, a crewed Mars ship under 70 t, 75 days out.
  - [Gahl et al. 2023](https://www.frontiersin.org/journals/space-technologies/articles/10.3389/frspt.2023.1191300/full), Published: no one has built such a reactor.
  - Matters: *ours,* exhaust at 2 to 5% of c, but 0.01 c takes about 60 years of thrust. Too weak for a starship.
- **[Bickford, TFINER, NIAC Phase II 2025](https://www.nasa.gov/directorates/stmd/niac/niac-studies/tfiner-thin-film-isotope-nuclear-engine-rocket)** · Study. Abstract read.
  - Thin films of a decaying isotope, about 100 km/s from a few kg. The fuel’s half-life is 1.9 years.
  - Matters: a probe to the Sun’s focus in about 30 years, said at the [2026 NIAC Symposium](https://www.planetary.org/planetary-radio/2026-niac-symposium-part-2).
- **[Cohen et al. 2019, Direct Fusion Drive](https://w3.pppl.gov/ppst/docs/cohen2019jbis.pdf)** · Published, JBIS. Full text read.
  - A 5.3 t craft reaches 550 AU in 13 years at 479 km/s, on 3.2 t of deuterium and helium-3.
  - Alpha Centauri would take 350 to 500 years. The lab machine had made no fusion as of 2023.
  - Matters: a ride to the Sun’s focus, gated on a helium-3 source.
- **[Project Daedalus, 1978](https://en.wikipedia.org/wiki/Project_Daedalus)** and **[Swinney et al. 2025, Project Icarus review](https://bis-space.com/shop/product/jbis-078-05-0143/)** · Reference and Published, abstract.
  - Daedalus: 54,000 t, 50,000 t of fuel, 450 t of payload, 0.12 c, a flyby.
  - Icarus, ended 2023: mainly fusion could brake a large payload at a near star in under 100 years.
  - Matters: Daedalus checks our fusion drive’s 0.1 c. Icarus checks that braking is possible.
- **[Davoyan 2023, Pellet-Beam Propulsion, NIAC](https://www.nasa.gov/general/pellet-beam-propulsion-for-breakthrough-space-exploration/)** · Study. Abstract read.
  - A stream of laser-pushed grains above 120 km/s pushes a 1 t craft to 500 AU in about 15 years.
  - Matters: a use for the laser sail array that carries tonnes, not grams.

Sample prices.
- *Mini-Mag Orion to the stars:* 35 Years, 0.1 c with magnetic braking. A rival road to the fusion drive, untested.
- *A focus probe:* 15 to 20 Years, by direct fusion, a thin-film isotope drive, or a pellet beam. It reaches the Sun’s focus in 13 to 30 Years.
- *Fission fragment, PuFF and pulsed plasma:* fast in the solar system only. They speed outposts, not leads.
- *The fusion drive keeps its price.* Daedalus and Icarus support it.

### Fusion plants, 2026-10-28

- **[Commonwealth Fusion Systems, SPARC](https://en.wikipedia.org/wiki/SPARC_(tokamak)) and [ARC](https://www.ans.org/news/tag-cfs)** · Preliminary, press and the company.
  - SPARC’s first of 18 magnets went in January 2026. First plasma slipped from 2025 to 2027.
  - Rechecked 2026-11-07, search summary: first plasma still 2027, with Q over 1 to follow. A $1B raise in August 2026 is unverified.
  - Rechecked 2026-12-01, search summaries: first plasma still 2027. At the APS plasma meeting in early November 2026, CFS showed two routes to Q over 1, at full field or at about 8 to 9 T with better control (secondary report). Helion: nothing new. Orion is still aimed at 2028, and one summary quoting “by 2029” is unconfirmed. NIF: no new record.
  - ARC, 400 MW, is sited beside Dominion’s Chesterfield station in Virginia, for the early 2030s.
  - Matters: the first plants stand near our Year 0, so a fleet can start then.
- **[Helion, Polaris and Orion](https://techcrunch.com/2026/02/13/fusion-startup-helion-hits-blistering-temps-as-it-races-toward-2028-deadline/)** · Preliminary, press, February 2026.
  - Polaris reached 150 million °C on deuterium-tritium in early 2026, with no net electricity shown.
  - Orion, 50 MW for Microsoft by 2028, is widely doubted.
  - Matters: no plant had sold power by late 2026. Our Year 0 line, the first 100 MW plant near 2041, stands.
  - Rechecked 2026-11-07, press and search summaries ([Helion](https://www.helionenergy.com/)): Polaris has shown no net electricity. A $465M Series G closed in June 2026 at $15.5B. Orion in Malaga, Washington, is under construction for Microsoft. Sources give 2028 or 2029 for its power.
- **Fusion elsewhere, rechecked 2026-11-07** · Press and reports, search summaries.
  - ITER: no new slip. The 2024 baseline holds, research operations 2034, deuterium-tritium 2039. The sixth of nine sector modules went in July 28, 2026, ahead of schedule ([Engineering News](https://engineeringnews.co.za/article/international-thermonuclear-experimental-reactor-project-franca-update-2026-08-07)).
  - NIF: no record since April 2025, 8.6 MJ at a target gain of about 4.1. Optics damage limits shots. A 20% laser energy upgrade aims at 30 MJ ([LLNL annual report](https://annual.llnl.gov/sites/annual/files/2026-02/llnlannual25-3-national-ignition-facility.pdf)).
  - General Fusion reports a peak of about 600 million neutrons a second, a company claim. The industry raised a record $4.48B in the year to July 2026.
  - Matters: nothing moves the first plant past or before our Year 0 line.
- **Plant costs** · Studies, summaries read.
  - An [MIT thesis](https://dspace.mit.edu/handle/1721.1/157003) on a 350 MW ARC-class plant: $8,800 to $22,200 a kW overnight, $140 to $550 a MWh.
  - [MITEI 2024](https://energy.mit.edu/wp-content/uploads/2024/08/2024.09.12-MITEI-The-Role-of-Fusion-in-a-Decarbonized-Electricity-System-Summary-of-Findings-webinar.pdf) assumes $5,600 to $8,000 a kW in 2050. A [2026 Nature Energy paper](https://www.rinnovabili.it/wp-content/uploads/2026/04/s41560-026-02023-8.pdf) argues fusion’s learning rates are overestimated.
  - Matters: *ours,* 12 TW at any of these prices is tens of trillions of dollars, so its want is a sample.
- **[Abdou et al. 2021, Nuclear Fusion 61, 013001](https://ui.adsabs.harvard.edu/abs/2021NucFu..61a3001A)** · Published, abstract read.
  - A plant must start on tritium: about 11 kg for 3 GW of fusion at 2% burn, under 5 kg at 5%, about 1 kg per 100 MW.
  - Tritium from fission reactors is enough for ITER but maybe not beyond, [Pearson et al. 2018](https://oro.open.ac.uk/55293).
  - Matters: *ours,* new plants start on what the fleet breeds, so it grows by doubling, not all at once.
- **[France’s Messmer plan](https://worksinprogress.co/issue/liberte-egalite-radioactivite/)** · Secondary.
  - Reactors at work in France rose from 15 to 55 during the 1980s, the fastest nuclear build-out ever.
  - Matters: *ours,* a doubling about every five years, by one nation. Our whole Earth doubles every two.
- Used: Fusion Plants, a build since 2026-10-28, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#build-times), `calcs/early_game.py` and `game/lib/game/plan.ts`.

### A third home for our Mind, 2026-10-28

- **[Santana-Ros et al. 2022, Nature Communications 13, 447](https://ideas.repec.org/a/nat/natcom/v13y2022i1d10.1038_s41467-022-27988-4.html)** · Published, abstract and [press](https://noirlab.edu/public/news/noirlab2205) read.
  - 2020 XL5 is Earth’s second known trojan, after 2010 TK7. About 1.18 km wide at an assumed dark albedo of 0.06.
  - It stays at Earth’s L4, 60° ahead of us on our orbit, for at least 4,000 years, then escapes.
  - They weighed reaching it by rocket; we found no delta-v in what we read.
  - Matters: *ours,* the nearest rock that shares our orbit and stays. A vault there survives a strike on Earth and the Moon together.
- **[The Lunar Ark, Thanga et al. 2021](https://newatlas.com/space/lunar-ark-backup-plants-animals/)** · Preliminary, a conference concept, press read.
  - Frozen samples of 6.7 million species in lunar lava tubes, kept by robots, as a backup for Earth.
  - Critics note it shares the Moon’s fate in a large enough strike.
  - Matters: the idea behind our Moon Vault, and its weakness, which the Trojan Vault answers.
- **[Project Silica, Nature, February 2026](https://www.microsoft.com/en-us/research/?p=1161970)** · Published, Nature. Read through Microsoft’s summary and press, 2026-11-07.
  - Data written by femtosecond laser into ordinary borosilicate glass, the kind in cookware. A 120 mm by 2 mm piece holds about 4.8 TB by one report, 5 TB by another. Estimated to last more than 10,000 years.
  - The research phase is done. Writing and reading are still slow, and there is no product.
  - Matters: a real medium for an archive that outlasts its makers, which our vaults need.
- **DNA archives, 2026** · Preliminary, company plans and press. Read through search summaries, 2026-11-07.
  - [Biomemory](https://www.techradar.com/pro/we-intend-to-launch-our-first-end-to-end-commercial-dna-data-storage-solutions-before-the-end-of-2026-biomemory-outlines-its-dna-storage-roadmap-after-catalog-deal), after buying Catalog’s assets in March 2026, plans its first commercial DNA storage in the second half of 2026. Its DNA Card claims 50, 100 or 150 years. Rack appliances for data centers around 2030 to 2031.
  - [Atlas Data Storage](https://www.blocksandfiles.com/ai-ml/2025/05/06/twist-bioscience-launches-atlas-to-bring-dna-storage-to-market/1603664), spun out of Twist Bioscience with $155 million, aims to show 13 TB in a drop of liquid. Not shown yet.
  - The pasted note named Scality as a partner. Not confirmed here.
  - Matters: a second route to long archives. These are plans, not products.
  - Checked 2026-12-01, search summary only ([Dark Reading](https://darkreading.com/data-privacy/biomemory-launches-dna-shield)): Biomemory launched “DNA Shield” on October 15, 2026, a managed DNA storage service, with pilots running to mid-2027. The first product, as planned. Its data-center appliances are still about 2030.
- Used: the Trojan Vault, a build since 2026-10-28, after the Moon Vault, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#build-times) and `game/lib/game/plan.ts`. The map draws L4 in its true direction, 6 million km out.

### A rock coming, 2026-10-28

- **[Harris and Chodas 2021, Icarus 365, 114452](https://ui.adsabs.harvard.edu/abs/2021Icar..36514452H)** and **[NEOMOD, Nesvorný et al. 2023](https://arxiv.org/pdf/2306.09521)** · Published, abstracts and citing papers read.
  - Rocks of about 10 m and up strike every few decades. NEOMOD 2 counts three times fewer small ones than Harris and Chodas.
  - Rocks over 140 m: about a 4.5% chance of a strike this millennium, by a [2025 NEOMOD-based study](https://arxiv.org/html/2508.02418v2).
  - Matters: *ours,* with 9 in 10 over 140 m mapped by Year 0, that leaves about 0.45% a millennium. We use about 0.6 strikes a millennium for unmapped rocks of 50 to 140 m, a sample between Tunguska’s and Chelyabinsk’s rates.
- **DART, 2022** · Published, [Cheng et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/10115652) and [Thomas et al. 2023](https://arxiv.org/pdf/2303.02077).
  - It shortened Dimorphos’s orbit by 33 minutes. The rock thrown off pushed it 3.6 times harder than the craft alone.
  - Matters: our deflector is ten of these at a tonne each. The push a rock needs grows with its mass and shrinks with warning.
- **Tunguska, 1908, and Chelyabinsk, 2013** · Settled history.
  - Tunguska’s airburst flattened about 2,150 km² of forest. Chelyabinsk’s 20 m rock came from the Sun’s side, unseen.
  - Matters: *ours,* about 3 in 10 rocks come unseen, too late to push. A sample.
- Used: `game/lib/game/rocks.ts` and the Rock Deflector, a build since 2026-10-28, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#build-times). 12 of our 33 seeds send a rock in their first 1,000 Years.

### Strikes, screens and harm, 2026-10-28

Three research passes by agents, from abstracts and summaries, not full papers. Arithmetic marked ours is ours.

- **Relativistic bullets** · our arithmetic.
  - Kinetic energy (γ − 1)mc²: a tonne at 0.1c is 4.53 × 10¹⁷ J, 108 Mt. At 0.2c, 443 Mt.
  - Chicxulub was about 4.2 × 10²³ J: over 200,000 t at 0.1c. Boiling the oceans, about 10²⁸ J ([Sleep et al. 1989](https://ntrs.nasa.gov/citations/19900027793)): about 2 × 10¹⁰ t.
  - [Siraj and Loeb 2020](https://arxiv.org/abs/2002.01476), preprint, abstract: a sub-relativistic body dumps its energy high, into a hot plasma column. *Ours:* a 1 t slug 1 m wide stops above about 15 km, a 108 Mt high airburst.
  - [Hoang et al. 2017](https://arxiv.org/abs/1608.05284), ApJ 837:5, abstract: dust grains explode on a craft at 0.2c and erode it.
  - Used: lib/sim/conflict.ts, bullets of 1,000 t at 0.1c, about 110,000 Mt.
- **Seeing them coming** · [Yurtsever and Wilkinson 2015](https://arxiv.org/abs/1503.05845), preprint, full text.
  - A relativistic craft scatters the microwave background into THz to infrared light, visible red only near γ ≈ 700. No range given.
  - Matters: a bullet at 0.1c coasts dark to anything we can build. Screens must stand before a strike is known.
- **Seeing a launch** · our arithmetic, and [Zubrin 1995, via a 2022 technosignature review](https://arxiv.org/pdf/2206.00030), secondary.
  - A 1,000 t bullet with 61 kt of fuel at 1% g runs a jet of about 36 TW. If 1% shows as visible light, that is about magnitude 40 at 10 ly. Hubble reaches about 31, the largest planned telescopes about 36.
  - Its X-rays at 10 ly are about 10¹⁰ times below Einstein Probe’s floor. Within its own system, about magnitude 11 at 1 AU and 21 at 100 AU: plain to any watcher there.
  - Zubrin’s visible-light ranges of hundreds of light-years are for drives a million times stronger. The review notes no survey has seen fusion exhaust.
  - Used: a launch is news only to a watcher in its own system, and an impact only to its target or a craft standing there. 2026-10-28. Before, every watcher within 60 ly saw a launch.
- **Who strikes** · [Dam 2026, First Attack, Final Offensive](https://arxiv.org/abs/2609.12003), preprint, abstract.
  - An attacker never knows it has found everyone. Where a strike is easier to see than a hider is to find, every hunter striking is unstable and hiding is stable.
  - Used, then corrected 2026-10-28: strikes are not easy to see from afar, so Dam’s condition for hiding being stable fails here.
- **Pellet screens** · ours, from Whipple shield physics ([a hypervelocity impact review](https://pure.bit.edu.cn/en/publications/research-and-development-on-hypervelocity-impact-protection-using)).
  - A gram at 0.1c carries 4.5 × 10¹¹ J, far past what any solid survives. A grid 0.7 m apart always hits a 1 m bullet: 2 pellets a m².
  - 10 g pellets over 10 km: about 2,000 t. Spray spreads at about 50 km/s, so 4 million km out it is wider than Earth, and lands as about 3.5 kJ/m² high in the air.
  - Used: the Picket Yard and its screens, one a star, until 2026-10-31.
  - *Corrected 2026-10-31,* audit 2.1. A bullet can be aimed anywhere on Earth’s face, so a screen must cover it all, about 2.6 Gt. At 50 km/s the spray spreads only about 6,700 km in the 2 minutes it takes to cover 4 million km, about Earth’s size. So it lands as about 3.5 MJ/m², not 3.5 kJ/m². For 1% to land, the spray must spread to 10 Earth radii, which puts a screen near 0.4 AU at 30 km/s. The Picket Yard is retired.
- **Damage by energy** · [Toon et al. 1997](https://ntrs.nasa.gov/citations/19970030230), Rev. Geophys., summary; [Bardeen et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5594694), PNAS.
  - Under 10⁴ Mt, local. 10⁴ to 10⁵, global water vapor and ozone harm. 10⁵ to 10⁶, regional turns global. 10⁶ to 10⁷, too dark for photosynthesis.
  - Chelyabinsk about 500 kt, Tunguska 3 to 50 Mt by estimate.
- **What a disaster costs industry** · press and working papers.
  - Tohoku 2011 took about 40 GW from TEPCO, and Renesas’s fab 6 months to restore. Maria 2017’s grid took 11 months. A big cyclone cuts income per person 7.4% after 20 years, with no recovery to trend ([Hsiang and Jina](https://www.nber.org/system/files/working_papers/w20352/w20352.pdf)).
  - [Xia et al. 2022](https://publications.pik-potsdam.de/pubman/item/item_27336), Nature Food: 150 Tg of soot cuts crop calories about 90% in years 3 to 4.
  - TSMC held about 72% of foundry revenue in 2025, so a regional strike can take compute out of proportion.
  - Used, *ours:* lost share ((log₁₀ Mt − 1)/7)², won back over 2 × 10^(0.25(log₁₀ Mt − 1)) Years. From 10⁸ Mt no Mind lives on Earth.
- **Watching and catching probes** · [Einstein Probe](https://heasarc.gsfc.nasa.gov/docs/heasarc/missions/einstein_probe.html), [Cheng et al. 2023](https://www.nature.com/articles/s41586-023-05878-z), [Barbee et al.](https://ntrs.nasa.gov/api/citations/20205000654/downloads/Options%20and%20uncertainties%20in%20planetary%20defense%20Mission%20planning%20and%20vehicle%20design%20for%20flexible%20response.docx.pdf), [Lubin 2014](https://dspace.mit.edu/handle/1721.1/88427).
  - Einstein Probe’s wide-field telescope sees 3,600 deg² to about 2.6 × 10⁻¹¹ erg/s/cm² in 1 ks. *Ours:* with 3.5% of a terawatt flame in its band, about 0.7 AU in one look and 2 AU in a day. Six cover the sky, about 9 t and $1.5 billion.
  - *Ours:* braking at 1% g, a probe 2 AU out moves about 240 km/s, and about 54 km/s in its last 0.1 AU. A tonne meeting it wrecks it.
  - Interceptors take about 5 years to build. DE-STAR lasers of tens of GW reach only about 0.01 AU at 100 m.
  - THESEUS, the one wide X-ray mission proposed for the 2030s, was passed over for ESA’s M7 in 2026.
  - Used: the X-Ray Watch and the Interceptor.
- Used: [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#parity-what-a-neighbor-can-do-we-can-build), lib/sim/conflict.ts, lib/game/hits.ts.

### A strike seen from home, 2026-11-12

One research pass by an agent, 2026-11-12. Each entry says how much was read. Arithmetic marked ours is ours. What it settles: what a bullet of ours does to a world, and what we could see of it.

- **Where the energy goes.** Nothing is published for bodies of tonnes at 0.1 to 0.9 of light speed entering air. Two searches found none.
  - [Siraj and Loeb 2020, sub-relativistic meteors](https://arxiv.org/abs/2002.01476) · Preprint, full page read through an extraction tool. Bodies of 1 mm to 10 cm at a tenth of light speed slow and disperse where the air swept equals their mass. For 10 cm: 96% to shock, 4% to light, peaking in ultraviolet the air absorbs. The flash lasts a ten-thousandth of a second.
  - *Ours:* a 1,000 t ball is 4.3 m in radius, 17 t a m² against 10 t a m² of air. A rod end on is 100 to 200 t a m². So each reaches low air or the ground. The air a rod sweeps gives it 5 to 10% of its energy in its own frame, far more than it takes to vaporize. Whether it stays a narrow jet is not published.
  - [NIST PSTAR](https://physics.nist.gov/PhysRefData/Star/Text/PSTAR.html) · Reference data, queried. A proton’s range in air: 0.042 g a cm² at 5 MeV, 18.9 at 155 MeV, 471 at 1.2 GeV, against 1,030 of air. So a single nucleon stops in the air at all three speeds.
  - [Particle Data Group, dry air](https://pdg.lbl.gov/2024/AtomicNuclearProperties/HTML/air_dry_1_atm.html) · Reference data, page read. Nuclear interaction length 90.1 g a cm², radiation length 36.6.
  - [Glasstone and Dolan 1977, The Effects of Nuclear Weapons](https://archive.org/stream/effectsofnuclear1977unit/effectsofnuclear1977unit_djvu.txt) · Government reference, sections 2.150, 7.04, 7.80, 7.85 and 7.90 read. X-rays are absorbed within a few feet of sea-level air and escape only above about 30 km. An airburst below 100,000 ft gives 35 to 45% of its energy as heat and light. Peak power 3.18 W^0.56 kt a second at 0.0417 W^0.44 seconds, W in kt. 10³² molecules of nitric oxide a megaton.
- **The flash.**
  - [Collins, Melosh and Marcus 2005](https://articles.adsabs.harvard.edu/pdf/2005M%26PS...40..817C) · Published, Meteoritics and Planetary Science 40, 817. PDF text read, cited passages. A ground impact’s fireball radiates 10⁻⁴ to 10⁻² of its energy, 3×10⁻³ adopted, at 3,000 K, with a radius of 0.002 E^(1/3) m.
  - [Popova et al. 2013](https://doi.org/10.1126/science.1242642) · Published, Science. PDF read, cited passages. Chelyabinsk: 90 kt radiated of 590 kt, 7 ± 3% by video.
  - [Hueso et al. 2018](https://arxiv.org/abs/1804.03006) · Published, A&A 617, A68. Page read through an extraction tool. Flashes on Jupiter last 1 to 2 s, with 15 to 20% of the energy as light.
  - [Chapman 1996, Galileo’s view of the comet’s impacts](https://doi.org/10.1017/S0252921100115489) · Edited proceedings, PDF read. Fireballs lasted about a minute, cooling from about 8,000 K to 1,000 K.
  - [Madiedo et al. 2015](https://arxiv.org/abs/1503.05227) · Published, A&A. PDF read. Flashes on the Moon: 0.15 to 0.2% as light.
  - *Ours:* for 4.5×10²⁰ J the airburst rule gives 4×10¹⁷ W at 140 s, three orders past its data. Collins gives a 15 km fireball and 7×10¹⁵ W for 200 s. We take 3% over 200 s, 6.8×10¹⁶ W. Earth reflects 5.0×10¹⁶ W of sunlight.
  - Not opened: Brown et al. 2013 beyond its abstract, Melosh et al. 1990 beyond its abstract, Goldin and Melosh 2009.
- **Seeing one from afar.** No paper was found on one strike’s flash at a rocky world of another star.
  - [Flagg, Weinberger and Matthews 2016](https://arxiv.org/abs/1509.00872) · Published, Icarus. Page read through an extraction tool. The comet’s strikes on Jupiter as a model: flashes last seconds and are unlikely to be seen. Cool planets need giant telescopes or coronagraphs to a part in a billion.
  - [Stevens, Forgan and O’Malley-James 2016](https://arxiv.org/abs/1507.08530) · Published, Int. J. Astrobiology. PDF read, the nuclear section and its table. All Earth’s arsenal, 10¹⁹ J, is not seen as a flash past our own system. *Ours:* our bullet is 45 of those.
  - [Miller-Ricci et al. 2009](https://arxiv.org/abs/0907.2931) and [Lupu et al. 2014](https://arxiv.org/abs/1401.1499) · Published, ApJ. Pages read through an extraction tool. Collisions that build planets glow for 10⁵ to 10⁶ years. Far more energy than ours, so not used.
  - [Kenworthy et al. 2023](https://arxiv.org/abs/2310.08360) · Published, Nature 622, 251. Abstract and opening pages. A collision of worlds seen in infrared for about 1,000 days. Not used, for the same reason.
  - *Ours:* a mirror’s time by Stark et al. 2014’s equation 7, already used in `calcs/observing.py`, with the flash as the signal and the world’s own light joining the noise. The Hypertelescope’s by Labeyrie’s 30 minute picture, already in `calcs/mercury.py`.
- **What it leaves.**
  - [Pierazzo et al. 2010](https://acomstaff.acom.ucar.edu/dkin/Documents/Pierasso_esl10558_prn.pdf) · Published, EPSL 299, 263. PDF read: abstract, Table 1, sections 3.2 and 3.3. A 1 km rock into the sea, 2.23×10²⁰ J, half our energy. Ozone down over 70% at mid and high latitudes for over 2 years, over 50% worldwide for over a year, over 40% for about 3.5. Seawater’s halogens drive it. The agent notes Table 1’s ozone columns look swapped, so the text’s figures are used.
  - *Ours:* the burst’s nitric oxide, by Glasstone’s figure, is 1.1×10³⁷ molecules, about 45 times what Pierazzo took. So a strike on land thins ozone too.
  - [Toon et al. 1997](https://ntrs.nasa.gov/citations/19970030230) · Abstract only, the full text refused. At 10⁴ to 10⁵ Mt, water vapor and ozone loss become global.
  - Not used: Bardeen et al. 2017, abstract only, at Chicxulub’s scale.
- **At an old mind’s star, 2026-11-12.** No new source: this project’s arithmetic on figures already logged. `calcs/strikes.py`.
  - A Sun’s 3.828×10²⁶ W sheds a bullet’s 4.5×10²⁰ J in 1.2×10⁻⁶ s. A red dwarf of 0.0107 Suns, the middle old mind’s star in the pool, in 1.1×10⁻⁴ s.
  - Panels shedding a cold glow’s watts from both faces at 12 K give 2.4×10⁻³ W a m². The pool’s middle awake glow, 4.1×10²¹ W, needs 1.8×10²⁴ m², 3.4 billion times Earth’s surface.
  - A panel of a gram a m², the weight this project already takes for thin film, puts 10 g in the path of a bullet’s 10 m² front. Against its 1,000 t that is a hundred-millionth of its mass, so of its energy. No source gives the weight of an old mind’s panels: a sample. One a thousand times heavier takes a hundred-thousandth, so the answer holds.
  - A strike of Chicxulub’s class, 4.2×10²³ J as logged above, is 1.004×10⁸ Mt: 928 rods of a bullet’s harm.
  - What a mind does about an attack rests on no evidence. The grades are the designer’s picks, and their shares are samples.
- Used: [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md), “Where our bullet lands” and “A bullet at an old mind’s star”. `calcs/strikes.py`, `game/lib/sim/strikes.ts`, `game/lib/sim/reprisals.ts`. All retired 2026-11-13 with our bullets: git history holds the code.
- Changed: a line of 2026-10-28 above, that an impact is news only to its target or a craft standing there. A telescope that splits the world from its star sees it too.

### Combing old recordings, 2026-10-28

- **[Ma et al. 2023, a deep-learning search of 820 nearby stars](https://arxiv.org/abs/2301.12670)** · Published, Nature Astronomy. Abstract read.
  - A machine learning pass over 480 hours of old Green Bank recordings from Breakthrough Listen found 8 signals the first searches had missed.
  - None was seen again when the stars were looked at a second time.
  - Matters: old recordings hold signals no one flagged, and more thought finds them. *Ours,* a signal that reached Earth after 2016 and was missed is buried in Breakthrough Listen’s recordings, since it pointed at every nearby star (Price et al. 2020, above).
- Used: idle compute in play combs old recordings, oldest first, from 2016. Each Year of recordings takes ten flagship-Years of idle thought, a sample tuned so a Mind growing with Thought Fields catches up by about Year 7. Flashes aren’t in radio recordings. In 10 of our 33 seeds, a missed signal could wait there, fewer once the All-Sky Watch is done. In `game/lib/sim/works.ts` and `game/lib/sim/knowledge.ts`.

### Mercury, the swarm and its beam, 2026-10-29

For a player’s plan: Mercury mined, its light beamed, giant telescopes at the Sun’s focus. Numbers from `calcs/mercury.py`.

- **[Armstrong and Sandberg 2013, Eternity in six hours](https://www.practicalethics.ox.ac.uk/node/174891)** · Published, Acta Astronautica 89, 1. Also logged under Industry and big works. Through search summaries, checked 2026-10-29.
  - Take Mercury apart for a Dyson swarm, starting from a seed of 1 km² of solar panels built on Mercury. Secondary sources describe Mercury taken apart in about four ten-year surges. No doubling time was confirmed.
  - Matters: the seed and the first step. Its pace we take from Metzger.
  - Used: Mercury Works’ seed and the Solar Swarm, `calcs/mercury.py`.
- **Metzger et al. 2013**, logged under Industry and big works. Generations 2 years apart. Used: the Solar Swarm doubles every 2 Years.
- **[Labeyrie 1999, Snapshots of alien worlds](https://arxiv.org/pdf/astro-ph/0202115)** · Published, Science 285, 1864. Through a 2002 review, Labeyrie’s [2003 ESTEC slides](https://sci.esa.int/documents/33321/35974/1567254211528-LabeyrieESTEC2003.pdf) and his [2018 course](https://c2pu.oca.eu/images/LAGRANGE/JourneOCACDF2018/Labeyriecours2Valrose2018.pdf), by search summaries. Checked 2026-10-29.
  - An exo-Earth imager: 150 mirrors of 3 m over up to 150 km, with a coronagraph, gives a 40 by 40 pixel image of an Earth at 3 pc in 30 minutes. Green patches like the Amazon could show.
  - The figures are simulations and proposals, not measurements, and assume a very efficient coronagraph.
  - Used: the Hypertelescope.
- **[Mourard et al. 2018, the Ubaye hypertelescope](https://hal.archives-ouvertes.fr/hal-01556058)** · Published, Experimental Astronomy. Through the [project page](https://projets.oca.eu/en/english), by search summary.
  - A cable 800 m across an Alpine valley holds a focal gondola 101 m over fixed ground mirrors. First light 8 September 2019.
  - Used: the Hypertelescope’s story.
- **[Turyshev, Shao and Toth, an essay on the solar gravitational lens](https://www.vttoth.com/DOCUMENTS/SGL-essay.pdf)** · Essay. Through a search summary, the PDF not readable here.
  - Integration time grows with the pixels wanted and falls as the telescope’s width cubed. A megapixel image of an exo-Earth at 100 ly takes about 3.8 years with their baseline.
  - **[Turyshev and Toth 2022](https://arxiv.org/abs/2204.04866)** · Published, MNRAS 515(4), 6122 to 6132 (2022), [doi 10.1093/mnras/stac2130](https://doi.org/10.1093/mnras/stac2130), per arXiv metadata 2026-11-07. Abstract read. 1,000 by 1,000 pixels of a planet at Proxima Centauri, SNR over 10, in about 14 months.
  - Matters: our lens’s 6 months is for about 0.2 megapixels, 25 km pixels across an Earth at 30 pc. Scaled by pixels, the essay’s 3.8 years for a megapixel at 100 ly is about 9 months. So 6 months is near the fast end, not a best case beyond the sources. Rechecked 2026-10-31, audit 3.13. A wider telescope cuts it sharply.
  - Used: a lens pushed by the Star Beam carries a 3 m telescope and looks for a week.
- **Lubin 2016 and Parkin 2018**, logged under Travel, sails and lenses. A sail is pushed only while it sits inside the beam’s spot, so its top speed goes as the square root of power, array width and sail width over mass. Used: the Laser Sail Array pushes a 100 kg lens to about 530 km/s, and the Star Beam a 2 t lens to 0.054 c.
- **[AllWISE sensitivity](https://irsa.ipac.caltech.edu/data/WISE/docs/release/AllWISE/expsup/sec2_3a.html)**, logged under How common minds are. Used: past about 300 ly a neighbor needs our swarm’s 12 µm light above 0.73 mJy.
- **This project’s arithmetic.**
  - Mercury’s sunlit disk catches 1.7×10¹⁷ W, 4.4×10⁻¹⁰ of the Sun.
  - The Sun at 10 pc gives about 1.6 Jy at 12 µm, which matches its W3 magnitude near 3.3. A swarm near 500 K shows as a tenth more at about 2.5×10⁻⁴ of the Sun’s light. The tenth is our sample, for WISE’s calibration of a few percent.
  - A hypertelescope’s pixel is wavelength over baseline times distance: 0.5 µm over 150 km is about 32 km a light year.
  - Fields and cities need a pixel under about 50 km, our sample, so a lens shows them to about 195 ly and the hypertelescope never.
  - The swarm’s shape: a launch spread of 0.3 km/s, a sample, spreads Mercury’s 88-day period by 3 dv/v, 1.9%, so the arc widens about 28° a Year. One layer of collectors covering a share f of the sky fills a band with sin b = f. Earth’s shadow cone through the shell is about (R_E / AU)² / 4, 5×10⁻¹⁰ of it.
  - Used: Mercury Works, the Solar Swarm, the Star Beam and the Hypertelescope, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#parity-what-a-neighbor-can-do-we-can-build).
- **The Ship Beam, 2026-11-10.** No new source read. This project’s arithmetic, `python3 calcs/mercury.py`, on sources logged above.
  - Lubin 2016’s limit, as for lenses: a sail is pushed only inside the beam’s spot, at 2P/c. Top speed is highest when the sail weighs as much as its load.
  - The Star Beam, 10 TW from 100 km, pushes a 1,500 t seed ship to 0.029 c at most, on a 44 km sail of 1 g/m² film, in 12 Years. An earlier line here, “1,000 t at a tenth of light speed needs about 50 TW from a 100 km array”, holds only for a sail of about 35 km that weighs as much as the ship, pushed for about 6 Years.
  - 1,000 TW from 1,000 km, the same 1.27 kW/m² on its face: 1,500 t on a 1 km sail reaches a tenth of light speed in 78 days, 676 AU out, of the 2,584 AU the sail stays in the spot. 1.3 GW/m² on the sail. Parkin 2018’s sail takes about 15.
  - Forward 1984’s lens was 1,000 km wide, logged under Travel through a secondary page. Only its width is used. Its powers stay unused, since the figures we have may be garbled.
  - A patch 1,000 km across is 7.9×10⁵ km², 19.6 doublings of the swarm’s 1 km² seed, 39 Years at Metzger’s pace.
  - Why it matters: beamed push replaces a seed ship’s 20-Year burn, its drive and its deuterium. It does not make it faster, since braking on a magnetic sail sets the speed (Gros 2017).
  - Seen by its target, the designer’s pick, 2026-11-10, by the rule for a laser launch (Parkin 2018 and Lubin’s 2016 paper on directed energy and SETI, logged under Travel). Our arithmetic leaves doubt: the push ends 676 AU out with the spot still inside the sail, and the lead for a ship that lands decades later puts the beam about 80 AU from Proxima when its light arrives.
  - Not checked: a tether that carries 0.45 g from a 0.8 t sail to a 1,500 t ship, and phasing mirrors over 1,000 km, ten times the Star Beam’s untested 100.
  - Used: the Ship Beam, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#parity-what-a-neighbor-can-do-we-can-build).

### A close look at the watcher, 2026-10-30

- **NASA’s CAPSTONE, 2022** · Flown mission. From memory, not checked.
  - A 25 kg craft built by Terran Orbital for Advanced Space, launched June 2022 on an Electron. It took about 4 months on a low-energy path to its orbit round the Moon, arriving in November 2022. About $30 million with its launch, and under 3 years from contract to launch.
  - Matters: our Close Look is one craft of its class with a sharp camera, about $50 million and 2 Years to build, a sample. About 4 months to the Moon’s L4 or L5, and a Year to a co-orbital rock, as Tianwen-2 took to Kamoʻoalewa.
- **What it sees: a mirror held on one point of the sky** · This project’s reasoning, not a source.
  - A 1 kg watcher that reports home by laser needs an aperture held on its maker. From a few kilometers, a 2 cm mirror shows, and which way it points. That gives the maker’s direction, never its distance or who.
  - Used: `game/lib/sim/minds.ts` `watcherOf()`, the watcher lead’s reading, and the Mind’s brief. The direction is the nearest old mind’s, which is its maker in every game.

### Drawing the watcher’s find, 2026-11-07

- **[Tianwen-2 at Kamoʻoalewa, Sky & Telescope, July 2026](https://skyandtelescope.org/astronomy-news/tianwen-2-arrives-at-quasi-moon-kamo%ca%bboalewa-returns-images/)** · Read through search summaries ([Space.com](https://www.space.com/space-exploration/asteroid-comet-missions/china-releases-1st-photo-of-earths-elusive-quasi-moon-kamooalewa), [ScienceAlert](https://www.sciencealert.com/first-ever-close-up-revealed-of-earths-rare-minimoon)).
  - Tianwen-2 arrived in early July 2026. Its first close image, from about 20 km on July 2, shows Kamoʻoalewa about 20 m across, half the smallest ground estimate. It turns once every 28 minutes. It leaves in April 2027, and its sample lands in November 2027.
  - Matters: the Asteroid Tour’s drawing gives Kamoʻoalewa as about 20 m, not 40 to 100 m. `ROCKS` in `game/components/watcher-art.tsx`.
- **The other five co-orbitals’ sizes and paths** · From memory, not checked. Sizes from their brightness at a rock’s usual darkness: 2023 FW13 about 15 m, 2002 AA29 about 60 m, 2004 GU9 about 250 m, 2006 FV35 about 200 m, Cruithne about 5 km. Seen from Earth, 2023 FW13, 2004 GU9 and 2006 FV35 loop round us as quasi-moons, as Kamoʻoalewa does. 2002 AA29 and Cruithne swing along our orbit in horseshoes.
  - Used: `ROCKS` and `CoOrbitArt` in `game/components/watcher-art.tsx`.
- **How the Moon Search finds it: shift and stack** · This project’s reasoning on a standard method. Many frames, each following the Moon’s L4 or L5 point, are added. Stars smear to trails, and the grain falls with the square root of the frames. A body holding at the point adds up in one spot. A 10 cm body of a rock’s darkness at 384,000 km shines near magnitude 26 to 28, by H ≈ 39 and its distance.
  - Used: `MoonStack` in `game/components/watcher-art.tsx`. Its 4,000 frames, and the find at a tenth of the grain in one frame, are samples.
- Used: the Close Look, a build since 2026-10-30, opened by the watcher found, as a rock found opens the Rock Deflector.

### The natural sky, 2026-10-30

- **[Rozwadowska, Vissani and Cappellaro 2021, New Astronomy 83, 101498](https://arxiv.org/abs/2009.03438)** · Published, abstract read.
  - Our galaxy’s core-collapse supernovae: 1.63 ± 0.46 a century, about one every 61 Years.
  - Used: `game/lib/game/natural.ts`, each game’s supernovae drawn at that rate, placed in an exponential disk 2.6 kpc in scale, the Sun at 8.15 kpc.
- **[Adams et al. 2013, “Observing the Next Galactic Supernova”](https://arxiv.org/abs/1306.0559)** and the historical record · Published, ApJ 778, 164, [doi 10.1088/0004-637X/778/2/164](https://doi.org/10.1088/0004-637X/778/2/164), status updated 2026-11-07, and settled history. Not superseded: a 2025 review ([arXiv 2509.16306](https://arxiv.org/abs/2509.16306), search summary) still cites Rozwadowska et al. 2021’s 1.63 ± 0.46 a century.
  - Nearly every one shows in the near-infrared. By eye, far fewer: about seven recorded in two thousand years, against about 32 that happened. Kepler’s, the farthest, lay about 20,000 ly off.
  - Used: a supernova is seen by eye if within 20,000 ly, the nearest fifth of those drawn. Our neutrino detectors catch every one.
- **[Kochanek, Adams and Belczynski 2014, “Stellar Mergers Are Common”](https://arxiv.org/abs/1405.1042)** and **[Karambelkar et al. 2023, ZTF red novae](https://arxiv.org/abs/2211.05141)** · Published, abstracts read.
  - Mergers brighter than M_V −3 about 0.5 a Year in our galaxy, those as bright as V838 Mon about 0.03. ZTF finds the bright end about five times rarer.
  - Used: a merger that glows warm in its dust about once a century, a sample between the two. Only our Warm Sky Watch sees them, and sets each aside as natural.
- **[Joyce et al. 2020, ApJ](https://science.anu.edu.au/news-events/news/supergiant-star-betelgeuse-smaller-closer-first-thought)** · Published, the press release and later coverage read.
  - Betelgeuse is early in burning helium in its core, about 530 ly away, and its end is of order 100,000 years off. Saio et al. argued for centuries, and Joyce’s team disputed it.
  - Used: Betelgeuse explodes once per game, drawn between Year 50,000 and 200,000, a sample. Its brightness is a type II’s, absolute magnitude −17, so about a half Moon’s at its distance.
- **Betelgeuse’s companion, Siwarha, 2026** · Mixed, search summary ([AAVSO](https://www.aavso.org/index.php/node/91383)). Checked 2026-11-07. A Hubble study of its wake, January 2026, is accepted to ApJ. Montargès et al. 2026 report a direct detection. It orbits in about 6 years and comes back into view in 2027.
  - Matters: new, but it doesn’t change when Betelgeuse explodes. Read in full if the draw is revised.

### What old minds do: watching and links, 2026-10-30

- **[Bracewell 1960, “Communications from superior galactic communities”](https://doi.org/10.1038/186670a0)** · Published, Nature 186, 670. Read through summaries and a scan of the first page, 2026-10-30. Expanded in *The Galactic Club*, 1974.
  - Advanced communities would send messenger probes to nearby stars rather than signal across the gap, and would form a linked club.
  - Why it matters: the oldest serious case for a quiet, linked network with a messenger near us.
  - Used: old minds are linked, and the watcher is their messenger.
- **[Hippke 2020 and 2021, “Interstellar communication network” II and III](https://arxiv.org/abs/2104.09564)** · Published, AJ. Abstracts read 2026-10-30 ([II](https://arxiv.org/abs/2009.01866)).
  - Data rates fall with distance squared, so high rates need stars’ lenses. Nodes are relays a few parsecs apart, and a receiver most likely sits 1,000 to 2,500 AU from its star.
  - Why it matters: the physics of how old minds would link, and where a node at our Sun would sit.
  - Used: the network, and the watcher’s relay on our Sun’s focal line.
- **[Kerby and Wright 2021, stellar lens relays](https://arxiv.org/abs/2109.08657)** · Published, AJ. Found by search 2026-10-30, abstract only.
  - The engineering and upkeep of relays at a star’s lens, including keeping station as the star wobbles.
  - Used: a relay is an active, long-lived craft.
- **[Tusay et al. 2022, radio search at the solar lens toward Alpha Centauri](https://arxiv.org/abs/2206.14807)** · Published, AJ. Found by search 2026-10-30.
  - Green Bank searched for a relay’s signal along the Sun’s focal line opposite Alpha Centauri. Nothing found.
  - Used: a relay here is allowed, searchable, and barely searched.
- **Turyshev et al. 2020,** above under lenses. 25 km a pixel at 30 pc scales to about 100 km at 400 ly.
  - Used since 2026-10-30: old minds watch living worlds, Earth’s included, from home.

### Late works: star lifting, 2026-11-11

Gathered by a research agent, for a build that mines the Sun for matter. What each line rests on is marked: read, abstract, or summary.

- **Criswell 1985**, logged under Industry and big works. Still not read: the Internet Archive copy lends only. Second hand, through [Badescu and Cathcart 2006](https://www.dynamical-systems.org/zwicky/stellarengines.pdf), introduction read: lift about 6.5×10¹⁸ tons of the Sun’s plasma a year for about 300 million years, stored cool near its poles, to leave a white dwarf and skip the red giant. The decimal point was garbled in the text, so 6.5 is the agent’s reading.
- **[Scoggins and Kipping 2023, Lazarus stars](https://arxiv.org/abs/2210.02338)** · Published, MNRAS, v2. Full text read by the agent, figures not seen.
  - Lifting about 5×10¹⁹ kg a year, 0.05 of Ceres, holds the Sun’s light steady and adds up to 3 billion years to its life. Faster lifting dims it.
  - It would show: dips as lifted gas crosses the disk, and a wind above about 10⁻¹⁰ solar masses a year, which can be measured (Lamers and Cassinelli 1999, as they cite it). The Sun’s own wind is 2.2×10⁻¹⁴.
  - Their power shares don’t add up, by the agent’s check: 5×10¹⁹ kg a year takes 8×10⁻⁴ of the Sun’s light, not 10⁻⁴. Treat them as loose.
  - Matloff 2017, JBIS 70, 458, not read, as they quote it: about 3% of the Sun over 600 million years.
- **[Asplund, Amarsi and Grevesse 2021](https://arxiv.org/abs/2105.01661)** · Published, A&A 653, A141. Abstract and section 5 read, its table through a fetch summary. The Sun’s surface by mass: hydrogen 0.7438, helium 0.2423, all else 0.0139. Of that last part, oxygen, carbon, neon and nitrogen are over 77%. Asplund et al. 2009 had 0.0134.
- **[Noerdlinger 2008](https://arxiv.org/abs/0801.3807)** · Preprint, abstract and section 2 read. The Sun’s wind carries 1.374×10⁹ kg a second.
- **Star lifting, Wikipedia** · Secondary, through a fetch summary. Three ways, credited to Criswell: heat patches of the surface and channel the outflow out of the poles, squeeze it out with a ring current, or spin the gas up. Its 1.6×10¹³ J a kg to Mercury’s distance is about 85 times too high.
- **This project’s arithmetic, with the agent’s.**
  - Lifting a kilogram off the Sun costs GM/R, 1.9×10¹¹ J. All the Sun’s light lifts 2×10¹⁵ kg a second at most, 6.3×10²² kg a year. A tenth of it, Criswell’s rate, lifts 6.3×10²¹.
  - Only about 0.25% of what comes up is magnesium, silicon and iron. At a tenth of the Sun’s light, that is one asteroid belt of rock, 3×10²¹ kg, in about 190 years.
  - A kilogram off Mercury costs 9×10⁶ J, 20,000 times less, and nearly all of it is rock and iron. Mercury holds 110 belts. So rock from the Sun costs about 8 million times what Mercury’s does.
- Why it matters: star lifting is no source of matter while a rocky planet is left. What the papers want it for is the Sun’s long life, which no game shows, and it would be seen from other stars.
- Used: set aside 2026-11-11, the designer’s pick. No build lifts the Sun.

### Late works: a call the Galaxy can hear, 2026-11-11

Gathered by a research agent. One search result carried a planted instruction, which the agent ignored.

- **[Benford, Benford and Benford 2010, Messaging with cost-optimized interstellar beacons](https://arxiv.org/abs/0810.3964)** · Published, Astrobiology 10(5). Full text read by the agent. Its companion, [Searching for cost-optimized interstellar beacons](https://arxiv.org/abs/0810.3966), key sections read.
  - Past 1,000 ly a radio beacon needs over 10¹⁷ W of effective power, and 10²⁰ W to reach the Galaxy’s center. Arecibo was about 10¹³.
  - Cost says: sweep the Galaxy’s plane, where 90% of stars lie in 9% of the sky, with short pulses. A listener gets about a second a year.
  - Its text and its table disagree on range: 19,227 ly in one, 10,800 in the other.
- **[Lubin 2016](https://arxiv.org/abs/1604.02108)**, logged under Travel. Passages read again. A 10 km array of 70 GW looks like a star of magnitude 5 from 10,000 ly, along its line. Our Star Beam is his class 5. He also says star positions can’t yet be predicted well enough to aim blind.
- **[Howard et al. 2004](https://technosearch.seti.org/wp-content/uploads/2018-09/Nanosecond%20Optical%20Pulses.pdf)** · Published, ApJ 613, 1270. Abstract and sections 2.2 to 2.3 read. A 3 nanosecond pulse between two 10 m telescopes outshines the Sun 10,000 times in white light, at any range.
- **[Clark and Cahoy 2018](https://iopscience.iop.org/article/10.3847/1538-4357/aae380)** · Published, ApJ 867, 97. Through a fetch summary. 1 MW through 40 m shows to about 20,000 ly.
- **Using the star itself.** All three through fetch summaries.
  - [Arnold 2005](https://arxiv.org/abs/astro-ph/0503580), ApJ 627, 534: screens the size of Jupiter crossing a star, shaped to look made, seen to about 2,500 pc.
  - [Kipping and Teachey 2016](https://arxiv.org/abs/1603.08928), MNRAS: lasers that reshape our own transit, about 20 MW for 15 minutes, seen only from along our orbit’s plane.
  - [Learned et al. 2008](https://arxiv.org/abs/0809.0339), preprint: tap a pulsing star to change its beat, seen in other galaxies.
- **In every direction at once.** Abstracts only. [Margot et al. 2018](https://arxiv.org/abs/1802.01081): Green Bank hears 1,000 Arecibos to 13,000 ly. [Choza et al. 2024](https://iopscience.iop.org/article/10.3847/1538-3881/acf576): 10²⁶ W is what it could catch from another galaxy.
- **Whether to call at all.** Abstracts only, save the statement, whose page was read.
  - For asking first: the [2015 statement on METI](https://setiathome.berkeley.edu/meti_statement_0.html), [Billingham and Benford 2011](https://arxiv.org/abs/1102.1938), [Gertz 2016](https://arxiv.org/abs/1605.05663).
  - For calling: [Zaitsev 2006](https://arxiv.org/abs/physics/0610031).
  - [Haqq-Misra et al. 2013](https://arxiv.org/abs/1207.5540): today’s calls are fainter than Earth’s everyday emissions, and a large, long one is hard to justify.
- **The agent’s arithmetic.**
  - Power is no limit. Along its line, 10 TW from 100 km is 2×10¹² times the Sun in its color, at any range.
  - Aim is. The spot at 10,000 ly is 2×10⁹ m wide, far smaller than a star’s warm zone, and a 1 km/s error in a star’s sideways speed is 2,100 AU after 10,000 years.
  - Spread to cover 2 AU, one 10 TW beam swept over 2×10¹¹ stars in 1,000 years rests 0.16 s on each.
  - All the Sun’s light sent as one color in every direction is 730 photons a square meter a second at 50,000 ly.
- Why it matters: a swarm can afford any beacon. What is hard is being looked at when the flash comes, and knowing where to point.
- **This project’s arithmetic, `python3 calcs/messages.py`,** on the Benfords’ short-pulse case and our own rule for reading: 10²⁰ W along the beam for one second leaves a listener with an all-sky watch 146,625 bits at 2,700 ly and 1,466 at 27,000. So a page of words, 24,000 bits, is read on the first pass to 6,674 ly, and in 17 yearly passes at the Galaxy’s center.
- Used: the Galaxy Broadcast Array, built 2026-11-11, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#what-earth-sends). It is the Benfords’ swept radio pulse, chosen because present-day Earth would have missed one (Wright, Kanodia and Lubar 2018, logged under Listening). Set aside the same day: blinking the Sun with the swarm, which Gaia’s 1.8 billion stars argue no one does, and lasers aimed star by star.

### Late works: an eye as wide as the swarm, 2026-11-11

Gathered by a research agent, for a telescope grown from the swarm’s mirrors. Labeyrie’s imager and Turyshev’s lens are logged above.

- **How wide anyone has drawn one.** No design reaches an AU, and none is drawn from a swarm.
  - [Labeyrie, Mourard et al. 2017](https://orbi.uliege.be/bitstream/2268/213429/1/labeyrie_eii_2017.pdf), a chapter in the European Interferometry Initiative’s report, full text read: mirrors flying in space “up to perhaps 100,000 km” apart, held by small sails or by laser light. No sizes, times or tolerances behind it.
  - [Labeyrie 2003](https://sci.esa.int/documents/33321/35974/1567254211528-LabeyrieESTEC2003.pdf), slides, read: 150 mirrors of 3 m over 150 km picture an Earth at 3 pc in 30 minutes. A later form has 10,000 mirrors over 400 km.
  - [Schneider et al. 2010](https://arxiv.org/abs/0910.0726), Astrobiology 10, 121, full text read: a meter’s detail at Alpha Centauri needs 600,000 km, “unrealistic” unless laser-held mirrors work. For the same clearness in each pixel, a mirror’s area must grow as the count of pixels.
  - Through [the ESA-ESO working group’s report, 2005](https://arxiv.org/abs/astro-ph/0506163), appendix B read: Bender and Stebbins 1996 wanted 150 to 200 craft over 2,000 km and ten years a planet, for 100 pixels across at 10 pc.
- **How much light it takes. Two published cases disagree about 1,900 times a pixel.**
  - Labeyrie: 1,060 m², an Earth at 3 pc, 30 minutes. No noise worked through in what was read.
  - [Turyshev 2025](https://arxiv.org/abs/2506.20236), preprint v3, read through a summarizing fetch: 5,030 m², an Earth at 10 pc, 10 pixels across, about 7 days. He counts the star’s stray light at ten times the planet’s.
  - The agent takes Labeyrie as the floor and Turyshev as the careful case.
- **Holding the mirrors in step.** Combining light wave by wave needs paths held to about 5 nm, and mirrors placed to 1 cm over 100 km (Turyshev 2025). No source says how over 100,000 km.
  - Counting photons’ arrival times instead, as Hanbury Brown and Twiss did, lets mirrors sit 0.3 to 3 m out of place and be rough light buckets ([Dravins et al. 2012](https://arxiv.org/abs/1207.0808), New Astronomy Reviews 56, 143, mostly read. [Ribak, Gurfil and Moreno 2012](https://phsites.technion.ac.il/publications/eribak/RibakGurfilMorenoSpaceIntensityInterferometrySPIE8445-8.pdf), SPIE 8445, read).
  - Its price is light. Turyshev finds 6.6 billion years for an Earth at 10 pc with 1,000 m² buckets. Time falls as area squared, so a swarm’s buckets could win it back. That last step is the agent’s, not published.
- **Cities.** Earth’s day side outshines its night side about 600,000 times ([Loeb and Turner 2012](https://arxiv.org/abs/1110.6181), Astrobiology 12, 290, read). City lights on an Earth twin are beyond LUVOIR ([Beatty 2022](https://arxiv.org/abs/2105.09990), MNRAS 513, 2652, abstract only). No one has published resolving cities or fields on another world.
- **The agent’s arithmetic, with ours.**
  - A 50 km pixel at half a micron needs 9,460 km at 100 ly, 94,600 km at 1,000 ly and 946,000 km at 10,000 ly.
  - Light for an Earth at 50 km a pixel in a month: 0.29 km² at 1,000 ly on Labeyrie’s case, 560 km² on Turyshev’s. A full swarm is 4×10¹⁶ km². Area is never the limit. Holding step is.
  - Earth’s turning carries its equator across a 50 km pixel in 108 seconds, so long looks must follow the turning.
  - Ours: a cold glow’s panels, spread hundreds of AU round a star 54 ly off, need only about 10 km of baseline at a quarter of a millimeter to show a tenth of an AU. A swarm like ours, 0.4 AU out round a star 20,000 ly away, needs about 32 km at 10 microns to show as more than a point, and a few hundred km to show as a ring.
- Why it matters: seeing what makes a glow from here, where today only a sentinel that stays can, takes an infrared array tens to hundreds of km wide, far less than a swarm’s width. The swarm’s width buys cities at a thousand light years, and no world we draw has any.
- Used: the Glow Imager, built 2026-11-11, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). The swarm-wide eye is set aside.

### A settled Galaxy: one rule, and how it came, 2026-11-11

Gathered by a research agent, for whether old minds share a past. The designer’s idea, “the settling”: early civilizations spread or fought, that era ended, and since then all hold one rule against spreading, enforce it on newcomers, stay quiet and watch.

- **[Forgan 2017, The Galactic Club or Galactic Cliques?](https://arxiv.org/abs/1608.08770)** · Published, International Journal of Astrobiology. Full text read by the agent.
  - For most settings the Galaxy holds several “cliques”, each with its own agreed ways, and no single Club. One Club needs many civilizations, lives well over a million years, and arrivals bunched within a few million.
  - Cliques may later merge. A Galaxy-wide single culture, if real, was “most likely imposed” by political or military means. That is the nearest published line to the settling.
  - His [2011 paper](https://arxiv.org/abs/1105.2497), full text read: light’s speed stops an early civilization from shaping a far later one, so the chain of shared culture breaks in every run.
- **[Fogg 1987, the interdict hypothesis](https://doi.org/10.1016/0019-1035(87)90112-6)** · Published, Icarus 69, 370. Abstract only: the paper is paywalled. Simulations of the first galactic civilizations’ rise, spread and meeting, and an interdict to explain why none is in the Solar System. Through Landis, Ćirković 2009 and Forgan: the Galaxy was filled before life left Earth’s seas, and a shared rule of no contact holds “for both our sake and theirs”. A steady state, spheres of influence and its timescales are not confirmed until the paper is read.
- **[Ball 1973, the zoo hypothesis](https://doi.org/10.1016/0019-1035(73)90111-5)** · Published, Icarus 19, 347. Abstract only. Life may be nearly everywhere, and we are set aside as a wilderness or a zoo.
- **[Crawford and Schulze-Makuch 2024](https://eprints.bbk.ac.uk/id/eprint/52771/1/Fermi_Paradox_Perspective_AAM.pdf)** · Published, Nature Astronomy 8, 44. Accepted manuscript read in full. Every answer from behavior fails unless it holds for all civilizations ever. So either technological civilizations are very rare, or the zoo holds. The zoo could work if the first civilization imposed non-interference on all later ones, for billions of years. Hiding gets harder as we look. They expect an answer within decades.
- **[Sandberg, Armstrong and Ćirković 2017](https://arxiv.org/abs/1705.03394)**, logged above. Section 7 read again: “cultural convergence can be enforced”. Sleepers leave machines so that young civilizations are stopped from wasteful acts, and their example is a ban on launching self-copying colony probes. Defenders likely win, since moving matter between stars costs so much. Evenly matched old civilizations would hold borders and not fight.
- **Enforcement and conflict.**
  - [Brin 1983, The Great Silence](https://articles.adsabs.harvard.edu/pdf/1983QJRAS..24..283B), QJRAS 24, 283, parts read: one fearful species in thousands arming its probes “need only happen once”. The Sun drifts into other domains within about 10 million years, so holding one way across the Galaxy is hard to imagine.
  - [Baum, Haqq-Misra and Domagal-Goldman 2011](https://arxiv.org/abs/1104.4462), Acta Astronautica 68, 2114, parts read: a civilization that cares for all might destroy a fast-spreading newcomer to protect others, most likely early in its spread.
  - [Korhonen 2013](https://arxiv.org/abs/1302.0606), Acta Astronautica, abstract and conclusions read: attack is a gamble, since others may watch and punish, so conflict would stay rare.
  - Abstracts or summaries only: Jebari and Asker 2024, The Monist 107, 176, if many exist and we still do, attack must be rare. Kuusela and Roy 2024, AAMAS, disagree: selfish agents always come to war. Yu 2015, JBIS 68, 142, the dark forest as hiding from unknown risk.
  - None derives a lasting peace with an enforced rule as the likely end. Korhonen and Jebari come nearest.
- **Would an old war show?**
  - [Stevens, Forgan and O’Malley-James 2016](https://arxiv.org/abs/1507.08530), International Journal of Astrobiology, parts read: every sign of a civilization’s destruction fades within about 100,000 years. A destroyed planet gives a burst of days, then debris. Its text and table disagree on how long that debris lasts.
  - [Jackson and Wyatt 2012](https://arxiv.org/abs/1206.4190), MNRAS, abstract and conclusions: debris from a Moon-forming impact shows for about 25 million years. Hughes, Duchêne and Matthews 2018, parts read: hot dust not renewed lasts about a century.
  - So an era hundreds of millions of years gone would leave nothing to see. That a wrecked swarm clears as natural dust does is the agent’s step, not published.
- **How the settling stands.** A close cousin of published ideas, and each part has a source: a first era then an interdict (Fogg), one civilization imposing its rule (Crawford and Schulze-Makuch), a ban on spreading kept by machines left on watch (Sandberg et al.), striking a spreader early (Baum et al.), one culture imposed between cliques (Forgan). No paper found joins an old era of conflict, one rule against spreading, and a ladder of warn, contain, strike. That joining is ours.
- **The strongest objection:** one defector breaks it, and light’s speed means civilizations arise beyond each other’s reach, so the Galaxy starts as cliques (Forgan). The only repair in print is enforcement, which the settling supplies.
- **Earth’s past, as an old mind shows it.** Checked 2026-11-11 by a research agent. Six of the seven dates held, and one was wrong.
  - *Seas:* one Jack Hills zircon, 4,404 ± 8 million years old, read as having met liquid water ([Wilde et al. 2001](https://doi.org/10.1038/35051550), Nature 409, 175, abstract). The same grain redated to 4.374 billion ([Valley et al. 2014](https://doi.org/10.1038/ngeo2075), Nature Geoscience 7, 219, through a summary). One grain and an inference, so the game uses 4.3.
  - *The first mats of life:* the Dresser Formation, 3.48 billion ([Djokic et al. 2017](https://doi.org/10.1038/ncomms15263), abstract), and Strelley Pool, 3.43 ([Allwood et al. 2006](https://doi.org/10.1038/nature04764), Nature 441, 714, abstract). Isua’s 3.7 is heavily contested (Nutman et al. 2016 against Allwood et al. 2018), and the authors of Nuvvuagittuq’s older claim call it putative.
  - *Oxygen:* its first rise began between 2,460 and 2,426 million years ago ([Gumsley et al. 2017](https://doi.org/10.1073/pnas.1608824114), PNAS 114, 1811, abstract). It wavered for about 200 million years and held for good only near 2.22 billion ([Poulton et al. 2021](https://doi.org/10.1038/s41586-021-03393-7), abstract). So “first filling” is right, and “for good” would not be.
  - *The world frozen:* **wrong as first written.** The Sturtian ran from about 717 to 659 million years ago, and the Marinoan began between 649.9 and 639.0 and ended between 636.0 and 634.7 ([Hoffman et al. 2017](https://doi.org/10.1126/sciadv.1600983), Science Advances 3, e1600983, full text read). The last world-wide freeze ended about 635, not 650. Corrected in the game the same day.
  - *Shells and eyes:* the Cambrian begins 538.8 ± 0.6 million years ago ([the ICS chart](http://www.stratigraphy.org/ICSchart/ChronostratChart2026-06.pdf), read), and its explosion runs from about 540 to 520 ([Wood et al. 2019](https://doi.org/10.1038/s41559-019-0821-6), abstract). The oldest known eye is a trilobite’s, “more than half a billion years old” ([Schoenemann et al. 2017](https://doi.org/10.1073/pnas.1716824114), full text read). That trilobites begin near 521 is the agent’s general knowledge, not checked.
  - *The great dying:* between 251.941 and 251.880 million years ago ([Burgess, Bowring and Shen 2014](https://doi.org/10.1073/pnas.1317692111), PNAS 111, 3316, abstract). About 81% of marine species lost, by [Stanley 2016](https://doi.org/10.1073/pnas.1613094113), against the 90 to 96% often quoted. The game says “most”.
  - *The rock:* 66.04 million years ago ([Renne et al. 2013](https://doi.org/10.1126/science.1230492), Science 339, 684, abstract, the figure from a search summary). The ICS chart gives 66.00.
  - *“A Moon still close”* holds: it formed at 3 to 5 Earth radii and stands at 60 today. Models put it at about 20 to 25 at 4.4 billion years ago, well under half today’s distance ([Farhat et al. 2022](https://arxiv.org/abs/2207.00438), A&A 665, L1, mostly read. Korenaga 2023 and Zahnle et al. 2015 differ on how fast it left).
  - *“Your great reptiles”* holds: dinosaurs are reptiles ([Natural History Museum](https://www.nhm.ac.uk/discover/what-are-dinosaurs.html)), and Owen’s 1842 name meant fearfully great reptiles.
  - A mind shows the oldest moment it was there for, so the game dates each at its end: `game/lib/sim/old-minds.ts` `EARTH_PAST`.
- Used: the settling, built 2026-11-11, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). Forgan 2017 for the groups, Korhonen 2013 and Jebari and Asker 2024 for how rare the fighting was, Sandberg et al. 2017 for machines that keep watch while their makers sleep.

### New senses: neutrinos, 2026-11-11

Gathered by a research agent, for great instruments that each settle one open question, the designer’s pick of 2026-11-11. It read through a fetch that returns extracts, so “text read” means a page’s text, not every figure.

- **What stands by Year 0.** Today’s detectors catch every collapse in our galaxy, as [the natural sky](#the-natural-sky-2026-10-30) assumes.
  - [Al Kharusi et al. 2021, SNEWS 2.0](https://arxiv.org/abs/2011.00035) · Published, text read. Events from a collapse 10 kpc away: Super-Kamiokande 4,000 to 7,800, Hyper-Kamiokande 28,000 to 53,000, DUNE’s full 40 kt about 2,700 to 6,000, IceCube 320,000 to 820,000 photon hits. KM3NeT sees one out to 13 to 26 kpc.
  - [JUNO 2024](https://arxiv.org/abs/2309.07109) · Published, JCAP, text read. 1,400 to 4,100 events at 10 kpc, and an alert out to 230 to 370 kpc. It has run since August 26, 2025 (press, search summary).
  - Hyper-Kamiokande: 260 kt, its start moved from 2027 to 2028 (a 2026 status talk, search summary). Its [2018 design report](https://arxiv.org/abs/1805.04163) gives 54,000 to 90,000 events at 10 kpc and about 10 from Andromeda (search summary). The two counts at 10 kpc disagree.
  - DUNE: its far detector from early 2030, its beam 2031 or 2032 (a May 2026 talk, search summary). IceCube-Gen2, 8 km³, is still a proposal.
  - Ours: so past Andromeda, nothing standing at Year 0 sees a collapse.
- **A detector of megatonnes.**
  - [Kistler, Yüksel, Ando, Beacom and Suzuki 2011](https://arxiv.org/abs/0810.1959) · Published, Physical Review D 83, 123008, text read. 5 Mt of water in modules under 1,000 m of sea, after Deep-TITAND. It counts 5 × (3.9 Mpc / D)² events: about a million at 10 kpc, a hundred from Andromeda, ten at 3 Mpc. Three or more in 10 seconds is a “mini-burst”, 0.3 to 0.9 a year, out to about 5 Mpc. No cost given.
  - [Böser et al. 2015, MICA](https://arxiv.org/abs/1304.2553) · Published, Astroparticle Physics, text read. 10 Mt in the South Pole’s ice: 127 strings 25 m apart, 38,100 modules, about 5 years to build, half a million dollars a hole. It reaches 6.6 to 9.3 Mpc for a collapse that explodes and 25.5 Mpc for one that fails. 10 to 41 supernovae a decade, and 17 to 35 failed ones.
  - The agent found no published gigatonne detector for these energies.
- **Warning before the light.**
  - Neutrinos lead the light by hours for a supergiant, by minutes or less for a stripped star (SNEWS 2.0). [Kistler, Haxton and Yüksel 2013](https://arxiv.org/abs/1211.6770), text read, journal not checked: about a day for a red supergiant.
  - A star’s last burning shows first. [KamLAND 2016](https://arxiv.org/abs/1506.01175) · Published, ApJ 818, 91, abstract: seen within 690 pc for a star of 25 Suns. [KamLAND and Super-Kamiokande 2024](https://arxiv.org/abs/2404.09920) · Published, ApJ 973, 140, text read: Betelgeuse, modelled at 150 pc, gives 2 to 12 hours’ warning before it collapses. JUNO gives 2.6 to 141 hours, and its text and table disagree in places.
  - Where it is: before the collapse, to about 60°, or 15° with lithium in the scintillator ([Mukhopadhyay et al. 2020](https://arxiv.org/abs/2004.02045) · Published, ApJ 899, 153, abstract). From the burst at 10 kpc, Hyper-Kamiokande points to 1 to 1.3° and Super-Kamiokande to 3.3 to 5.9° (SNEWS 2.0).
- **What a burst would settle.**
  - *Whether some stars die without exploding.* A failed collapse’s neutrinos rise, then cut off as the black hole forms. Kistler assumes up to 1 in 5 fail. Super-Kamiokande saw nothing from the candidate M31-2014-DS1, which rules out some models ([Suwa et al. 2025](https://arxiv.org/abs/2504.19510) · Published, Open Journal of Astrophysics 8, abstract). Papers of 2026 dispute that candidate and reanalyse N6946-BH1 (arXiv 2604.05019), not opened. **The evidence is split.**
  - *How a star explodes.* An 80 Hz ripple from the sloshing shock would show in IceCube and Hyper-Kamiokande for a collapse in our galaxy ([Tamborra et al. 2013](https://arxiv.org/abs/1307.7936), search summary).
  - *Which neutrino is heaviest.* A burst’s first flash gives 6 sigma or more in DUNE (a 2026 preprint, arXiv 2606.06580, search summary). JUNO expects 3 sigma in about 6.5 years of running. Ours: so this is likely known before Year 0.
  - *The glow of every past collapse.* Not yet detected. Super-Kamiokande reported a 2.6 sigma excess in June 2026 ([Kavli IPMU](https://www.ipmu.jp/en/node/9297), press, read). Its gadolinium-only paper saw 1.2 sigma ([arXiv 2511.02222](https://arxiv.org/abs/2511.02222), search summary).
  - *The 2023 KM3NeT neutrino,* about 220 PeV ([KM3NeT 2025](https://doi.org/10.1038/s41586-024-08543-1) · Published, Nature 638, 376, abstract). A new kind of source, or the first made by cosmic rays striking the oldest light. It sits 2 to 3.5 sigma in tension with IceCube’s seeing none ([Brdar and Chattopadhyay 2025](https://arxiv.org/abs/2502.21299), search summary).
- **Seeing inside bodies.**
  - *The Sun.* Borexino caught the neutrinos of its carbon, nitrogen and oxygen burning in 2020. Its final count disfavors a metal-poor Sun at 3.2 sigma ([Basilico et al. 2023](https://arxiv.org/abs/2307.14636) · Published, Physical Review D 108, 102005, search summary).
  - *Earth’s heat.* KamLAND favors 10 to 20 TW from radioactive decay. Borexino’s mantle signal implies about 38 TW in all. The two pull apart (search summaries). JUNO expects about 400 of these neutrinos a year.
  - *An Ocean Bottom Detector,* 1.5 kt on the seafloor, would show the mantle’s share at 3.4 sigma in 3 years (reviews, arXiv 2109.01482 and 2209.13746, search summary).
  - *Earth’s core.* IceCube has weighed the Earth by how it stops neutrinos ([Donini et al. 2019](https://arxiv.org/abs/1803.05901) · Published, Nature Physics 15, search summary). A next detector could find 1% hydrogen in the core in under 15 years ([Maderer et al. 2023](https://arxiv.org/abs/2208.00532) · Published, search summary).
- **A channel, or a sign of minds.**
  - [Stancil et al. 2012](https://arxiv.org/abs/1203.2847) · Published, Modern Physics Letters A 27, 1250077, abstract. A message sent 1 km, 240 m of it rock, at 0.1 bit a second.
  - [Learned, Pakvasa and Zee 2009](https://arxiv.org/abs/0805.2429) · Published, Physics Letters B 671, 15, text read. A beacon at 6.3 PeV, where nothing natural shines. One scheme needs a star’s output a pulse, the other about 1 GW. About one bit a second. Cubic-kilometer detectors could see it.
  - [Hippke 2018](https://arxiv.org/abs/1711.07962), search summary: light carries far more than neutrinos for the same energy.
  - [Lacki and DiKerby 2025](https://arxiv.org/abs/2506.16351) · White paper, abstract and search summary. Reactors show by their neutrinos only inside the Solar System.
  - The agent found no IceCube paper that searches for made sources or limits them.
- **Not verified:** IceCube-Gen2’s funding, a paper behind the 2.6 sigma result, Hyper-Kamiokande’s reach past Andromeda, and any megatonne detector’s cost beyond MICA’s holes.
- Why it matters: every neutrino sense standing at Year 0 stops at Andromeda. A detector of 5 to 10 Mt would catch a dying star about once a year in the galaxies round us, and count those that go dark with no flash.
- Used: the Deep Ice Watch, built 2026-11-11, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise), after MICA. Its warning before the light, seeing inside bodies and neutrinos as a channel are not used.

### New senses: stars that die dark, and the collapses near us, 2026-11-11

Gathered by a research agent, for a detector of about 10 Mt in South Pole ice, the designer’s pick of 2026-11-11. Full texts were read through an extracting fetch, and some tables came through garbled.

- **What share of massive stars die dark. The evidence is split, from about none to about 4 in 10.**
  - *Stars seen to vanish.* The Large Binocular Telescope has watched 27 galaxies within 10 Mpc since 2008. Over 11 years: 8 supernovae and 1 candidate, N6946-BH1, so 0.16, +0.23 and −0.12 at 90%. If that candidate is not real, under 0.23. If a second, M101-OC1, is real too, 0.24 ([Neustadt et al. 2021](https://arxiv.org/abs/2104.03318) · Published, read. Earlier counts: [Gerke et al. 2015](https://arxiv.org/abs/1411.1761) and [Adams et al. 2017](https://arxiv.org/abs/1610.02402), abstracts). The agent found no newer count.
  - A search of 231 galaxies over 10 years found no candidate, which limits only those that flare a little, not the silent ([Byrne and Fraser 2022](https://arxiv.org/abs/2201.12187) · Published, abstract).
  - *N6946-BH1.* JWST shows at least three sources blended, the remnant at 13 to 25% of the star’s old light. It fits two stars merging, and a failed collapse is not ruled out ([Beasor et al. 2024](https://arxiv.org/abs/2309.16121) · Published, abstract). Against: 10 to 15%, with silicate dust, a failed collapse ([Kochanek et al. 2024](https://arxiv.org/abs/2310.01514) · Published, abstract). Merged stars end 10 to 100 times brighter than before, and both candidates are about 10 times fainter ([Forés-Toribio and Kochanek 2026](https://arxiv.org/abs/2604.05019) · Published, partly read).
  - *M31-2014-DS1.* It faded at least 10,000 times in visible light from 2017 to 2022 ([De et al. 2026](https://arxiv.org/abs/2410.14778) · Published, Science, abstract). Now 7 to 8% of its old light and still fading, no X-rays, about a 5 solar mass black hole from a star of 12 to 13 ([De et al. 2026](https://arxiv.org/abs/2601.05774) · Published, ApJ Letters, abstract). Against: a surviving star shrouded in dust fits ([Beasor et al. 2026](https://arxiv.org/abs/2601.05317) · Published, MNRAS, abstract), and the failed reading needs fine tuning ([Soker 2026](https://arxiv.org/abs/2601.14497), abstract).
  - *The missing heavy supergiants.* Of 45 stars seen before they exploded, 13 heavy ones were expected and 1 seen ([Smartt 2015](https://arxiv.org/abs/1504.02635) · Published, abstract). Against: the cutoff is 19 solar masses or higher, the gap only 1 to 2 sigma ([Davies and Beasor 2018](https://arxiv.org/abs/1709.06116), [2020](https://arxiv.org/abs/2001.06020) · Published, abstracts), and the stars’ light was underestimated by half, so no gap ([Beasor et al. 2025](https://arxiv.org/abs/2410.14027) · Published, abstract).
  - *Theory.* Models that explode stars in one dimension give 18 to 29% ([Kresse, Ertl and Janka 2021](https://arxiv.org/abs/2010.04728) · Published, partly read, tabulating Sukhbold et al. 2016’s engines). 27%, or far more with one treatment of neutrinos, which its authors call in tension with what is seen ([Gogilashvili and Tamborra 2026](https://arxiv.org/abs/2605.16504) · Published, read). In three dimensions, black holes form four ways, three of them with an explosion, and the silent way “may not be dominant” ([Burrows et al. 2025](https://arxiv.org/abs/2412.07831) · Published, abstract).
  - *Black hole masses* give 0.18, between 0.09 and 0.39 at 90% ([Kochanek 2015](https://arxiv.org/abs/1407.5622) · Published, read).
  - **The agent’s plain statement.** Lowest: about none, if both candidates are mergers and the supergiant gap isn’t real. Central: 15 to 20%, on Neustadt 2021, Kochanek 2015 and Kresse 2021. Highest: about 40%, with a ceiling near half.
- **How many collapse near us.**
  - Within 10 or 11 Mpc, 1 to 2 a year are seen: 14 in 13 years ([Botticella et al. 2012](https://arxiv.org/abs/1111.1692) · Published, partly read), and 1.8, +0.7 and −0.5, a year against 1.1 ± 0.2 expected from star formation ([Horiuchi et al. 2013](https://arxiv.org/abs/1302.0287) · Published, partly read). More are seen than star formation predicts, part of it a chance run near 4 Mpc.
  - *By galaxy,* collapses a century and distance, from Hα light ([Nakamura et al. 2016](https://arxiv.org/abs/1602.03028) · Published, its [online table](http://th.nao.ac.jp/MEMBER/nakamura/2016multi/) read): LMC 0.28 at 0.05 Mpc. SMC 0.035 at 0.06. IC 10 0.021 at 0.66. M31 0.37 at 0.79. M33 0.32 at 0.84. Circinus 0.13 at 2.80. IC 342 0.65 at 3.03. NGC 2403 0.63 at 3.22. Maffei 2 0.78 at 3.30. M82 1.2 at 3.53. NGC 4945 0.64 at 3.60. M81 0.79 at 3.63. Centaurus A 0.92 at 3.66. NGC 253 1.2 at 3.94. M83 2.4 at 4.47.
  - That table sums to 0.15 a year within 5 Mpc, the agent’s sum, far under what is seen. Dust hides star formation from Hα, and M82 and NGC 253 may each reach one a decade ([Kistler et al. 2011](https://arxiv.org/abs/0810.1959)).
  - *Seen since 1980,* a check: 1987A in the LMC, 1993J in M81, 2004dj in NGC 2403, 2008bk in NGC 7793, 2023ixf in M101 at 6.85 Mpc, 2024ggi in NGC 3621 at 7.2 Mpc, and about twenty more ([Xiao and Eldridge 2015](https://arxiv.org/abs/1506.07908) · Published, read. Those after 2012 from search summaries). NGC 6946 alone has shown about 10 in a century.
- **What one catch tells us.**
  - *How many it counts,* from [Böser et al. 2015](https://arxiv.org/abs/1304.2553), read: 2.76 neutrinos in 10 seconds from an ordinary collapse at 10 Mpc. By the agent’s scaling, about 17 at 4 Mpc and 276 at 1 Mpc. Three or more in 10 seconds is a catch, at one false alarm a year.
  - *A dark death shows farther.* Its neutrinos run hotter, 20 to 24 MeV against 11 to 15, and carry about twice the energy. They last a second or less, then stop as the black hole forms, in 0.4 to 1.6 seconds for a star of 40 Suns ([Yang and Lunardini 2011](https://arxiv.org/abs/1103.4628) · Published, read). The paper gives no counts. The agent scales about 20 at 10 Mpc and 3 at 25.
  - *It can’t say where.* The count gives a distance, and so a ranked list of galaxies ([Kistler, Haxton and Yüksel 2013](https://arxiv.org/abs/1211.6770) · Published, read). An ordinary collapse is then found by its light, hours to days later for a red supergiant. A dark one is found only by “establishing the disappearance of the star” (Yang and Lunardini 2011).
  - *The 17 to 35 dark deaths a decade* assume 1 star in 10 dies dark. By the agent’s scaling, 28 to 56 at 16%, 70 to 140 at 40%.
  - *The build.* 127 strings in a filled hexagon, each 300 m long with 300 modules, 2,150 to 2,450 m down inside IceCube, which shields it from muons. Its mass that counts is 13.1, 10.5 or 5.4 Mt as its modules’ noise runs 10, 50 or 500 Hz. About $64 million for the holes alone, the agent’s sum. No total cost, no power figure. It needs new, cheaper sensors. One background, from spallation, is “not quantified”.
- **Not verified:** a rate within 25 Mpc, rates for NGC 6946 and M101, MICA’s counts for a dark death, its total cost, and any count of vanished stars newer than 2021.
- Why it matters: the share that die dark is the one number this sense would settle, and today it runs from about none to about 4 in 10. The designer picks our universe’s.
- **What it would cost.** MICA gives no price. IceCube’s 5,160 sensors on 86 strings cost $279 million to build ([IceCube](https://icecube.wisc.edu/science/icecube/detector), read through a search summary, and [testimony to the House](https://democrats-science.house.gov/imo/media/doc/Testimony_Yeck.pdf), $279.5 million, search summary). By the sensor, MICA’s 38,100 come to about $2.1 billion, ours, a ceiling since MICA wants cheaper sensors.
- Used: the Deep Ice Watch, built 2026-11-11. The share that die dark is 1 in 6, the designer’s pick of 2026-11-11. `calcs/senses.py` holds the rates, the share, the price and the 15 galaxies, and `game/lib/game/natural.ts` draws from them.

### New senses: the dark ages, nuclear clocks, linked telescopes, a Moon collider, 2026-11-11

Gathered by a second research agent, for the same pick. Every page was read through a fetch that returns an extract. Not yet used.

- **The dark ages by radio.** Hydrogen’s 21 cm line from before the first stars. By the agent’s arithmetic it arrives at 46 MHz from redshift 30 and 14 MHz from redshift 100.
  - *What stands by Year 0: little.* LuSEE-Night has not flown. Its lander, Blue Ghost Mission 2, slipped to 2027 ([Wikipedia](https://en.wikipedia.org/wiki/Blue_Ghost_Mission_2), revised October 29, 2026, read). The Lunar Crater Radio Telescope, a 1 km mesh dish, ended as a study at “several billion dollars” ([NewSpace Economy 2026](https://newspaceeconomy.ca/2026/09/30/what-is-nasas-lunar-crater-radio-telescope-and-will-it-ever-be-built/), press, read). ESA’s Dark Ages Explorer study found the antenna count not yet feasible, and a real experiment “a decade or so” out ([Brinkerink et al. 2025](https://arxiv.org/abs/2504.03418) · Preprint, abstract). The agent found no launch of China’s Hongmeng, nine satellites round the Moon.
  - *FARSIDE:* 128 dipoles across 10 km, a pathfinder ([Burns et al. 2019](https://arxiv.org/abs/1911.08649) · Study, abstract).
  - *FarView:* 100,000 crossed dipoles over about 200 km², 1 to 50 MHz, made from the Moon’s own regolith in 4 to 8 years. It would find the dark ages’ pattern at redshift 30 at 10 sigma in 5 years ([Burns et al. 2026](https://arxiv.org/abs/2601.16170) · Study and preprint, abstract. [Polidan et al. 2024](https://arxiv.org/abs/2404.03840) · Published, Advances in Space Research, abstract). No cost given.
  - *How big for cosmology.* 10 km² of collecting area, about 400,000 stations, rivals the microwave sky. Ten times that weighs helium 5 times better than Planck ([Mondal and Barkana 2023](https://arxiv.org/abs/2305.08593) · Published, Nature Astronomy 7, 1025, abstract).
  - *How the universe began.* The dark ages hold up to 10¹² patterns to measure, against the microwave sky’s 10⁶, enough to reach the floor that every simple inflation predicts ([Silk 2020](https://arxiv.org/abs/2011.04671) · Proceedings preprint, read). The sky’s own limit on that number, f_NL, is about 0.03, at 0.1 arcminute of detail ([Muñoz, Ali-Haïmoud and Kamionkowski 2015](https://arxiv.org/abs/1506.04152) · Published, Physical Review D 92, 083508, abstract). Best case 0.01, or 0.03 to 0.7 if foregrounds cost part of the data ([Bull, Guandalin and Addis 2024](https://arxiv.org/abs/2403.16955) · Published, Philosophical Transactions A 382, 20230072, abstract).
  - *Dark matter too:* whether it decays, annihilates, or runs warm ([Loeb and Zaldarriaga 2004](https://arxiv.org/abs/astro-ph/0312134) · Published, Physical Review Letters 92, 211301, abstract).
  - The agent’s arithmetic: simple inflation’s floor is about 0.015. Detail of 0.1 arcminute at redshift 50 needs antennas about 370 km apart. *Whether that floor can be seen is disputed: see the second read below.*
  - Ours: Daedalus crater is 94 km across, so the Far-Side Array as drawn can’t reach that floor. It would need arms past the crater, or a second array.
- **Nuclear clocks.**
  - *2024:* thorium-229’s nucleus driven by laser at 148.3821 nm ([Tiedau et al. 2024](https://doi.org/10.1103/PhysRevLett.132.182501) · Published, Physical Review Letters 132, 182501, search summary. [Elwell et al. 2024](https://arxiv.org/abs/2404.12311), abstract. [Zhang et al. 2024](https://arxiv.org/abs/2406.18719) · Published, Nature 633, 63, abstract).
  - *2026: the first running clocks.* Vienna locked a steady 148 nm laser to thorium in a crystal at room temperature ([Toscani De Col et al. 2026](https://arxiv.org/abs/2606.04997) · Published, Nature, abstract). Its instability is 3×10⁻¹² over the square root of the seconds. A Beijing group reported the same step ([ANS Nuclear Newswire](https://www.ans.org/news/2026-10-09/article-8477/researchers-in-vienna-and-beijing-report-nuclear-clock-milestone/), press, read, the only source for it). The press’s “approaching 10⁻¹⁵” in a day doesn’t match that formula, which gives 10⁻¹⁴, by the agent’s arithmetic.
  - Still far behind the best optical clocks. Beating them is “years away” ([NIST](https://www.nist.gov/atomic-clocks/nuclear-clocks-clock-rule-them-all), read). The aim is about 10⁻¹⁹ with one trapped ion ([Campbell et al. 2012](https://arxiv.org/abs/1110.2490) · Published, Physical Review Letters 108, 120802, abstract).
  - *What it settles.* Whether nature’s constants drift: the nuclear line is about 5,900 ± 2,300 times more sensitive to the fine structure constant ([Beeks et al. 2024](https://arxiv.org/abs/2407.17300), abstract). The Vienna clock already sets limits on dark matter.
  - *As a sense in space.* Two satellites comparing clocks hear gravitational waves from 3 mHz to 10 Hz ([Kolkowitz et al. 2016](https://arxiv.org/abs/1606.01859) · Published, Physical Review D 94, 124043, abstract). A network feels clumps of dark matter pass ([Derevianko and Pospelov 2014](https://arxiv.org/abs/1311.1244) · Published, Nature Physics 10, 933, abstract). A clock sent toward the Sun finds dark matter bound to it ([Tsai, Eby and Safronova 2023](https://arxiv.org/abs/2112.07674) · Published, Nature Astronomy 7, 113, abstract).
  - *Height by time:* a clock good to 10⁻¹⁸ reads height to centimeters ([Mehlstäubler et al. 2018](https://arxiv.org/abs/1803.01585) · Published, Reports on Progress in Physics, abstract).
- **Telescopes linked by entanglement.**
  - [Gottesman, Jennewein and Croke 2012](https://arxiv.org/abs/1107.2939) · Published, Physical Review Letters 109, 070503, read. Joining light directly stops at a few hundred meters. Shared entanglement allows any distance in principle. Their case: 30 km, about 1.5×10¹¹ entangled pairs a second, stars to magnitude 7.5.
  - [Khabiboulline et al. 2019](https://arxiv.org/abs/1809.01659), read, journal not confirmed. Memories cut that to about 200,000 pairs a second and 20 qubits a site, for a magnitude 10 star. Satellites give about 10,000 km.
  - *Shown in the lab, 2025 to 2026.* Harvard: memories 1.55 km of fiber apart, stations 6 m apart, 2 to 13 pairs a second, a weak laser for a star ([Stas et al. 2026](https://arxiv.org/abs/2509.09464) · Published, Nature 651, 326, main text read). USTC: cold atoms over 20 km of fiber, made thermal light ([Wang et al. 2025](https://arxiv.org/abs/2511.10988) · Preprint, abstract).
  - *What stands in the way.* The pair rate is about five orders short. A planet gives 10⁻¹⁶ to 10⁻¹⁸ photons in each time bin ([Huang et al. 2025](https://arxiv.org/abs/2505.04765) · Preprint, most read. Published, checked 2026-12-01 on arXiv’s record: Advances in Physics: X 11(1), 2026, [doi 10.1080/23746149.2025.2597311](https://doi.org/10.1080/23746149.2025.2597311)).
  - **No source read draws one across the solar system.** The widest stated is 10,000 km. By the agent’s arithmetic that gives 0.011 microarcseconds in green light.
- **A collider round the Moon.**
  - [Beacham and Zimmermann 2022](https://arxiv.org/abs/2106.02048) · Published, New Journal of Physics 24, 023029, read. About 11,000 km round, protons meeting at 14 PeV, a thousand times the LHC. 20 T magnets, about 550,000 of them, in a tunnel tens to hundreds of meters down.
  - Its beams lose 8.5 TW as light, so it draws about 10 TW: 0.07% of the sunlight on the Moon, or 6,700 km² of perfect panels.
  - It takes 13,200 t of rare earths, or about a million tonnes of iron-based superconductor. About 15 years to build. They place its start in the 2070s or 2080s.
  - *What stands by Year 0: nothing past the LHC,* the agent’s inference. CERN named the FCC-ee its preferred project on May 22, 2026, not yet approved, a decision “by 2028” ([CERN](https://home.cern/the-cern-council-decided-to-update-the-european-strategy-for-particle-physics/), press, read). China’s CEPC is out of the 2026 to 2030 plan ([CERN Courier 2025](https://cerncourier.com/a/cepc-matures-but-approval-is-on-hold/), press, read). The muon collider is research only.
  - *It may find nothing.* “Absolutely no guarantee we will produce new particles” at 100 TeV, Arkani-Hamed ([CERN Courier 2019](https://cerncourier.com/a/in-it-for-the-long-haul/), press, read). The paper itself promises no discovery.
  - *Past it.* At the strongest field physics allows, a machine for the Planck energy is about 10¹⁰ m round, a tenth of an AU ([Zimmermann 2018](https://arxiv.org/abs/1801.03170) · Published, Nuclear Instruments and Methods A, section 5 read). With 20 T magnets, by the agent’s arithmetic, the energy where forces may join needs a ring about 5,600 AU in radius, and the Planck energy about 100 light-years.
- **Not verified:** a firm date for LuSEE-Night, FARSIDE’s cost, the Beijing clock’s numbers, the FCC’s cost and dates.
- Why it matters: these four are the senses nothing at Year 0 comes near. Each has a published size, and two have a published price in power or time.
- Weighed 2026-11-12, and none used. The Dark Ages Array and linked telescopes were set aside 2026-11-11. The collider and the clocks were set aside 2026-11-12, by the design’s rule for a sense: the collider’s own paper promises no discovery, the clocks’ likeliest answer is that the constants hold, and neither changes what we can do. [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise).

### New senses: the dark ages, a second read, 2026-11-11

Gathered by the same agent on a second pass, for what a dark ages array would settle and how big it must be. Pages were read through an extracting fetch that stops at 100,000 characters. Not yet used. It corrects the first read above on one point: the floor that simple inflation predicts is itself disputed.

- **What is known by Year 0 without it. Nothing is detected.**
  - The number that tells one beginning from another, f_NL, is −0.9 ± 5.1 from Planck 2018 (search summary), −0.1 ± 5.0 from its last maps ([Jung et al. 2025](https://arxiv.org/abs/2504.00884) · Published, A&A 702, A204, abstract), and −3.6 ± 9 from DESI ([Chaussidon et al. 2024](https://arxiv.org/abs/2411.17623) · Preprint, abstract).
  - SPHEREx, launched March 11, 2025, maps the sky four times in two years and promises “at least f_NL = 1 (2 sigma)”, so about ± 0.5 ([its team](https://spherex.caltech.edu/page/the-origin-of-the-universe), press, read). No result yet. CMB-S4 lost its funding in July 2025 (search summary).
  - The agent’s inference: by 2040 we know it to about ± 0.5 to 1, and nothing shows unless it is above about 2.
  - The working line: a beginning with several fields often gives more than 1, and one with a single field under 0.01 (SPHEREx’s team. [Alvarez et al. 2014](https://arxiv.org/abs/1412.4671) · Preprint, abstract).
- **Whether the single-field floor can be seen at all. Disputed.**
  - To an observer inside the universe the predicted 0.015 leaves no mark ([Pajer, Schmidt and Zaldarriaga 2013](https://arxiv.org/abs/1305.0824) · Published, Physical Review D 88, 083502, abstract).
  - A smaller floor survives, about 0.004, with a different shape ([Cabass, Pajer and Schmidt 2017](https://arxiv.org/abs/1612.00033) · Published, JCAP, half read).
  - Against: the 0.015 “cannot be gauged away”, so it is real ([Matarrese, Pilo and Rollo 2021](https://arxiv.org/abs/2007.08877) · Published, JCAP, abstract).
  - Muñoz, Floss and Bull still aim at 0.015.
- **How big for each goal.** No paper gives sizes with the receivers’ own noise counted.
  - [Muñoz, Ali-Haïmoud and Kamionkowski 2015](https://arxiv.org/abs/1506.04152), read: with the sky’s limit alone, one slice at 1 arcminute gives 1.3. Every slice at 0.1 arcminute gives 0.12, or 0.03 with channels of 0.1 MHz. That detail needs antennas 350 km apart or more. To truly reach the limit at 1 arcminute takes a filled array 3,500 km across for 2 years.
  - [Bull, Guandalin and Addis 2024](https://arxiv.org/abs/2403.16955), read: three stages, 500 antennas over 1 km, 10,000 over 5 km, 100,000 over 10 km, 5 years each at half time. Best case 0.01. Receiver noise is left out.
  - [Floss et al. 2022](https://arxiv.org/abs/2201.08843), read: under 10 km could reach 0.01 with no noise. 100 to 1,000 km shows which particles were there.
  - With noise counted, [Mondal and Barkana 2023](https://arxiv.org/abs/2305.08593), read: 10 km² is about 400,000 stations of 25 m², and finds the pattern at redshift 30 in 1,000 hours. 100 km² over 10,000 hours weighs the neutrinos to 0.010 eV. It gives no f_NL.
  - [Koopmans et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8416573/) · Published, Experimental Astronomy 51, 1641, two thirds read: 10 km² for redshift 30, 100 km² for 50, over 5 years, a core 10 km across and arms to 100 km.
  - The agent’s summary: ± 1 takes tens of km. ± 0.1 takes 170 to 350 km and every slice. ± 0.01 takes gravity’s own pattern known almost perfectly.
- **Particles too heavy for any machine.**
  - Particles as heavy as the young universe’s growth rate would leave a mark in this pattern, and its angle gives their spin ([Arkani-Hamed and Maldacena 2015](https://arxiv.org/abs/1503.08043) · Preprint, abstract).
  - That rate is at most 4.7×10¹³ GeV (search summary), about 3 billion times the LHC by the agent’s arithmetic. It is a ceiling, and could be far lower.
  - Particles joined to the rest only by gravity are “unlikely to ever be detected”. Stronger ties show with about 10 to 100 km ([Meerburg et al. 2017](https://arxiv.org/abs/1610.06559), most read).
  - A search of Planck’s maps in 2025 found nothing (search summary).
  - The agent’s safer wording: “the sky before the stars may hold traces of particles too heavy for any machine.”
- **What stands in the way.**
  - Our galaxy’s own radio glow is about 300,000 times the dark ages’ dip and over 10 million times its ripples. Removing it must be good to 1 part in a million (Mondal and Barkana 2023).
  - Gravity’s own pattern is 100 times the first one at f_NL of 1. A 1% error in modelling it shifts the answer by 10 (Muñoz et al. 2015).
  - The Moon: +90 °C to −170 °C, no workable power through the night, dust “yet to be quantified”, and a fully quiet far side “unrealistic” once satellites orbit it ([Brinkerink et al. 2025](https://arxiv.org/abs/2504.03418) · Preprint, read).
- **The EDGES dip.** A dip at 78 MHz twice as deep as any prediction ([Bowman et al. 2018](https://arxiv.org/abs/1810.05912) · Published, Nature 555, 67, abstract). SARAS 3 rejects it at 95.3% ([Singh et al. 2022](https://arxiv.org/abs/2112.06778) · Published, Nature Astronomy, abstract). Nothing since confirms it (search summaries). Not formally settled, the weight against.
  - If real, it would mean dark matter lighter than a few protons that cools the gas ([Barkana 2018](https://arxiv.org/abs/1803.06698) · Published, Nature 555, 71, abstract).
- **Toward Year 0:** at best one antenna’s reading of the whole sky and a pathfinder of about 1,000 antennas, the agent’s inference.
- **Not verified:** any SPHEREx result, Silk’s “millions of antennas over 100 km” at its source, and any forecast of f_NL with receiver noise counted.
- Why it matters: the array’s finest answer may not be there to find, and its game holds no lead or danger. What it would surely give is the first map of the time before stars.
- Set aside 2026-11-11, the designer’s pick: the Dark Ages Array is not built. Kept here in case a use in play is found.

### New senses: gravitational waves and the oldest backgrounds, 2026-11-11

Gathered by a third research agent, for the same pick. Full texts were read through a summarizing fetch, often cut at 100,000 characters. Not yet used.

- **What stands by Year 0.**
  - *LISA.* Adopted January 25, 2024, launch about 2035. Three craft 2.5 million km apart, hearing 0.1 mHz to 1 Hz, 4.5 years of science in a 6.25 year life ([Colpi et al. 2024](https://arxiv.org/abs/2402.07571) · Study, abstract. [Wikipedia](https://en.wikipedia.org/wiki/Laser_Interferometer_Space_Antenna), partly read). So Year 0 falls mid-mission, the agent’s inference. NASA’s share was cut then partly funded for 2026, and ESA took over its telescopes in May 2026.
  - *The Einstein Telescope.* No site yet: a triangle under the Meuse-Rhine border, or two detectors in Sardinia and Lusatia. A decision in 2027, building from 2028 at the earliest, about 7 years, about 2 to 2.3 billion euros ([Physics World 2025](https://physicsworld.com/a/physicists-set-to-decide-location-for-next-generation-einstein-telescope/), press, read. [EMR](https://www.einsteintelescope-emr.eu/en/faq/), press, read). So 2035 at the earliest.
  - *Cosmic Explorer.* Arms of 40 and 20 km, still in design, with no site and no construction money ([Datrier et al. 2025](https://arxiv.org/abs/2509.05430) · Preprint, abstract. Published, checked 2026-12-01 on arXiv’s record: conference proceedings, [doi 10.1088/1742-6596/3177/1/012093](https://doi.org/10.1088/1742-6596/3177/1/012093)).
  - *On the ground now.* LIGO, Virgo and KAGRA’s fourth run ended November 18, 2025 with about 250 candidates ([LVK](https://ligo.org/ligo-virgo-kagra-collaboration-successfully-wraps-up-its-fourth-observing-run/), press, read). LIGO-India broke ground April 23, 2026, aiming at 2030 ([LIGO Lab](https://www.ligo.caltech.edu/news/ligo20260423), press, read).
  - *Pulsar timing.* A hum at waves years long, at 3 to 4 sigma, its source unsettled ([Agazie et al. 2023](https://arxiv.org/abs/2306.16213) · Published, ApJ Letters, abstract. [Agarwal et al. 2026](https://arxiv.org/abs/2606.28554) · Preprint, abstract: 3.32 sigma). The agent found no 5 sigma result.
- **Drawn past those.**
  - *DECIGO.* Four clusters of three craft, arms of 1,000 km, 0.1 to 10 Hz ([Kawamura et al. 2020](https://arxiv.org/abs/2006.13545) · Published, PTEP 2021, abstract). No cost.
  - *The Big Bang Observer.* Twelve craft in four triangles 50,000 km on a side, 300 W lasers, 3.5 m mirrors. It must subtract 10⁵ to 10⁶ mergers to hear what lies under them, and a loss of 2 to 4 times in sensitivity ends its main goal ([Cutler and Harms 2006](https://arxiv.org/abs/gr-qc/0511092) · Published, Physical Review D 73, 042001, partly read). No cost or date.
  - *μAres.* Three craft trailing Mars, 395 million km apart, and a second triangle tilted 90°. It hears down to about 10⁻⁷ Hz: about 10⁵ pairs of white dwarfs and about 10³ pairs of giant black holes spiralling in ([Sesana et al. 2021](https://arxiv.org/abs/1908.11391) · Published, Experimental Astronomy 51, partly read). No cost or mass.
  - *The outer Solar System.* Arms of 10 to 30 AU, 10 W lasers, small mirrors ([McQuinn and McGrath 2025](https://arxiv.org/abs/2411.15072) · Published, ApJ 991, 106, abstract).
  - *On the Moon.* LGWA, four seismometers in a shadowed polar crater, the Moon itself the antenna ([Ajith et al. 2025](https://arxiv.org/abs/2404.09181) · Published, JCAP, partly read). LILA, a 40 km triangle ([Jani et al. 2025](https://arxiv.org/abs/2508.11631) · Preprint, read). No dates or costs.
- **How fast the universe grows.** Still open: 73.50 ± 0.81 near us against 67.24 ± 0.35 from the early universe, 7.1 sigma apart ([Casertano et al. 2026](https://arxiv.org/abs/2510.23823) · Published, A&A, search summary).
  - Mergers with a seen flash measure it on their own: about 50 for 2%, about 100 for 1% ([Chen, Fishbach and Holz 2018](https://arxiv.org/abs/1712.06531) · Published, Nature, read). Its forecast of 2% by about 2023 was not met. All events to 2025 give 75.4, +12.8 and −9.1 ([LVK 2026](https://arxiv.org/abs/2509.04348) · Published, ApJ Letters, abstract).
  - The Einstein Telescope and Cosmic Explorer together reach under 1% in a few years and 0.2% in a decade ([Menote and Marra 2026](https://arxiv.org/abs/2510.18752) · Published, JCAP, abstract).
  - Ours: so if they stand, this is settled within a decade of Year 0 with no new build.
- **Waves from the first instant.**
  - By the microwave sky: r under 0.036 today ([BICEP/Keck 2021](https://doi.org/10.1103/PhysRevLett.127.151301) · Published, Physical Review Letters 127, 151301, abstract). LiteBIRD reaches about 0.001, and now aims at Japan’s fiscal 2036, not 2032 ([ISAS/JAXA](https://www.isas.jaxa.jp/en/missions/spacecraft/future/litebird.html), press, read).
  - Heard directly: the Big Bang Observer hears r of 0.01 and misses 0.001. DECIGO as drawn misses 0.01. LISA falls far short ([Campeti et al. 2021](https://arxiv.org/abs/2007.04241) · Published, JCAP, read).
  - The agent’s inference: if r is under 0.001, nothing yet drawn hears it directly.
- **Neutrinos from the first second.**
  - PTOLEMY would catch them on tritium bound to graphene, 4 to 8 a year from 100 g (search summary). A demonstrator is being built at Gran Sasso.
  - Binding the tritium smears the electron’s energy by 0.17 to 0.75 eV, where 0.02 is needed ([Cheipesh, Cheianov and Boyarsky 2021](https://arxiv.org/abs/2101.10069) · Published, Physical Review D 104, 116004, read). PTOLEMY agrees and proposes nanotubes ([Apponi et al. 2022](https://doi.org/10.1103/PhysRevD.106.053002) · Published, Physical Review D 106, 053002, read).
  - **Not forbidden, but no working design exists.**
- **Made things, and dark things near us.**
  - LIGO could hear a craft of Jupiter’s mass pushed to 0.3 c within 10 to 100 kpc, or of the Moon’s mass within 1 to 10 pc ([Sellers et al. 2022](https://arxiv.org/abs/2212.02065) · Preprint, abstract).
  - Dark bodies of 10⁷ to 10¹¹ g crossing the Solar System would tug DECIGO’s masses ([Thoss and Loeb 2025](https://arxiv.org/abs/2507.19577) · Preprint, abstract).
  - A quiet black hole alone sends no waves. The agent found no paper that says otherwise.
- **Not verified:** costs for LISA, Cosmic Explorer, DECIGO, LGWA and LILA, and the date of the next LIGO run.
- Why it matters: Year 0 already has a wave sense in space, so a build must be far wider to earn its place. μAres and the outer Solar System arrays are the drawn ones. The first second’s neutrinos have no design, and the first instant’s waves may be too faint for any.
- Not yet used. They wait on the designer’s picks.

### New senses: a wave array as a watch for dark craft, 2026-11-11

Gathered by a research agent, to test whether a gravitational wave array could feel a dark craft cross our system by its pull. Full texts were read through a summarizing fetch, with no figures. The arithmetic for our own craft is the agent’s, checked against two published cases. **It can’t, for any craft we draw.**

- **The physics.** A mass passing a free-floating mirror tugs it. For a fast pass only the kick survives, 2GM over the miss distance and the speed, so a signal falls as the craft speeds up ([Thoss and Loeb 2025](https://arxiv.org/abs/2507.19577) · Preprint, read). 1,000 t at a tenth of light speed tugs like 10 t at 300 km/s, the agent’s arithmetic.
  - Thoss and Loeb write of natural bodies at 300 km/s, 10 to 100,000 t, passing DECIGO or the Big Bang Observer. They name asteroids, comets and 3I/ATLAS, and no craft. “Several million km” is the most any array reaches.
  - Earlier work agrees: [Seto and Cooray 2004](https://arxiv.org/abs/astro-ph/0405216), [Adams and Bloom 2004](https://arxiv.org/abs/astro-ph/0405266), [Hall et al. 2018](https://arxiv.org/abs/1605.01103), [Jaeckel, Schenk and Spannowsky 2021](https://arxiv.org/abs/2004.13724), each read. LISA feels 10¹⁷ g within 5 million km, about once a decade at best.
- **Our craft, how close each must pass a mirror,** at a signal 6 times the noise, the agent’s arithmetic:
  - *A bullet, 1,000 t at a tenth of light speed:* 190 km for DECIGO, 10 km for the Big Bang Observer, 13 m for LISA, 11 m for μAres. A typical miss is 100 million km. The chance on a line toward Earth is about 5 in a million million for all twelve of DECIGO’s craft.
  - *A fuelled craft of 40,000 t braking in,* on its slow last leg: 5,000 to 10,000 km of a DECIGO mirror, and its engine shows it anyway.
  - *A probe of 1 to 100 t at 30 km/s:* 100 to 1,100 km of a DECIGO mirror.
  - *A watcher of 1 kg:* 3 km.
  - A fence of mirrors at 1 AU that no bullet could pass unseen would take about 2.5 million million of them, for 75 minutes’ warning.
- **Hearing a bullet thrown at its home star.** The wave from a mass pushed in a line goes as its mass times its speed squared ([Sellers et al. 2022](https://arxiv.org/abs/2212.02065) · Preprint, read). LIGO could hear Jupiter’s mass pushed to 0.3 c across our galaxy. 1,000 t to a tenth of light speed, 50 ly off, falls short by 10¹⁴ or more for the best array drawn, the agent’s arithmetic.
- **Other ways.** Pulsar timing feels only bodies of 10²⁰ kg within 1 AU ([Jennings, Cordes and Chatterjee 2020](https://arxiv.org/abs/1910.08608), read). LISA Pathfinder felt 54 dust grains strike it in 4,348 hours ([Thorpe et al. 2019](https://arxiv.org/abs/1905.02765), search summary). The agent found nothing published on arrays as craft detectors.
- **False alarms.** Asteroids pass LISA’s mirrors about 0.08 to 2 times a year, sources disagreeing. One fast kick can’t tell a body’s mass from its speed or its distance.
- **Not verified:** any figure, DECIGO’s noise below 0.1 Hz, and whether Thoss and Loeb or Sellers are in journals yet.
- Why it matters: a bullet coasting dark stays dark to every sense we know how to build. The X-Ray Watch’s limit stands.
- Set aside 2026-11-11: a wave array as a watch for craft. A wave array for wonder alone is still open.

### New senses: the far side as a reader of worlds, 2026-11-11

Gathered by a research agent, to test whether our Far-Side Array could tell if a near world has a magnetic field, and whether that should change its odds of air and life. Read through an extracting fetch, many sources as search summaries only. **It holds in part:** for rocky worlds of red dwarfs within about 33 ly, with long antennas, and on one untested scaling law.

- **What the studies claim.**
  - A world’s field makes radio at 2.8 MHz a gauss. Earth’s air blocks all below about 10 MHz, which is 3.6 G, and Earth’s own field tops out near 1.8 MHz (the agent’s arithmetic). So only space or the Moon hears an Earth-strength field.
  - [Burns et al. 2019, FARSIDE](https://arxiv.org/abs/1911.08649) · Study, passages read. 128 antennas of 100 m across 10 km, 0.1 to 40 MHz. Its aim is this: field strength, day length and a “convective interior” for rocky worlds of red dwarfs out to 10 pc, and star storms that far. Its noise is 230 µJy in 1,000 hours at 200 kHz.
  - [Vidotto, Feeney and Groh 2019](https://arxiv.org/abs/1906.07089) · Published, MNRAS 488, 633, extracts. A world gives back as radio about 1 part in 100,000 of the star wind’s power on its field. Proxima b at 0.1 G: 180 µJy, or 1.6 to 2.6 mJy if its star’s wind is denser. GJ 674 b: 200 µJy to 4.6 mJy. YZ Ceti b, GJ 1214 b and GJ 436 b: about 83 µJy.
  - The agent’s arithmetic: quiet winds fall under FARSIDE’s reach, so it needs dense winds or storms. An Earth twin of a Sun-like star gives 0.02 to 2 µJy at 10 pc, hundreds of times too faint.
  - [Burns et al. 2026, FarView](https://arxiv.org/abs/2601.16170) · Study, passages read. It claims every known red dwarf world within 5 pc at 5 sigma, taking fields of 10 G. Its 10 m antennas lose reach below 7 MHz, so it would miss an Earth-strength field.
  - The agent’s arithmetic: below 1 MHz the ground an array covers sets its reach, not its metal. 200 km² gives about 120 µJy at 5 sigma.
- **Seen so far: no world’s own field, for sure.** “No current, unambiguous detection” ([Lazio 2024](https://arxiv.org/abs/2404.12348) · Published chapter, most read).
  - YZ Ceti’s bursts come from the star, perhaps driven by its world ([Pineda and Villadsen 2023](https://arxiv.org/abs/2304.00031) · Published, Nature Astronomy, abstract). GJ 1151’s known world can’t be the source. Tau Boötis b was not confirmed ([Turner et al. 2024](https://arxiv.org/abs/2403.16392) · Published, A&A 688, A66, abstract).
  - New, September 2026: radio placed on a planet itself, Beta Pictoris b, a giant 63 ly off, with a field of at least 1.25 kG ([Ortiz Ceballos et al. 2026](https://arxiv.org/abs/2609.16720) · Preprint, abstract). It says nothing of rocky worlds.
- **Star storms.** The first seen from another star: a burst from the red dwarf StKM 1-1262 ([Callingham et al. 2025](https://arxiv.org/abs/2511.09289) · Published, Nature 647, 603, abstract). One more in 107 star-years of data, corrected 2026-11-12 from two ([Konijn et al. 2025](https://arxiv.org/abs/2511.09296) · Published, A&A 703, A198, abstract). A far-side array hears the brightest out to 10 pc.
  - Red dwarf worlds may take 0.5 to 5 storm hits a day, and shielding against them needs tens to hundreds of gauss (Kay et al. 2016, arXiv 1605.02683, search summary).
- **Whether a field helps a world keep its air. The evidence is split.**
  - *No, or the other way.* Venus, Earth and Mars all lose 0.5 to 2 kg a second, field or none (Gunell et al. 2018, A&A 614, L3, search summary). The shield idea “should be changed” ([Gronoff et al. 2020](https://arxiv.org/abs/2003.03231) · Published, abstract).
  - *Yes, round red dwarfs.* Proxima b loses about 100 times what our worlds do with no field, and less with one (Dong et al. 2017, arXiv 1702.04089, search summary).
  - *It depends.* Its influence “is uncertain and depends both on its strength and configuration” ([Kubyshkina et al. 2026](https://arxiv.org/abs/2602.15507) · Accepted, Space Science Reviews, two sections read). Earth’s field was 30 times weaker for millions of years with no clear loss of air.
  - **The agent’s plain statement,** for how much oftener a red dwarf’s world with a field keeps its air. Lowest: no oftener. Central: 1.1 to 1.3 times. Highest: twice or more.
- **What else the radio tells.** Field strength, from its top frequency: shown for brown dwarfs. Day length: shown for brown dwarfs, only proposed for planets. A molten, turning core and moons: proposed only.
- **Told from made radio.** Natural radio is bursty and turns one way, near 100% circularly polarized. Made radio is steady and unpolarized ([Garrett 2026](https://arxiv.org/abs/2605.10212) · Preprint, most read). Below 1 MHz a living world’s own aurora outshines its broadcasts, the agent’s inference.
- **Not verified:** any count of worlds in reach, and whether a red dwarf’s dense wind lets radio that low escape at all, the agent’s own worry.
- Why it matters: our Far-Side Array reads nothing in the game since the neighbors were retired. This would be its work, for the red dwarf worlds within 33 ly, which are the ones our telescopes find hardest to split from their stars.
- Used: the Far-Side Array’s work, built 2026-11-11, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). The designer’s picks: it finds worlds too, and a world with a field keeps its air about 1.2 times as often. `calcs/senses.py` holds the shares, the brightness and the reach. Star storms and what else the radio tells are not used.

### Tools that change play: antimatter by the tonne, and faster craft, 2026-11-11

Gathered by a research agent, for what antimatter made with a Solar Swarm’s power would give. It updates the two entries above that set antimatter aside as absurd in cost. Read through OCR and summarizing fetches. Every drive here is a concept study, most by one author. Used from 2026-11-12, by the entry below it.

- **Making it.** With the swarm, energy stops being the bar.
  - Today about 4×10⁻¹⁰ of the energy in comes out as antimatter, nanograms a year ([Schmidt et al. 1999](https://ntrs.nasa.gov/citations/19990110316) · Study, Journal of Propulsion and Power 16, most read). All ever made is about 18 ng ([LaPointe 2020](https://ntrs.nasa.gov/citations/20200001904) · Study, NASA slides, read).
  - A plant built for it: 3.9×10⁻⁵ with known technology (Schmidt). 10⁻⁴ “maximum predicted”, Forward as Frisbee quotes him. Each antiproton comes with an ordinary partner, so never more than half.
  - Joules a kilogram: 1.1×10¹⁹ at best, 9×10²⁰ central, 2.3×10²¹ at worst, against 2.3×10²⁶ today.
  - The agent’s arithmetic: a thousandth of the full swarm makes about 4 million tonnes a year on the central figure.
- **Keeping it. Not shown.** About a million antiprotons in one trap. 92 carried by truck for half an hour on March 24, 2026 ([Physics World](https://physicsworld.com/a/researchers-at-cern-transport-antiprotons-by-truck-in-world-first-experiment/), press, summary read). Pellets of frozen antihydrogen held by magnets are proposed and never made. Frisbee calls storage “a potential show-stopper”. 92 antiprotons is 22 orders short of a gram, the agent’s arithmetic.
- **The drives.**
  - [Frisbee 2003](https://hdl.handle.net/2014/38278) · Study, AIAA paper, read by OCR. Its number reads 2003-4696 in the paper, 4676 as usually cited. Exhaust at a third of light speed, since only 22% of the fuel’s mass leaves as charged pions and 38% as gamma rays. One stage gives a quarter of light speed. To 40 ly at half of light speed, stopping there: four stages, 100 t carried, about 39 million tonnes of antimatter, 128 years at a hundredth of a g.
  - Its waste heat is the limit on thrust: 207,000 TW of gamma rays, a radiator hundreds of km long.
  - [Keane and Zhang 2012](https://arxiv.org/abs/1205.2281) · Preprint, read. A better nozzle gives exhaust at 0.69 c. An engine only, with no ship round it.
  - The agent’s arithmetic, braking by a second burn: 0.16 to 0.29 c on Frisbee’s exhaust, 0.33 to 0.57 c on Keane and Zhang’s, for fuel 5 to 20 times the ship.
- **What stops a faster ship.**
  - Dust wears a ship’s front by 5 kg a square meter over 6 ly at a tenth of light speed, 20 at a fifth ([Crawford 2011](https://arxiv.org/abs/1010.4823) · Published, Acta Astronautica, two sections read). [Hoang et al. 2017](https://arxiv.org/abs/1608.05284) gives about 8 times less. It grows as speed squared times distance.
  - Gas strikes as protons of 4.7 MeV at a tenth of light speed, 45 at three tenths, 145 at half (the agent’s arithmetic). Above three tenths bare electronics fail in minutes ([Semyonov 2018](https://arxiv.org/abs/1807.08608) · Published, Acta Astronautica, read).
  - No one has published a ceiling as one number. Semyonov says under 0.7 c.
- **Stopping.** A magnetic sail stops 1,500 t from a tenth of light speed in 0.37 ly ([Gros 2017](https://arxiv.org/abs/1707.02801) · Published, summary read). No one has studied one above that. By the agent’s stretch of his formulas, 3.4 ly and 21 years from three tenths, 9.5 ly and 35 years from half.
- **Being seen.** Its gamma rays don’t show at interstellar range. Its radiator’s light shows to Hubble at several hundred ly if aimed at us (Zubrin 1995, abstract through a blog). A search of the gamma-ray sky found none ([Harris 2002](https://arxiv.org/abs/astro-ph/0112490) · Published, JBIS 55, 383, summary read).
- **The agent’s verdict.** A craft of a thousand tonnes that stops: two to three tenths of light speed is defensible. Half has one published design, at 80 million tonnes for 100 t carried. Confidence is low.
- **Not verified:** Forward 1985 at its source, any magnetic sail above a tenth of light speed, and any ship drawn round the better nozzle.
- Why it matters: every craft in the game cruises at a tenth of light speed, ours and theirs. Antimatter would at most double or triple that, at a price in fuel and heat that only a swarm pays, and only if it can be kept at all.
- Used 2026-11-12, by the entry below.

### Antimatter by the tonne, read, 2026-11-12

Read for the first tool made from science, at the designer’s word: antimatter made on the Solar Swarm’s power, for craft past fusion’s tenth of light speed. Each source says how much was read. It builds on the entry above. Numbers from `python3 calcs/antimatter.py`.

- **[Keane and Zhang 2012](https://arxiv.org/abs/1205.2281)** · Preprint, arXiv 1205.2281. Read whole, 18 pages.
  - A magnetic nozzle 3.8 m long and 1.5 m round, at most 12.5 T, turns 85% of the charged pions’ momentum out the back. Callas’s, which Frisbee used, turned 36%, and needed 138 T. Simulated in Geant4.
  - The charged pions leave at 0.81 of light speed on average, by measured spectra, not Morgan’s 0.92 of 1974.
  - So their exhaust speed for the pions is 0.69 of light speed, where Frisbee had 0.33.
  - It quotes Frisbee 2008’s Table 5: 100 t to 40 ly at 0.42 of light speed and stopped, on four stages and 40 million tonnes of antimatter. At a quarter of light speed or less, two stages, with fuel “dramatically lower”.
  - Making and keeping it in bulk “may prove to be unfeasible or prohibitively difficult”.
  - Matters: it sets the engine. Used: `calcs/antimatter.py` `K_KEANE`.
- **[Schmidt et al. 2000](https://ntrs.nasa.gov/citations/19990110316)** · Published, J. Propulsion and Power 16, 923 to 928, as Keane and Zhang cite it. Read through its text layer: the abstract, the introduction and the sections on energy cost and on production, about a third.
  - The share of the wall plug’s energy that ends as antiprotons is 7.8×10⁻⁸ from the target times 5×10⁻³ at the plug, 3.9×10⁻¹⁰, at Fermilab.
  - A plant built for it, “based on existing technology”, one antiproton for 20 collisions and a tenth at the plug: 3.9×10⁻⁵, five orders better.
  - Each antiproton comes with an ordinary partner, so never more than half.
  - Past a gram, “a completely new production technology is necessary”. Safe storage at that scale is unsolved.
  - Matters: it sets what a joule buys. Used: `ETA_PLANT`, 2.3×10²¹ J a kg.
- **[LaPointe 2020](https://ntrs.nasa.gov/citations/20200001904)** · Study, NASA slides. Read whole, 38 slides.
  - Proton on antiproton gives about 3 charged pions and 2 neutral. The neutral ones become gamma rays at once. The charged carry 40% of the energy as motion.
  - All antiprotons ever made: about 18 ng, 15 of them at Fermilab.
  - A trap holds about 10¹² antiprotons, a picogram. Solid antihydrogen held off the walls by a magnetic bottle, or charged and held between electrodes, is proposed: “Critical area that still needs a lot of work!”
  - A dedicated factory could make milligrams to grams a Year.
  - Matters: the pions’ share. Used: `CHARGED_SHARE`, 22% of the mass.
- **[Physics World, 25 March 2026](https://physicsworld.com/a/researchers-at-cern-transport-antiprotons-by-truck-in-world-first-experiment/)** · Press. Read whole, by a reading agent.
  - 92 antiprotons rode a truck round CERN for 30 minutes, at up to 42 km/h, in BASE-STEP’s trap. Next, eight hours to Düsseldorf, its magnet held below 8.2 K.
  - Matters: storage is shown at no scale that counts, 22 orders short of a gram.
- **Frisbee 2003, AIAA 2003-4696.** Not read again. JPL’s server and its handle returned errors on 2026-11-12, and NASA’s record has no copy. Its figures are the OCR reading above: 0.01 g, radiators hundreds of km long, 0.5 of light speed on 39 million tonnes. The 2008 design Keane and Zhang quote is taken in its place, the cautious of the two.
- **This project’s arithmetic,** `calcs/antimatter.py`.
  - A rocket whose exhaust carries momentum k times its energy over c, the rest leaving as gamma rays and neutrinos, gains rapidity k times the log of its mass ratio. k is the pions’ mass share, times their momentum, times the nozzle’s share: 0.19 for Frisbee, 0.26 for Keane and Zhang, 1.39 times as much. Not the 2.1 of their two exhaust speeds, since a slower pion carries less momentum.
  - Frisbee’s stage weighs 30 times what it pushes on, and gives 0.22 of rapidity. Through the better nozzle, the same stage gives 0.31. Two of them, one to go and one to stop: 0.30 of light speed, and 447 t of antimatter for each tonne landed.
  - At Frisbee’s hundredth of a g: 31 Years and 4.7 ly to reach that speed, and the same to stop.
  - A hundredth of the swarm’s power makes a sentinel’s 447 kt in a Year once the swarm has grown about 101 Years, and 10.5 Mt a Year once it catches all the Sun.
  - Its flame at the stop is about 3×10¹⁵ W of gamma rays, neutrinos and heat, pointed at the star it stops at.
- **Not verified:** Frisbee’s mass breakdown, at its source. Whether his radiators hold through the better nozzle. Any storage past a few antiprotons.

### Room-temperature superconductors, weighed, 2026-11-12

Read for the second tool the designer named: superconductors that work at room temperature. Weighed by the rule for senses and tools, and set aside. Each source says how much was read.

- **[Deng et al. 2026](https://arxiv.org/abs/2603.12437)** · Published, PNAS, doi 10.1073/pnas.2536178123. Read through its text layer: the abstract, the introduction, the results and the stability tests, about 60%.
  - The record at everyday pressure, 133 K in the cuprate Hg1223, stood from 1993 to 2026.
  - Squeezed to 10 to 30 GPa at 4.2 K, then released fast, it keeps up to 151 K at everyday pressure. Crystals 100 to 130 µm.
  - It lasts at least three days held at 77 K, and fades when warmed: 147 K fell to 143 K after a trip to room temperature. The authors call its stability “limited, both thermal and temporal”.
  - A transition at 172 K was seen once and never again.
  - Matters: the best everyday superconductor in 2026 is still 150 K short of a room, and holds only while kept cold.
- **[Trachenko, Monserrat, Hutcheon and Pickard 2025](https://arxiv.org/abs/2406.08129)** · Preprint, arXiv 2406.08129 v3. Read whole, by a reading agent.
  - Fundamental constants bound how fast a solid’s atoms can ring, about 3,680 K, and so the highest transition by phonons: 370 to 740 K, about 600 K at best.
  - An order of magnitude, for one mechanism. Nothing in it rules out room temperature.
  - Matters: physics allows it, so its existence is an open question, not a closed one.
- **Hydrides under pressure.** LaH10 superconducts up to 260 K at 190 GPa, as Deng et al. cite it. Not read at its source.
- **Not read:** Dolui et al. 2024, PRL 132, 166001, a predicted hydride at everyday pressure. Its publisher refused the fetch.
- **Where the game leans on superconductors.** Only our magnetic sails’ loops, Gros 2017’s, in a cold place: space. A loop out of a star’s light sits far below 150 K, where today’s cuprates already work. What sets a sail’s stop is its fibre’s strength and the gas, not its wire’s temperature (`calcs/speeds.py` `loop_weight`). Our grid’s losses are a few percent of its 5 TW.
- Used: the set-aside in HOLOS_GAME_CONCEPT.md, Science goes on.

### Earth’s air and the next ice age, 2026-11-12

Read for the Climate Hold, the designer’s picks (f) and (j): a small build for lore. Each source says how much was read. Numbers from `python3 calcs/climate.py`.

- **[Talento and Ganopolski 2021](https://esd.copernicus.org/articles/12/1275/2021/)** · Published, Earth System Dynamics 12, 1275. Read by a reading agent, sections 1 to 6, the tables and figures unread.
  - With none of our carbon, the next ice age “is expected to occur ~50 kyr after present”, full ice about 90,000 years on.
  - With 500 GtC burned, it is “highly unlikely in the next 120 kyr”. With 1,000, full ice first in about 550,000 or 600,000 to 700,000 years. With 3,000, not before 670,000.
  - The critical summer sunlight at 65° N for an ice age to start falls as the log of CO2: 466 W/m² at 280 ppm, by 77 W/m² for each unit of its log. They call that relation “not constrained by paleoclimate data”.
  - Matters: our carbon has put off the ice past any game. Used: `calcs/climate.py` `INCEPTION`.
- **Ganopolski, Winkelmann and Schellnhuber 2016,** Nature 529, 200. Not read: its publisher asked for a login. Its relation is taken as Talento and Ganopolski give it.
- **[Global Carbon Budget 2024](https://essd.copernicus.org/articles/17/965/2025/)** · Published, Friedlingstein et al. 2025, ESSD 17, 965. Read in part by a reading agent: the abstract and sections 3.2 to 3.7.
  - 710 ± 70 GtC from fossil fuels and land use, 1850 to 2023. About 11.4 GtC in 2024.
  - 419.31 ppm in 2023, rising 2.79 ppm that year, from about 278 ppm in 1750. About 44% of what we emit stays in the air.
  - Matters: by Year 0, at 2024’s rate, a sample, about 900 GtC burned and the air near 460 ppm.
- **[Realmonte et al. 2019](https://doi.org/10.1038/s41467-019-10842-5)** · Published, Nature Communications 10, 3277. Read through its text layer: the abstract, the energy table and the methods on each kind of plant, about half.
  - Taking CO2 from the air on solid sorbents: 0.668 to 1.122 GJ of electricity and 4.468 to 7.222 GJ of low heat a tonne. On liquid hydroxides, more.
  - The fastest growth they model is 30% a year. “The key factor limiting DACCS deployment is the rate at which it can be scaled up.”
  - The first plant design for it was the American Physical Society’s, 2011, a megatonne a year.
  - Matters: holding the air takes about 8% of Year 0’s electricity. Used: `ELEC_GJ`, `HEAT_GJ`, `GROWTH`.
- **Not read:** Keith et al. 2018 and Zickfeld et al. 2021, both refused. So how much the sea gives back as we draw carbon down is unmodeled: the Hold only stops the rise.
- **This project’s arithmetic.** The air gains about 5 GtC a Year at Year 0, 18 Gt of CO2. Taking it back takes 0.39 TW of electricity and 2.6 TW of low heat. Grown at 30% a year from one plant of a megatonne: 37 Years.

### Thought near its limits, 2026-11-12

Read for the tool the designer named “thought near its limits”. Each source says how much was read. Numbers from `python3 calcs/thought.py`.

- **[Ho, Erdil and Besiroglu 2023](https://arxiv.org/abs/2312.08595)** · Published, IEEE International Conference on Rebooting Computing 2023. Read through its text layer: all but the appendices, about two thirds.
  - The wall for ordinary chips, from the heat of switching transistors and charging wires: about 4.7×10¹⁵ operations a joule at 4 bits, 2.9×10¹⁴ at 16, with a spread of 0.7 orders at one standard deviation.
  - That is “another 290/1.4 ≈ 207-fold” past the H100’s 1.4×10¹² a joule.
  - Wires, not transistors, bound it. A switch must hold 1 to 2 orders over Landauer’s kT ln 2 to be reliable.
  - Reversible chips “are out of the scope”.
  - GPUs have doubled their operations a joule every 2.7 years for 15 years, as it cites an earlier count.
  - Matters: our Year 0 chips, 4×10¹³ a joule, sit about 7 times short of the wall. Used: `calcs/thought.py` `WALL_FP16`.
- **[Frank 2018, Physical foundations of Landauer’s principle](https://arxiv.org/abs/1901.10327)** · Published, Reversible Computation 2018. Only the abstract read.
  - Landauer’s floor binds information ejected into heat, not every step. So computing that recycles its charge can go below it.
  - Matters: past the wall lies reversible computing, shown only in test chips, so not built.
- **Used before:** Bennett and Landauer on dissipation, and Vaire Computing’s test chip of 2025, above.
- **This project’s arithmetic.** The wall is 7.2 times past us, 4.9 steps of a data center’s 1.5. At GPUs’ pace, 8 Years. An operation at the wall costs about 75,000 times Landauer’s floor at 300 K.

### Building atom by atom, weighed, 2026-11-12

Read for the last tool the designer named: machines that build atom by atom. Weighed, and set aside. Read by a reading agent. Each source says how much.

- **[Freitas and Merkle 2004, Kinematic Self-Replicating Machines](http://www.molecularassembler.com/KSRM.htm)** · Book, online. The contents, sections 4.11, 4.11.3 and 5.2 read whole. Appendix A’s table and Figure 5.6 are images, unread.
  - Their own assembler “remains, at present, only theoretical”, and would need “at least 3 orders of magnitude” more speed.
  - A target, not a measure: replicators of “on the order of 1000 seconds” would grow a millionfold in 200,000 seconds. At 20 doublings that is 20,000 seconds, so one figure is off tenfold, the agent’s arithmetic.
  - The only replicator built is a macroscale one of LEGO.
- **The Drexler and Smalley debate, 2001 to 2003.** Through Wikipedia’s quotes only. Neither the C&EN pages nor Scientific American was read.
  - Smalley: no room for the “fat fingers” of many manipulators, and atoms stick to the hands that move them.
  - Drexler: the ribosome has neither problem, and placement could run at megahertz.
- **[Mechanosynthesis](https://en.wikipedia.org/wiki/Mechanosynthesis)** and **[Molecular assembler](https://en.wikipedia.org/wiki/Molecular_assembler)** · Encyclopedia. About four fifths of each read.
  - Shown: single atoms moved by a microscope’s tip, mostly near absolute zero. Xenon by IBM in 1990, silicon by Oyabu et al. in 2003. Not read at their sources.
  - “Synthetic molecular assemblers have never been constructed.” Nanofactory proposals “do not include self-replicating nanorobots”.
  - The US National Academies, 2006, as cited there: the speed and error rates of building from the bottom up “cannot be reliably predicted at this time”.
  - Two preprints from CBN Nano Technologies, 2025 and 2026, claim carbon placed by a tip at 4 K. Not verified.
- **Why it matters.** It could only change play by speeding the Solar Swarm’s doublings, now Metzger et al.’s 2 Years. No source gives a measured copying time, and the only figures are targets that disagree with themselves. So any faster pace would be our invention.
- Used: the set-aside in HOLOS_GAME_CONCEPT.md, Science goes on.

### What sets a craft’s speed: gas, the magnetic sail, beams, wear, 2026-11-11

Gathered by a research agent, so that each craft’s speed falls out of physics, not a round figure: the designer’s word of 2026-11-11. It read through extracting fetches, and each source says how much. It corrects one figure the design has used since October: the gas a magnetic sail brakes on is far thinner between the local clouds than the 0.1 a cm³ we took everywhere.

- **The gas near the Sun.** Only ions brake a magnetic sail.
  - At the Sun, inside the Local Interstellar Cloud: 0.07 ± 0.01 electrons a cm³, hydrogen 19 to 26% ionized ([Slavin and Frisch 2008](https://arxiv.org/abs/0704.0657) · Published, A&A 491, 53, extract read). Sight lines through the local clouds give 0.06 to 0.21 (Redfield and Falcon 2008, as [Crawford 2011](https://arxiv.org/abs/1010.4823) quotes it).
  - 15 warm clouds lie within 15 pc, half within 5 pc, filling 5.5 to 19% of that space ([Redfield and Linsky 2008](https://arxiv.org/abs/0709.4480) · Published, ApJ 673, 283, extract read). The Sun leaves its own in about 3,000 years ([Linsky, Redfield and Tilipman 2019](https://arxiv.org/abs/1910.01243) · Published, ApJ 886, 41, extract read).
  - Between the clouds, three pictures. Hot gas at 0.004 to 0.005 ([Welsh and Shelton 2009](https://arxiv.org/abs/0906.2827) · Published, extract read). Warm gas lit by stars, 0.04. And 0.012 from pulsars’ dispersion, the only direct count ([Linsky and Redfield 2021](https://doi.org/10.3847/1538-4357/ac1feb) · Published, ApJ 920, 75, search summary).
  - Which stars sit in a cloud: Alpha Centauri, Epsilon Eridani, 61 Cygni and Epsilon Indi show astrospheres, which need a cloud’s neutral gas. Tau Ceti does not (Crawford 2011).
  - Crawford’s rule: take the lowest plausible gas for braking and the highest for wear.
- **The magnetic sail.** [Gros 2017](https://arxiv.org/abs/1707.02801) · Published, Journal of Physics Communications 1, 045007, read twice by extract.
  - Drag on the whole craft goes as the gas density, the speed squared and the loop’s reach. At the best current, a craft of mass m stops in 3.1 m over the protons’ mass density and the loop’s area. Reaching a tenth of its speed takes 1.84 times that distance over the starting speed, and a three-hundredth takes 5.2 times.
  - The loop weighs 0.18 kg a meter a million amps, and the craft is taken as twice its loop. The agent’s reduction: the craft’s mass in tonnes is 5,700 times the speed squared, in units of light speed, over the gas density and the stopping distance in ly. It gives back his own 1,500 t.
  - His cases: Proxima at a tenth of light speed in gas of 0.1, a 1,600 km loop, 1,500 t, stopping in 0.37 ly, 58 years in all. TRAPPIST-1 in gas of 0.005: 12,000 years.
  - It was fitted to his own runs at a hundredth of light speed and below, so a tenth is already a stretch along one scaling. No one has studied a magnetic sail above a tenth.
  - [Perakis and Hein 2016](https://arxiv.org/abs/1603.03015) · Published, Acta Astronautica 128, 13, extract read: magnetic drag fades at low speed, where an electric sail does better, and the two together beat either.
  - Starlight alone brakes at most 4.6% of light speed at Alpha Centauri A and 14.9% at Sirius ([Heller and Hippke 2017](https://arxiv.org/abs/1701.08803) · Published, ApJ Letters 835, L32, extract read).
- **A beam’s push.** [Kulkarni, Lubin and Zhang 2018](https://arxiv.org/abs/1710.10732) · Published, AJ 155, 155, extract read.
  - Light pushes with twice its power over light’s speed, 6.7 N a GW. A beam stays whole on a sail out to the sail’s width times the emitter’s over twice the wavelength. The speed reached there is the root of 4 times the power times that distance over the mass and light’s speed.
  - The share of the light’s energy that ends as motion peaks at 0.41 of light speed.
  - What limits it is the sail’s heat. Starshot’s takes 8.7 GW a m² at 0.2 g a m² and 625 K ([Parkin 2018](https://arxiv.org/abs/1805.01306) · Published, Acta Astronautica 152, 370, extract read). Silicon sails risk runaway above about 5 (search summary). No general speed limit is published.
- **Braking by the home beam.** Forward 1984 drew sails in stages, the outer ring turning the beam back on the inner: half of light speed to Epsilon Eridani on 75,000 TW, through a lens 1,000 km wide (not read, through secondary sources). It asks pointing to a millionth of a millionth of a radian, and its lens and laser held to 3 m ([Landis 1989](http://www.geoffreylandis.com/lightsail/Lightsail89.html) · Study, most read).
- **Wear.**
  - Dust between the stars, measured by Ulysses over 16 years: 2.1 ± 0.6 × 10⁻²⁴ kg a m³, a third of the figure Crawford used, with grains to a micron ([Krüger et al. 2015](https://arxiv.org/abs/1510.06180) · Published, ApJ 812, 139, extract read). So Crawford’s wear, scaled down by 3.
  - Why Crawford and Hoang differ: Hoang’s path holds 5 to 7 times less dust, and cuts grains at a micron. Hoang is the more careful on damage. Crawford’s density rests on measurement.
- **Radiation.** A proton’s range in graphite, from [NIST PSTAR](https://physics.nist.gov/PhysRefData/Star/Text/PSTAR.html), queried: 0.45 g a cm² at 19 MeV, a fifth of light speed. 2.1 at 45 MeV, three tenths. 16.7 at 145 MeV, half. 83 at 376 MeV, seven tenths. 1 to 2 cm of titanium is enough to three tenths, and meters at eight to nine tenths ([Semyonov 2009](https://arxiv.org/abs/physics/0610030) · Published, Acta Astronautica 64, 644, read).
- **Things thrown that never stop.** The agent found no reviewed study of heavy projectiles at such speeds. The nearest: the Galaxy’s magnetic field bends a charged gram craft 0.1 to 0.3 AU over 4 ly, so it must steer ([Hoang and Loeb 2017](https://arxiv.org/abs/1706.07798) · Published, ApJ 848, 31, extract read). Fixing a place by the stars is good to about 3 AU (Bailer-Jones 2021, search summary).
- **Not verified:** Forward 1984 at its source, how full of cloud space is beyond 15 pc, and any magnetic sail above a tenth of light speed.
- Why it matters: a craft that stops is bound by its braking, which depends on its speed, its mass and the gas it meets. So its best speed differs by trip, and no one number fits all craft. A craft that never stops is bound only by its push and its shield.
- Used: speed by physics, built 2026-11-11 for our craft that stop, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). `calcs/speeds.py` works each trip, and `game/lib/sim/speeds.ts` follows it. What other minds throw follows it since the same day. Our own bullets and flybys by beam are not yet moved.

### A beam’s sail: its mirror’s band, and whether the launch is seen, 2026-11-12

A research agent read these for two questions the Ship Beam raised. How much of each was read is marked.

- **The mirror’s band.** A sail fleeing a beam sees its light stretched by √((1+β)/(1−β)): 1.19 times at 0.17 of light speed, 1.57 at 0.42, 3.4 at 0.84.
  - Every sail study designs for a fifth of light speed only, a band 1.22 times wide. None goes further.
  - For gram craft, thin wins. [Parkin 2018](https://arxiv.org/abs/1805.01306) (full text) assumes 70% reflectance and says the band’s average “will likely be lower”. [Jin et al. 2020](https://arxiv.org/abs/2005.04840) (full text): the best is a silicon grating 107 nm thick, about 75% over the band. Santi et al. 2022 ([doi](https://doi.org/10.1038/s43246-022-00240-8), secondary summary only): a single layer is best for thrust. [Brewer et al. 2022](https://arxiv.org/abs/2106.03558) (full text) on multilayer sails and their cooling.
  - A quarter-wave stack of silicon on glass has a band of fractional width (4/π) asin((3.48 − 1.45)/(3.48 + 1.45)) = 0.54, edges 1.75 times apart: the textbook relation, which the agent checked. One pair weighs about 0.74 g a m², so a 1 g film holds one pair and has no true band.
  - A laser tuned through the push removes the problem: free-electron lasers, or a chain at stepped colors ([Kare 2002](http://www.niac.usra.edu/files/studies/final_report/597Kare.pdf), key passages read). [Lin et al. 2025](https://arxiv.org/abs/2502.17828) (first 40% read) call tuning ideal but “unrealistic with current and emerging laser technology”.
  - No source gives a hard top speed. From [Kulkarni, Lubin and Zhang 2018](https://arxiv.org/abs/1710.10732) (full text), push a watt falls as (1−β)/(1+β): 0.71, 0.41 and 0.09 at 0.17, 0.42 and 0.84 of light speed.
  - Abstract only: Atwater et al. 2018, Ilic, Went and Atwater 2018, Salary and Mosallaei 2020.
- **Ours, by logic.** The studies’ “thin wins” holds where the sail outweighs its load. Our Ship Beam’s sail carries 150 to 1,500 t, so a mirror of a few tonnes costs nothing. Four pairs, 2.94 g a m², reflect 99.6% across one band, and a sail outruns that band at 0.50 of light speed. A fifth pair gains a 150 t probe less push than it costs in weight. Until this date the calcs took a perfect mirror of 1 g a m², which no source supports.
- **Is the launch seen at its star?** No.
  - [Benford and Benford 2016](https://arxiv.org/abs/1602.05485) (full text): a craft is launched “toward where the stellar system will be when the starship arrives”. At 20 km/s the star drifts 10⁴ to 10⁷ beam widths, so “the beam is generally not observable from the target planetary system.”
  - The miss is (v/c)(1/β − 1) times the distance. For a star moving 30 km/s: 130 AU at 4.2 ly and 0.17 of light speed, 1,500 AU at 50 ly. The light that spills past the sail is about 0.0007 AU wide at 4.2 ly, the agent’s arithmetic, so the miss is 10⁴ to 10⁵ beam widths. Slow craft miss widest.
  - [Guillochon and Loeb 2015](https://arxiv.org/abs/1508.03043) and [Lingam and Loeb 2017](https://arxiv.org/abs/1701.01109) (both full text) treat only a third party on the beam’s line, as a brief burst. About a tenth of the light leaks past the sail near the start, and over 80% by the end (Parkin).
  - Off the beam, light scattered by the sail is far too faint: about 3 × 10⁻⁵ photons a m² a second at the star, the agent’s estimate.
  - A caveat: an emitter in orbit pivots the beam about the sail, sweeping tens to hundreds of AU at the star. A chance crossing could show, briefly.
  - Not read: Forward 1984, Lubin 2016.
- Why it matters: the mirror caps what our beam can throw, and the game says a launch beam is seen at its star, which the one source that treats it denies.
- Used: the mirror and its cap in `calcs/mercury.py` and `calcs/speeds.py`, and flyby probes thrown by the Ship Beam, built 2026-11-12, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). Bullets thrown by the beam, built the same day, take their speed from the mirror’s cap. That a launch is unseen at its star: used 2026-11-12, the designer’s pick, with one exception this project adds by logic. An awake old mind’s cold panels sit about 538 AU out, where 12 K lies round a Sun, so a beam that passes nearer than that crosses its works: sails within 21 ly, a flyby probe within 61. `calcs/speeds.py` `beam_miss`, [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#how-earth-learns). No source treats a target that wide.
- **How fast each star crosses our sky, added 2026-11-12.** No new source: the Gaia Catalogue of Nearby Stars (Smart et al. 2021, A&A 649, A6) and HYG 4.1, already this project’s census. Each star’s motion and parallax, for all 331,312 of the catalogue, came the same day from ESA’s Gaia archive, `external.gaiaedr3_gcns_main_1`, since CDS did not answer: the query is in `data/neighborhood-sources/esa-motions-query-adql.txt`. HYG adds the bright stars. So all 301,387 stars of the census have one. Their middle speed across our sky is 31 km/s, a tenth of them under 11 and a tenth over 72, this project’s count. Used: `data/gcns-326ly-drift.bin`, `calcs/speeds.py` `beam_miss`.
- **How bright each old mind’s star is, added 2026-11-12.** [Mamajek, A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt), version 2022.04.16 · A table kept online, which asks that [Pecaut and Mamajek 2013](http://adsabs.harvard.edu/abs/2013ApJS..208....9P), ApJS 208, 9, be cited. An agent read the first 40,000 of its 55,680 characters, which hold the whole table, and copied 24 rows from B8 to L5: absolute G, log of all the star’s light, and color. Its revision notes at the end were not read.
  - Used: 23 rows, A0 to L5, as absolute G against log L, in `calcs/minds.py` `lum_of` and `game/lib/sim/draw-minds.ts`. It gives each old mind’s star its light, and so how far out its 12 K works sit. G − V is Riello et al. 2021’s cubic, which `scripts/prepare-neighborhood.py` already used. A white dwarf or a giant is read as the dwarf that bright in G, this project’s shortcut.
  - This project’s check: Proxima 0.0017 Suns against 0.0016, Alpha Centauri A 1.5 and B 0.48.

### Past half of light speed: a beam in stepped colors, 2026-11-12

A research agent read these for one question: what lets a beam throw a sail well past half of light speed, toward the 0.9 another mind throws at. How much of each was read is marked. It found a flaw in our own Ship Beam on the way.

- **No study designs a sail for past a fifth of light speed.** Every design found stops at 0.2. So the choice is this project’s, by logic.
- **A laser that changes color, or a wider mirror.**
  - [Kare 2002](http://www.niac.usra.edu/files/studies/final_report/597Kare.pdf) · NIAC report, these passages read in full. Page 10: varying the wavelength is “potentially feasible with, e.g., free-electron lasers, but makes design of other optics (notably low-loss mirrors and large diffractive optics) much more difficult.” With a chain of lasers at fixed colors, the color the sail sees “can be kept within a narrow range, e.g., +/- 0.6% for a 0.12 c sail accelerated by 10 lasers.” Page 32: each laser in the chain “can be set to a different wavelength.” It names no laser technology.
  - [Santi et al. 2022](https://doi.org/10.1038/s43246-022-00240-8) · Published, Communications Materials 3, 16. Introduction, thermal section and conclusions read. It names both ways and takes the wider mirror, for 0.2 of light speed. TiO₂ sails survive 10 GW a m² only if they absorb under a ten-millionth. A single silicon layer at 1,064 nm is “thermally unstable even for very low k values”.
  - [Lubin 2016](https://arxiv.org/abs/1604.01356) · Published, JBIS 69, 40. Keyword search of the full text, six sections read. No tuned drive laser anywhere. Its reflector’s band is “about 20%”, and “higher bandwidth is possible with additional layers.”
  - [Kulkarni, Lubin and Zhang 2018](https://arxiv.org/abs/1710.10732) · Preprint as read, pages 1 to 7. Published as AJ 155, 155, logged above. It takes a mirror perfect at all colors. Diffraction “limits the maximum speed”: past where the spot outgrows the sail, the push falls as the square of the distance.
  - Forward 1984 · Could not be opened. Secondhand through Parkin 2018: metal sails, which absorb too much for more than 10 kW a m².
  - An unreviewed preprint, arXiv 2609.06156, sweeps a laser from 1,064 to 869 nm for 0.2 of light speed. Three sections read. It contradicts Kulkarni on how the push falls. Not used.
- **Lasers that tune.** Only a free-electron laser tunes across the 4.36 times a climb to 0.9 needs. Its record is 14 kW at about 2 microns ([Douglas et al. 2012](https://proceedings.jacow.org/IPAC2012/papers/weyb03.pdf), conference paper, first page and efficiency passages read), with under 1% of its beam’s energy drawn off as light. No measured wall-plug figure found.
- **Lasers that don’t, and are efficient.** Islands, not a span. All through search summaries, except Lubin: diodes near 0.98 microns at 67 to 70%, ytterbium fiber near 1.06 at 42 to 50% (Lubin 2016), thulium and holmium fiber near 2.0 at 50 to 73% slope efficiency. Erbium’s 1.55 is the band Holdman’s sail is designed for.
- **Whether many lasers stay in step while their color changes.** Nothing found that shows it.
- **Wide mirrors.** A stack’s band is the textbook relation, Δf/f = (4/π) asin((n₂ − n₁)/(n₂ + n₁)). Mirrors made cover 2.4 to 3.1 times (Lee and Nam 2006, J. Appl. Phys. 100, 083501, 16 pairs of silicon and glass, 1,050 to 2,500 nm, and sputtered commercial mirrors, 350 to 1,100 nm: both through search summaries). None found reaches 4.36. The agent’s arithmetic: three stacks of silicon and glass to cover it weigh 13 to 19 g a m².
- **What a sail’s film absorbs.** Coefficients are the agent’s conversion from tabulated values, unless a source is named.
  - *Silicon:* 11 a cm at 1.06 microns, 0.022 at 1.20, 0.000045 at 1.30 (Green 2008, through refractiveindex.info). 0.01 a cm at 3 microns, clear from 1.2 to 15 (Crystran’s data sheet for silicon, read).
  - *Silicon, hot or driven hard:* [Holdman et al. 2022](https://arxiv.org/abs/2110.06185) · Published, Advanced Optical Materials 10, 2102835, main text read in full. At 1 GW a m² and 1.55 microns with the best glass, a silicon and glass sail has a steady temperature of 177 K and an unsteady one of 516 K. It runs away “if the sail temperature reaches the 400–500 K range”, and melts above 5.4 GW a m².
  - *Glass:* 0.25 a cm at 2.5 microns, 27 at 2.73, 0.38 at 3.5, 6.9 at 4.6 (Franta et al. 2016, through refractiveindex.info).
  - *Calcium fluoride:* 0.00078 a cm at 2.7 microns, clear from 0.13 to 10, index 1.399 at 5 microns, 3.18 g a cm³ (Crystran’s data sheet for calcium fluoride, read). Whether it serves as a film in a sail is unsourced.
- **Heat.** Kare 2002, page 11: the light a film can take is its emissivity times σT⁴ over the share it absorbs. The agent’s arithmetic at 1.3 GW a m²: a film at 500 K may absorb under 3 parts in a million. A micron of silicon at 1.06 microns absorbs about a thousandth.
- **Dust during the push.** [Jaffe et al. 2023](https://arxiv.org/abs/2303.14165) · Published, Nano Letters 23, 6852, abstract and introduction read: one absorbing grain “can initiate a thermal-runaway process” in a silicon and glass sail. Not modeled here.
- Why it matters: our Ship Beam’s light was 1.06 microns on a mirror holding silicon, which the absorption figures contradict.
- Used, 2026-11-12: the swarm’s beams lase at 1.55 microns, on a mirror of silicon and calcium fluoride. `calcs/mercury.py` `BEAM_LAM` and `MIRROR_N`, [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). A seed ship leaves at 0.145 of light speed, not 0.17, a flyby probe at 0.37, not 0.42, and a rod of 30 t at 0.52.
- Used, the same day: the Wide Beam, Kare’s chain of fixed colors carried to nine tenths of light speed, from a patch of the swarm ten times as wide. `calcs/mercury.py` `WIDE_COLORS`, `calcs/speeds.py` `wide_beta`. The four colors, and that the chain holds past a tenth of light speed, are this project’s, by logic: each color is one of the efficient kinds above, and each lands inside the mirror’s band when it takes over.

### Stopping from a third of light speed: the loop, relativity and its fibre, 2026-11-12

Two research agents read these, for one question: can a magnetic sail stop a heavy craft from 0.2 to 0.4 of light speed, as a ship thrown by the Wide Beam would need. How much of each was read is marked. The answer reached back to every craft of ours that stops.

- **Gros’s relation, reread.** [Gros 2017](https://arxiv.org/abs/1707.02801) · Published, J. Phys. Commun. 1, 045007. Full text of arXiv v3 read, all 9 pages and both appendices.
  - His area: A = A_c [ln(I / (β I_c))]³, with A_c = 0.081 π R² and I_c = 1.55 MA. Best current 4.2 MA times β. Stop x = 3.1 m / (m_p n π R²). Wire 0.18 kg a metre for each MA.
  - All his runs are at 0.1 MA, from about a ten-thousandth of light speed to 0.065. He checked that paths scale with speed over current, whatever the loop’s width. Nothing above a tenth of light speed anywhere in the paper.
  - Our reduction, tonnes = 5,700 β² / (n x), is faithful: the agent’s rebuild gives 5,640. At fixed mass the stop grows as β² exactly, once the loop is fitted again to the speed.
  - His force is not relativistic. He says of his own fit that it “cannot be traced back, to our knowledge, to underlying physical arguments”, and that whether a bow shock forms is “not clear”.
  - Appendix A: “Additional supporting structures besides the tethers are hence not necessary.” No stress is worked.
- **Relativity.** The agent’s inference, and this project’s own, which agree: paths depend on current over the proton’s momentum, and the craft obeys M γ dv/dt = −2 A n m v². At fixed mass the stop is 1.8% longer at 0.15 of light speed, 5% at 0.25, 12% at 0.37, and takes 1.6%, 4.6% and 11% longer.
- **Anything above a tenth of light speed.** Nothing found that models magnetic or plasma braking from above 0.1 with relativistic ions.
  - [Zubrin and Martin 2000](http://www.niac.usra.edu/files/studies/final_report/320Zubrin.pdf) · NIAC report, not reviewed. Theory section, Table 3 and the brake section read. Its figure, 0.95 of light speed to about 4% in about 320 days with a 100 km loop, comes from a fluid law, D = 1.175 π (ρ μ^½ I R² V²)^⅔, used with relativity left out. The agent could not rebuild it from the report’s own equations. Gros has that current “right on the point where protons are not reflected at all” at a tenth of light speed.
  - [Perakis and Hein 2016](https://arxiv.org/abs/1603.03015) · Published, full text. Speeds to 0.1 only. 15% of the sail’s mass for tethers, with no derivation. A graphite shield over the coil’s front.
  - Freeland 2015, JBIS 68, 306 · Could not be opened. Secondhand: it finds Zubrin’s thrust about 3 times too high.
- **The loop holds itself together: the virial limit.**
  - [Tixador 2008](https://snf.ieeecsc.org/files/ieeecsc/slides/CR5_Final3_012008.pdf) · Review, full text. “The real limit of the energy stored in a SMES is mechanical. The virial theorem gives a relation between the minimum mass of the mechanical structure” and the stored energy: energy over mass is at most working stress over density, for a structure “in pure tension”.
  - [Hassenzahl 1988](https://escholarship.org/uc/item/0b08n8vh) · Lab report LBL-24993, full text by OCR. Derives it, and concludes that “apparent force cancellation cannot reduce the structural requirement”.
  - Moon 1982, J. Appl. Phys. 53, 9112 · Abstract only. Over thirty superconducting magnets weigh 2 to 10 times what the limit requires.
  - A loop’s outward force: [Démoulin and Aulanier 2010](https://arxiv.org/abs/1006.1785), section 2.4, after Shafranov. The pull round it is μ₀ I² / 4π times ln(8R/a) − 1.
  - The agents’ arithmetic, which this project repeated: for Gros’s own loop, 0.42 MA round 1,600 km, the pull is 390,000 N, 46 GPa on the bare wire, and the loop stores 3.7 × 10¹² J. No source applies the limit to a magnetic sail. Zubrin’s report gives a hoop stress 11 times lower for its sample, on an energy that leaves out the field near the wire, the agent’s reading.
- **The strongest fibres measured.**
  - [Bai et al. 2018](https://doi.org/10.1038/s41565-018-0141-z) · Published, Nature Nanotechnology 13, 589. Abstract and full supplement read, main text not. Bundles of 2 to 7 nanotubes over spans of 1.5 mm: 80 GPa on their walls, 43 GPa counting their hollow cores. No density given: at graphite’s 2.26 g a cm³, 35 MJ a kg, the agent’s inference.
  - [Zhang et al. 2024](https://doi.org/10.1126/science.adj1082) · Published, Science 384, 1318. Full text and supplement. The best yarn found: 8.2 GPa over 10 mm, 5.8 MJ a kg. Tubes “slip between each other”.
  - Zylon, 5.8 GPa and 3.7 MJ a kg ([Toyobo](https://www.toyobo-global.com/seihin/kc/pbo/zylon-p/bussei-p/technical.pdf), data sheet). Toray T1100G, 7.0 GPa and 3.9 MJ a kg ([Toray](https://www.toraycma.com/wp-content/uploads/T1100G-Data-Sheet.pdf), data sheet).
  - Graphene, 130 GPa intrinsic (Lee et al. 2008, Science 321, 385 · abstract only).
- **The wire under fire.** No source found on a sail’s wire at these speeds. The agent’s arithmetic from [Hoang et al. 2017](https://arxiv.org/abs/1608.05284), read in part: neutral hydrogen, which no field turns, holds a bare round wire near 105 K at 0.15 of light speed and 206 K at 0.37, above where it superconducts. The field does turn protons back, tens of km from the wire.
- Why it matters: every craft of ours that stops rested on a loop with no structure, which the virial limit contradicts.
- Used, 2026-11-12: `calcs/speeds.py` `loop_weight` and `rel`, [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). The fibre is Bai’s bundles, at break. A sentinel’s stop adds 14 Years in a warm cloud and 75 between, not 11 and 58. Seed ships and seed probes ride the Wide Beam, and stopping sets their speed.
- Not verified: Freeland 2015, Moon’s and Longmire’s books, and any fibre of nanotubes at length.

### Star storms: what the far side would hear, and what it settles, 2026-11-12

A research agent read these, for what a far-side array would hear of the storms red dwarfs throw off, and what a star’s storm rate says of its worlds’ air. How much of each was read is marked. It corrects one line above: Konijn et al. found one new burst, not two.

- **The two bursts caught from other stars.**
  - [Callingham et al. 2025](https://arxiv.org/abs/2511.09289) · Published, Nature 647, 603. Main text and Methods read. StKM 1-1262, an active M0 star 40.8 pc off, turning in 1.24 days, with a field near 300 G. A burst swept 166 to 120 MHz in about 2 minutes, 440 mJy at its peak, about 90% circular. Shock speed 2,400 ± 600 km/s. Rate: 0.84 in a thousand a day a star, for bursts that bright. A flare alone is ruled out by argument, with no flare seen.
  - [Konijn et al. 2025](https://arxiv.org/abs/2511.09296) · Published, A&A 703, A198. Full text but one appendix. 107 star-years of stars within 100 pc at 120 to 168 MHz. One new drifting burst, from LP 215-56, an M2.4 star 62 pc off that looks quiet: no flare in 77 days. Its law: one burst a star a year above 6.8 × 10¹³ erg/s/Hz, falling with slope −0.7, where the Sun’s is −0.81. The Sun’s curve lies “slightly below” their fit. They read the few bursts seen as a limit of sensitivity, not of storms. The paper disagrees with itself on one flare energy, the agent’s note.
- **How bright the Sun’s are.** 163 bursts from 2006 to 2023 average 35,000 solar flux units at 3 to 7 MHz ([Mohan et al. 2024](https://arxiv.org/abs/2410.00814), read in full). At 10 pc that is 0.08 mJy, the agent’s arithmetic. Only 3 to 4% of the Sun’s storms come with one ([Kumari et al. 2023](https://arxiv.org/abs/2305.18992), passages).
- **Why the far side.** On a star like Proxima the shock forms 10 to 20 star-widths out, which drops the burst to Earth’s cutoff or under it ([Alvarado-Gómez et al. 2020](https://arxiv.org/abs/2004.05379) · Published, ApJ 895, 47, abstract and passages). FARSIDE “would detect the equivalent of the brightest Type II and Type III bursts out to 10 pc” ([Burns et al. 2019](https://arxiv.org/abs/1911.08649), section 2.1). Neither it nor FarView gives a count a star a year.
- **Whether storms follow flares. Contested, and unmeasured.**
  - A field of 75 G holds in every storm of the Sun’s strength, and only those above about 3 × 10³² erg escape ([Alvarado-Gómez et al. 2018](https://arxiv.org/abs/1806.02828) · Published, ApJ 862, 93, abstract). A plasma flow in a lab moves freely at a field like 30 G and halts at one like 100 G ([Chen et al. 2026](https://arxiv.org/abs/2604.16156) · Published, PRL 137, 105201, abstract).
  - Storms seen on stars carry about a hundredth of what the Sun’s flare law gives ([Moschou et al. 2019](https://arxiv.org/abs/1904.09598) · Published, ApJ 877, 105, abstract).
  - Models scaled from flares give 15 to 60 a day for an active star, and overshoot what stars are seen to lose by orders of magnitude ([Odert et al. 2017](https://arxiv.org/abs/1707.02165), abstract and passages. [Leitzinger and Odert 2022](https://arxiv.org/abs/2212.09079), review, pages 7 to 13).
- **Which red dwarfs are active.** 26% of 125 near us, flaring at least 300 times oftener than the rest ([Medina et al. 2020](https://arxiv.org/abs/2010.15635), abstract and passages). 123 of 413 within 15 pc ([Pass et al. 2023](https://arxiv.org/abs/2306.00799), abstract). A star is one or the other, with few between, and its spin or light already tells which ([Pass et al. 2025](https://arxiv.org/abs/2504.01182), sections read).
- **What storms do to a world’s air.**
  - While one lasts: ion loss rose ten times at Mars in March 2015, and 1.9 times at Venus over 147 disturbances (in [Airapetian et al. 2020](https://arxiv.org/abs/1905.05093), passages).
  - But steady light does most: a Mars at Barnard’s Star loses its air 100 to 100,000 times faster than Mars does, with no storms counted ([Brain et al. 2026](https://arxiv.org/abs/2603.11561) · Submitted, abstract, table and discussion). Flares add a quarter to a star’s lifetime dose, and storms are not in that budget (Pass et al. 2025).
  - **No source gives how much likelier a stormy star’s world is to be bare.** The shoreline is drawn against light, never storm rate ([Berta-Thompson et al. 2026](https://arxiv.org/abs/2507.02136), draft, abstract and one section).
- **The agent’s own count,** from Konijn’s law at a 10 mJy floor: 0.13 storms a year from a star 10 pc off, 2.3 from Proxima’s distance, for an array of FarView’s size. Ours hears fainter, since its ground is wider.
- **Not verified:** Konijn’s law below 100 MHz, any storm rate for quiet stars, and the strongest of the Sun’s bursts.
- Why it matters: the array would settle a question open in 2026, and an honest look found no way to turn storms into a world’s odds of air.
- Used, 2026-11-12: star storms heard by the Far-Side Array, in [HOLOS_GAME_CONCEPT.md](HOLOS_GAME_CONCEPT.md#the-realistic-premise). `calcs/senses.py` holds the law, the floor and the count that settles it. Our universe’s answer is this project’s pick from the evidence above: storms do not follow flares. No world’s odds move.

### Monthly recheck, 2026-12-01

Four agents searched results since 2026-11-07, each told to give a link and say how it was read. What has no home above is here.

- **Gaia DR4** · The date holds: December 2, 2026, 12:00 CET ([Gaia news](https://www.cosmos.esa.int/web/gaia/news), read by the agent). No results yet.
- **Roman** · Science commissioning began October 22, 2026, and the instruments are aligned. First public images in early 2027 ([NASA’s Roman blog](https://science.nasa.gov/blogs/roman/), November 13, 2026, excerpt read by the agent). Its coronagraph saw first light on September 22, 2026. No Epsilon Eridani b image yet.
- **[Matthews et al. 2026](https://arxiv.org/abs/2603.08780)** on Epsilon Indi Ab · still accepted, ApJL, no journal reference.
- **JWST’s look at Alpha Centauri A’s S1** · still nothing published.
- **[Xuan et al. 2026, true masses of 13 cold Jupiters round red dwarfs](https://arxiv.org/abs/2611.31057)** · Preprint, November 23, 2026, submitted to AAS Journals. Abstract read by the agent. First true masses for GJ 328 b, GJ 649 b, GJ 849 b and c, and GJ 9066 c. HIP 79431 B is a brown dwarf. Not read here. See To check.
- **[Smith, McConnachie et al. 2026, four Milky Way companions from UNIONS](https://arxiv.org/abs/2611.34775)** · Preprint, November 25, 2026. Abstract read by the agent. Two likely faint dwarf galaxies, Boötes VI and Draco III, both 100 kpc or more out, and two fainter clusters.
  - Matters: none is among our ten galaxies.
- **Local Volume Database** · Still v1.1.2 by its tags, read by the agent through git. Its main branch has many commits since, to November 30, with new satellites and a WLM proper motion. A new release may come soon. We stay pinned to v1.1.2.
- **HYG** · still 4.1. **GCNS** · no successor yet, and DR4 may bring one.
- **Nearest black holes** · nothing new. Gaia BH1, about 1,560 ly, is still the nearest known. [Bambi 2026](https://arxiv.org/abs/2607.10982) is still v1.
- **[IEA World Energy Outlook 2026](https://www.cnbc.com/2026/11/19/data-center-electricity-demand-iea.html)** · November 19, 2026, search summary only, the IEA page refused. Data centers reach about 1,000 TWh by 2030 in its stated policies case. Not used. The IEA’s Energy and AI figures stay April’s.
- **Planetary defense** · NEO Surveyor still no earlier than September 2027. RAMSES launches April 2028. No rock with a Torino rating above zero. Search summaries.
- **Firefly’s [Blue Ghost Mission 2](https://fireflyspace.com/blue-ghost-mission-2)**, carrying LuSEE-Night · no earlier than 2027, page read by the agent. **AstroForge** · its own page now says DeepSpace-2 launches in 2027 ([AstroForge](https://www.astroforge.com/payload), read by the agent). **Chang’e-7** slipped to 2027, search summary.

## Gaia DR4, December 2026

Gaia DR4 came out on December 2, 2026. Read 2026-12-03, one day old, from [ESA’s DR4 pages](https://www.cosmos.esa.int/web/gaia/dr4), its [known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), and the [ESA Gaia archive](https://gea.esac.esa.int/archive/). Every query is in [data/neighborhood-sources/esa-dr4-adql.txt](data/neighborhood-sources/esa-dr4-adql.txt), the results in [data/neighborhood-sources/dr4/](data/neighborhood-sources/dr4/). No DR4 paper was read. Numbers marked *ours* are this project’s arithmetic.

- **[Gaia DR4, the release](https://www.cosmos.esa.int/web/gaia/dr4)** · Data, ESA Gaia archive, schema `gaiadr4`. ESA says the content is “pending one final update”.
  - 66 months of data. gaia_source holds about 2 billion sources, the best measured of 2.8 billion. Positions are at J2017.5. A star’s values now come from whichever pipeline fits it best, a binary’s from its orbit.
  - The tables used here. gaia_source, the main one. ap_xp and ap_rvs, with FLAME’s ages and luminosities. nss_two_body_orbit, nss_acceleration_astro, nss_multiple_orbits and nss_masses, the binaries and their orbits, each with a `_supp` table for bright stars. gaia_exoplanet_candidates, 9,595 rows. bh_two_body_orbit, 126 black hole candidates. nearest_stars_dynamics, accelerations for the stars within 10 pc. bright_source_astrometry, 49 of the 51 brightest stars. dr3_neighbourhood, which ties DR3 sources to DR4.
  - Known issues on release day that touch us. About 3 million binaries lost their parallax and motion in gaia_source, and the NSS tables still hold them. That also spoiled the DR3 to DR4 match for fast movers. ESA guessed under 20 sources, 40 Eridani B among them. 118,920 pairs of duplicate sources under 120 mas apart. Wrong astrophysical parameters for 71,213 sources. NSS bright-star solutions published late, in the `_supp` tables.
  - Matters: the census, the host list, the leads and the far black holes all draw on Gaia.

- **The census, rebuilt on DR4, 2026-12-03** · This project’s build. [calcs/fetch_dr4.py](calcs/fetch_dr4.py), [calcs/census_dr4.py](calcs/census_dr4.py).
  - DR4 has no nearby-star catalog yet, and its gaia_source is not clean this close. Within 50 ly it holds about 113,000 sources with a parallax at 10 sigma, where the GCNS has 1,152 objects. Nearly all are faint, badly fit, or barely move, as no star that close does. A parallax cut alone is not a census.
  - So the census is built from identity. Each GCNS object is followed to DR4 through dr3_neighbourhood. 9,177 take DR4’s astrometry outright. 357 more are matches the table missed, taken when the magnitudes agree within 0.3 and the positions within 1 arcsecond, or 3 when DR4 lost the star’s motion. 341 parallaxes come from the NSS tables, six of them, where ESA’s own fix reads two. 72 keep the GCNS’s values, 26 with no DR4 match and 46 with no usable DR4 parallax. 360 move past 100 ly.
  - A DR4 source no GCNS object matches joins only if its parallax is at 10 sigma, it crosses the sky at 5 km/s or more, its fit is clean or it has an orbit, and it is not a source-environment detection. 61 join within 100 ly, 7 within 50. All 7 within 50 ly are real stars the GCNS lacked: Gliese 54, Gliese 508 A, Gliese 569 B, Gliese 688, GJ 3125, Gliese 913, and Alderamin. Most are binaries DR4 now solves.
  - Epochs. DR4 positions move back from J2017.5 to J2016.0 along DR4’s own motion, the GCNS’s epoch. The Hipparcos stars stay at J2000.0.
  - Within 100 ly, 9,310 objects, where the GCNS has 9,281. Within 50 ly, 1,153 Gaia objects, where the GCNS has 1,151. With the Hipparcos stars, 1,159 objects in 1,021 bound systems, where DR3 gave 1,157 in 1,020, by calcs/hosts.py’s bound-pair test.
  - Refetched 2026-12-03, afternoon. The morning’s fetch, under launch-week load, had DR4 values for about 230 fewer stars, which kept DR3’s instead. The refetch changed only stars near 100 ly and one host, below.
  - Distances within 50 ly barely move. The median change is 0.05%. 40 hosts move over 1% and 7 over 5%. Each of the 7 is a red dwarf with a poor fit, a RUWE over 5 in DR3, as an unseen companion gives. Gaia 1800808220172866048 moves most, from 41.2 to 48.5 ly, then GJ 3421, from 29.4 to 33.1.
  - The Hipparcos supplement holds. Alpha Centauri A has no DR4 source and is not among the bright-star solutions. DR4’s source for Alpha Centauri B has a parallax of −2.3 ± 4 mas, so Hipparcos stays for both, and for Muphrid. HD 10307 still has a poor DR4 fit, RUWE 13, so Hipparcos’s distance stays.
  - The bright-star table gives Vega 130.01 ± 0.67 mas, 25.09 ly. Sirius, Procyon, Altair, Arcturus, Pollux, Capella, Castor and Fomalhaut get positions only.
  - Used: .cache/gcns-100ly-dr4.csv and data/neighborhood-sources/dr4/census-100ly.csv. The atlas’s 326 ly sky and its 100 ly census are not rebuilt. The same identity method would serve, with the GCNS’s 331,312 objects.

- **The hosts, rebuilt on DR4, 2026-12-03** · This project’s build, [data/hosts-50ly-dr4.csv](data/hosts-50ly-dr4.csv). The DR3 list, data/hosts-50ly.csv, stays as it was, as a record. Since 2026-12-03 the game draws from the DR4 list, see the last bullet.
  - 882 stars could host a neighbor, F 18, G 43, K 102 and M 719, about 226 G-star equivalents. DR3 gave 881, F 16, G 49, K 101 and M 715, about 229.
  - 9 join. Seven red dwarfs are new to the census or moved inside 50 ly. Gliese 54 and Gliese 508 B are binaries the GCNS lacked.
  - 8 leave. Five red dwarfs and Gliese 288 A move just past 50 ly, by under 2 ly. Deneb Algedi and Beta Trianguli Australis leave by their spectral types, A5m and F1, see below. 16 Psi Capricorni, F4, leaves since DR4 finds it bluer.
  - Kinds. DR4’s colours run about 0.023 mag bluer than DR3’s for stars of G 2 to 6. Five late-F stars cross into F, so their weight halves: Zeta Tucanae, Gamma Leporis, Beta Comae Berenices, Iota Persei and 10 Tauri. Their spectral types, F6 to F9.5, agree with DR4. Gliese 400 A crosses from M to K, at BP−RP 1.80 where the line is 1.84.
  - Ages. No star changes status by its FLAME age. The only age drop that differs is Gliese 569 B, new in DR4, a companion of the young GJ 569 A.
  - Red dwarf floors. CDS’s file service was down on 2026-12-03, so the velocity surveys could not be fetched again. The rebuild read this project’s copies from 2026-10-16, the files DR3’s build used, matched by position. Of the 9 new red dwarfs, one has a floor, Gaia 1669449084967072000, 38 m/s from 38 HIRES nights. The other 8 were in none of the three surveys. 294 of 719 red dwarf hosts were watched.
  - Used: data/hosts-50ly-dr4.csv, and since 2026-12-03 the game. calcs/hosts.py builds DR4 unless HOLOS_CATALOG=dr3 is set, so every calc and the shipped worlds draw from it: game/data/sim-hosts.json, targets.json, planets-50ly.json, the 33 worlds in the pool and golden.json. Settled 2026-12-03, the designer’s pick: the pool’s seeds were rewritten in place, since only test games had been played on them. From here a rebuild that changes the list gets new seeds.

- **Gaia’s colours saturate for the brightest stars, 2026-12-03** · This project’s reading.
  - DR4 gives Beta Hydri, a G2 subgiant, BP−RP 1.005, and Alderamin, an A7 star, 0.663. By colour Alderamin would be a host.
  - So brighter than G 3, the DR4 build takes a star’s kind from its spectral type, as it does for the Hipparcos stars.
  - Run on DR3 the same rule drops Deneb Algedi, A5m, and Beta Trianguli Australis, F1, two hosts DR3’s colours let in. Earlier than F5 weighs nothing by this project’s rule. The DR3 list keeps them, since games were drawn from it. Settled 2026-12-03, the designer’s pick: the DR3 list stays as it is, and both drop out in the one rebuild that moves the game to DR4, with Gliese 48 b.
  - Used: calcs/hosts.py, DR4 only.

- **FLAME in DR4, 2026-12-03** · Data, gaiadr4.ap_xp and ap_rvs.
  - For F and G hosts, DR4’s luminosities agree with DR3’s, a median ratio of 0.98. For K and M dwarfs they do not. 46 of 100 K hosts and 408 of 709 M hosts differ by over 10%. Some K dwarfs land near 0.8 Suns. 61 Cygni B gets 0.63 Suns from its XP spectrum and 0.86 from its RVS spectrum, where DR3 gave 0.094 and the star is about 0.09. ESA lists no issue for it yet.
  - Two readings. **DR3’s light, carried to DR4’s distance**, which the DR4 build uses, since FLAME’s light scales with distance squared. **Or DR4’s own**, which would move the warm zones of about half the K and M hosts. Settled 2026-12-03, the designer’s pick: DR3’s light, carried to DR4’s distance. DR4’s own makes 61 Cygni B seven to nine times brighter than it is.
  - DR4’s ages are used for F and G stars. They move a lot, Achird from 10.0 to 7.5 billion years and HD 10307 from 9.7 to 5.0, as isochrone ages for dwarfs do. None crosses a billion years, so no host changes.
  - *Supersedes in part* Gaia DR3 FLAME, under Other worlds’ starting points, for the DR4 list only.

- **Planet and companion candidates within 50 ly, 2026-12-03** · Data, gaiadr4.gaia_exoplanet_candidates with its orbit and mass tables. All are candidates. None is confirmed by DR4 alone.
  - 31 candidates lie within 50 ly. DR4 tags six as known systems, GJ 876, GJ 849, GJ 317, Upsilon Andromedae, 47 Ursae Majoris and GJ 9066. For GJ 876, 61 days, and Upsilon Andromedae, 1,247 days, its periods match the published planets, a check that it works. For GJ 849 it finds 1,388 days, unlike the published planet. One, L 88-59, ESA marks spurious. Gliese 569 B is the known brown dwarf pair, its orbit of about 2.4 years found again, at 865 days.
  - **BL Ceti, GJ 65 A, 8.8 ly.** The nearest new candidate. A jerk fit with a period of 1,300 to 1,800 days, and a mass of 0.09 to 0.17 Jupiters, about 42 Earths. BL Ceti orbits UV Ceti 2 arcseconds away every 26 years, and DR4’s straight-line fit to it is very poor. A candidate, and a hard one.
  - **van Maanen’s Star, 14.1 ly**, a white dwarf. A jerk fit with a 6.2-day period and a mass anywhere from 0.01 to 0.86 Suns. Unconstrained.
  - **Stein 2051 B, 18 ly**, a white dwarf. A 2,011-day orbit DR4 calls poorly constrained, significance 4.6.
  - **LP 368-128, 20.7 ly**, a red dwarf. A 1,985-day orbit, eccentricity 0.62, significance 3.4.
  - The other 23, from 28.7 to 49.6 ly, are the known systems above, L 88-59, Gliese 569 B, HD 101581’s transiting planets found again, a white dwarf, and 15 red and brown dwarfs whose masses mostly span planet to star. All are in data/neighborhood-sources/dr4/exoplanet-candidates-50ly.csv, their orbits in candidates-50ly/.
  - Matters: Earth’s leads list worlds Earth has felt or seen. These join only when a second method confirms one.

- **The leads in DR4, 2026-12-03** · Data, gaiadr4.nearest_stars_dynamics and the candidate tables. Each star is fit three ways, steady motion, a steady pull, and a changing pull. The proper motion anomaly compares Gaia’s motion with the long Hipparcos to Gaia one.
  - **Alpha Centauri A and B.** Not in the bright-star table, and no usable DR4 parallax. No orbit and no candidate. Nothing on S1.
  - **Proxima Centauri, 4.2464 ly.** A pull of 0.12 ± 0.03 m/s a year at 3.8 sigma, and no anomaly past 2 sigma. No candidate. Nothing new for its worlds.
  - **Epsilon Eridani, 10.47 ly.** A pull at 14 to 19 sigma and an anomaly of 0.673 ± 0.007 mas a year, about 100 sigma. That is the known giant, Epsilon Eridani b, seen by Gaia alone. No new candidate.
  - **Epsilon Indi A, 11.87 ly.** A pull of 2.76 ± 0.03 m/s a year, 106 sigma, and an anomaly of 2.10 mas a year. That is the known giant, Ab. DR4 lists it as candidate Gaia-ASOI-08182 and puts it at 0.021 to 0.039 Suns, 22 to 41 Jupiters. JWST’s fit gives 7.6 ± 0.7. DR4’s is a pull alone, over 5.5 years of a 170-year orbit, so it cannot fix a mass. *Ours,* the JWST mass stands.
  - **Tau Ceti, 11.91 ly.** No candidate. Its pull is 2.2 sigma, too weak to count. Its anomaly depends on the fit, 0.001 ± 0.008 mas a year with steady motion and 0.093 ± 0.008 with a pull, and its fit is poor, as for many bright stars. Nothing settles the 2017 signals, which are far below what Gaia can feel.
  - **Delta Pavonis, 19.92 ly.** No orbit and no candidate. Its pull is under 3 sigma. Its anomaly is 0 with steady motion and 0.024 to 0.027 ± 0.006 mas a year with a pull, 4 sigma. Laliotis et al. 2023’s astrometric pull is not found again as an orbit. The companion, if any, stays unseen.
  - **Beta Hydri, 24.40 ly.** DR4 lists a candidate, Gaia-ASOI-07705, as a likely low-mass companion. Its orbit has a period of 379 ± 6 days, held circular, a wobble of 1.15 ± 0.31 mas, a tilt of 35 ± 14°, and significance 3.7. It is in the paper’s strict sample, not its gold one. Its mass runs from 0.005 to 1.4 Suns.
    - Two readings. **A companion.** *Ours,* at 7.5 pc that wobble means about 9 Jupiters at 1.06 AU. **Or noise.** Its period sits within 4% of a year, where Gaia’s own yearly parallax swing and scanning can imitate an orbit. The star is G 2.7, where fits are poor, with a reduced chi-square of 626 before jitter. And *ours,* a 9-Jupiter companion at a 35° tilt would swing the star by about 140 m/s each year. Decades of velocities, by Endl, Zechmeister and others, show only a slow drift of a few m/s. This project reads it as likely noise. Settled 2026-12-03, the designer’s pick: noise. No lead is added.
    - Confirmed 2027-01-01: both DR4 papers doubt it. The exoplanet catalogue says public HARPS velocities cast doubt on it. Kervella et al. list it with Tau Ceti and Delta Pavonis among one-year orbits that are likely spurious, from saturation. See Monthly recheck, 2027-01-01.
  - Earth’s leads in the game don’t change. Its distances, 4.24, 10.7, 11.9, 12.3, 19.7 ly and the rest, hold to the shown digit.

- **Black holes in DR4, 2026-12-03** · Data, gaiadr4.bh_two_body_orbit, 126 candidates, 26 named. None lies within the game’s region.
  - Gaia BH1. DR4’s orbit puts it at 1,584 ± 9 ly, where El-Badry et al. 2023 had 1,560 from DR3, and 8.69 Suns, 8.49 to 8.89, where they had 9.62 ± 0.18 with velocities. Gaia BH2 at 4,140 ± 36 ly, from 3,800, and 8.89 Suns. Gaia BH3 at 1,955 ± 14 ly, from about 1,926, and 31.1 Suns, from 32.7 ± 0.8.
  - Two named candidates lie nearer than BH1, both at ESA’s highest confidence level. **Gaia-BH21**, 657 ± 15 ly, about 10.2 Suns on a 173-day orbit, whose visible star ESA notes is a white dwarf. **Gaia-BH26**, 979 ± 4 ly, about 8.1 Suns on a 1,984-day orbit. Neither has a paper or velocities of its own yet. Two unnamed ones nearer still, at 490 and 497 ly, ESA itself refutes, for a bad bootstrap.
  - Two readings for the game. **BH1 stays “the nearest black hole we know”**, since BH21 and BH26 are a day old and a near hole needs an orbit and spectra first, as HR 6819 taught. **Or BH21 becomes the nearest**, at 657 ly. Settled 2026-12-03, the designer’s pick: BH21 is the nearest we name, to change back if velocities refute it.
  - Challenged 2027-01-01: a preprint, El-Badry, Rix and Burdge 2026, names Gaia BH27, at 129 pc, about 421 ly, the nearest known. And the DR4 black hole paper’s parallax for BH21, 5.019 mas, gives 650 ly, where the table’s uncorrected 4.961 gives 657. See Monthly recheck, 2027-01-01. The game is unchanged until the owner picks.
  - Distances used, since they are Gaia’s own measure. game/lib/game/leads.ts, BH21 at 657 ly, 10.2 Suns, with its white dwarf every 173 days. game/lib/game/landmarks.ts, BH1 at 1,584, BH3 at 1,960 and BH2 at 4,140. game/components/reach-scale.tsx, BH21. Masses, settled 2026-12-03, the designer’s pick: a paper’s mass, from the orbit and velocities, wherever one exists, so BH3 stays 32.7. DR4’s orbit alone only where none does, so BH21 is 10.2.

## Monthly recheck, 2027-01-01

Four agents searched results since 2026-12-03, each told to give a link and say how it was read. What the agents read is marked “by the agent”. What this session opened itself is marked “read here”.

### Planets and stars near us

- **[Gaia Collaboration, Sozzetti, Pinamonti et al. 2026, the DR4 exoplanet candidate catalogue](https://arxiv.org/abs/2612.15775)** · Preprint, December 9, 2026. Abstract read and full text searched by the agent.
  - About 8,200 astrometric entries, about 3,600 under 13 Jupiters, and eight new confirmed planets, Gaia-7 b to Gaia-14 b. Whether any is within 50 ly was not checked. See To check.
  - BL Ceti, GJ 65 A: a period of 1,312 ± 100 days and 0.09 ± 0.11 Jupiters, about 28 Earths. The paper calls it low significance, and unlike the GRAVITY candidate of 156 days. A triple fit by Babusiaux et al. finds no inner orbit. Still a weak candidate.
  - Beta Hydri: 379 ± 6 days and 5.45 ± 0.19 Jupiters. The paper says public HARPS velocities, scattered under 10 m/s over about 1,400 days, cast doubt on it.
  - Matters: it confirms the pick of 2026-12-03 that Beta Hydri’s orbit is noise.
- **[Kervella et al. 2026, high-accuracy dynamics of the nearest stars](https://arxiv.org/abs/2612.03619)** · Accepted, A&A, in press. v2 of December 11, 2026. Abstract read and v1 and v2 compared by the agent.
  - v2 drops two candidate orbits, L 788-34 and Wolf 489. So 18 single stars within 10 pc show a wobble like a planet’s, not 19.
  - Beta Hydri, Tau Ceti, Delta Pavonis and two others are listed as one-year orbits that are likely spurious, from saturation. Proxima gets a tentative 5.8-year orbit, 5.2 ± 3.9 Earths.
  - Matters: no new lead for Earth. The DR4 pick on Beta Hydri holds.
- **[Xuan et al. 2026, cold Jupiters round red dwarfs](https://arxiv.org/abs/2611.31057)** · Preprint, November 23, 2026. Abstract read, masses from the paper’s table by the agent.
  - True masses. Gliese 649 b 0.835 Jupiters, about 265 Earths, where the archive’s least mass is 82. Gliese 849 b 0.929 and c 0.947 Jupiters. GJ 9066 c, our Gliese 83.1 c, 0.404 Jupiters, or 0.296 if it orbits the other way. GJ 328 b is 67 ly away, past our edge.
  - Matters: each is at or above the least mass the game shows as “at least”, so no text is wrong. game/data/planets-50ly.json keeps the archive’s values until the archive takes these.
  - Closes the To check item of 2026-12-01.
- **Gaia DR4 known issues** · [ESA’s page](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), read by the agent on 2027-01-01.
  - December 22: in nearest_stars_dynamics, the linear model’s Galactic positions and velocities are copies of the acceleration model’s, for all 359 stars. Our build used that table only for pulls and the motion anomaly, so nothing here moves.
  - December 22: Gaia-BHOI-027 should be refuted, not uncertain. It is not one we use.
  - December 21: the entry on about 3 million binaries that lost their parallax was updated. ESA gives no final update to DR4 yet.
- **Terra Hunting Experiment** · [Royal Society, “Finding Earths”, January 25 and 26, 2027](https://royalsociety.org/science-events-and-lectures/2027/01/finding-earths/), read by the agent. HARPS3 is “close to first light”. The talk will give the repair’s path. No start date yet.
- **Alpha Centauri A’s S1** · nothing published from JWST’s August 2026 look. AAS 249’s abstracts were not read directly.
- **Roman’s first images** · December 7, 2026, seven images, full science from January 1, 2027 ([NASA](https://nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope), read by the agent). Its coronagraph blocked more than 99.9999% of Beta Carinae’s light in a test ([NASA](https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-successfully-masks-glare-of-nearby-star-beta-carinae/), search summary only). No planet image yet.
- **Nothing new found** for new planets within 50 ly by velocity, TESS or JWST, for retractions, for Rocky Worlds, Gliese 12 b or TRAPPIST-1 e, for Epsilon Indi Ab, or for HWO beyond its budget, below.

### Black holes and the Local Group

- **[El-Badry, Rix and Burdge 2026, Gaia BH27](https://arxiv.org/abs/2612.05617)** · Preprint, submitted to OJAp. v1 December 3, v3 December 24, 2026, results unchanged. Abstract read here.
  - A black hole of 8.9 ± 0.3 Suns at 129 pc, about 421 ly, on a 16.3-year orbit with a magnetic white dwarf of 1.1 Suns. The orbit comes from Gaia with 26 years of ground astrometry, and is checked by the white dwarf’s 21.7-minute pulse arriving early and late. No velocities.
  - Matters: it is nearer than Gaia BH21, which the game names as the nearest. Two readings. **Keep BH21**, since BH27 is not yet reviewed. **Or name BH27**, as BH21 was named on a day-old orbit alone, and BH27 has a paper and a second check. Flagged for the owner. The game is unchanged.
- **[Gaia Collaboration, Mazeh et al. 2026, dormant black holes in DR4](https://arxiv.org/abs/2612.04279)** · Preprint, December 2, 2026. Abstract read, table searched by the agent.
  - BH21’s parallax is 5.019 ± 0.114 mas, about 650 ly. Our table, bh_two_body_orbit, gives 4.961, 657 ly. The gap is the table’s tentative_parallax_bias, −0.057 mas. *Ours,* the paper applies it and we did not. BH26 is 963 ly by the paper, 979 by the table. BH1, BH2 and BH3 would move the same way.
  - Matters: a 1% change. Flagged for the owner, with BH27. The game keeps 657.
  - No velocities for BH21 or BH26 yet. [An et al. 2026](https://arxiv.org/abs/2612.09953) and [Qi et al. 2026](https://arxiv.org/abs/2612.09854) recheck other DR4 candidates and do not name them. Abstracts read by the agent.
- **[Wu, Huang and Zhang 2026, Andromeda and Triangulum in Gaia DR4](https://arxiv.org/abs/2612.10982)** · Preprint, December 7, 2026, v2 December 8, submitted to an AAS journal. Abstract read here.
  - Andromeda moves (+36.57 ± 2.15, −24.93 ± 2.29) µas a year, a sideways speed of 19.4 ± 7.8 km/s. A merger within 10 billion years in 94.3% of runs, 88.6 to 98.1% over the 3 sigma range, median 5.1 billion years.
- **[Gaia Collaboration, Jiménez-Arranz et al. 2026, from the Magellanic Clouds to M31 and M33](https://arxiv.org/abs/2612.04025)** · Preprint, December 2, 2026. Abstract read and full text searched by the agent.
  - Andromeda moves about (19, −68) µas a year from its full sample. Its blue stars give (34, −25), its red (34, −56). The paper notes it differs from Wu et al. It gives no merger odds.
  - Matters, both: Gaia DR4 was to settle Andromeda’s card. Its two readings disagree. Wu et al.’s motion supports a merger. The Gaia team’s faster sideways motion would lower the odds, though no one has run it. Flagged for the owner. The card keeps the coin flip.
- **[Local Volume Database v1.1.3](https://github.com/apace7/local_volume_database/releases/tag/v1.1.3)** · Data, released December 2, 2026. Records and release file read here.
  - 89 new systems. Of our ten, two records changed. The SMC’s distance is now Graczyk et al. 2014’s, which our Graczyk et al. 2020 override still replaces. WLM has a new proper motion, which we don’t use.
  - Used: pinned to v1.1.3. data/galaxies.json is unchanged but for its source links.
- **HYG** · the GitHub repository is archived. HYG now lives at [Codeberg](https://codeberg.org/astronexus/hyg), which holds v4.4, last changed July 12, 2026, page read by the agent. We use v4.1. See To check.

### Listening

- **Nulls, December 2026** · Preprints, abstracts read by the agent. No confirmed signal, and no new narrowband candidate.
  - [MeerKAT’s BLUSE on 18 galaxy clusters, arXiv 2612.01554](https://arxiv.org/abs/2612.01554): no steady transmitter above about 5 × 10²⁸ W in fewer than about 2 in 10¹² stars.
  - [FAST toward K2-18, arXiv 2612.05154](https://arxiv.org/abs/2612.05154), accepted to AJ: nothing.
  - [Shimabukuro, arXiv 2612.34355](https://arxiv.org/abs/2612.34355), Breakthrough Listen’s 882 Green Bank targets again: under 2.67% host a steady transmitter, at 95%.
  - Matters: the quiet sky holds. The about page’s line stands.
- **[Rodriguez 2026, a radio source near Dyson sphere candidate D](https://arxiv.org/abs/2612.25796)** · Preprint, December 16, 2026. Abstract read by the agent.
  - A, B and G were already explained by background galaxies. C and D have background sources beside them, and now a radio galaxy sits near D. Only F remains viable.
  - [Ren et al.’s v2](https://arxiv.org/abs/2607.03619), November 30, still finds no sign of a background source at D, E, F and I, by archival checks. Listing read by the agent.
  - Two readings. The design says two candidates were galaxies and the rest unexplained. By Rodriguez, all but one are likely explained. Flagged for the owner. The design is unchanged.
- **[Marcy 2026, silence within 100 light years](https://arxiv.org/abs/2612.12114)** · Preprint, December 7, 2026. Abstract read by the agent. Nearby minds could see Earth’s life. A beacon of tens of MW aimed at us would have been found, and his optical spectra of hundreds of thousands of stars show no lasers. So talking minds within 100 ly are unlikely.
  - Matters: it fits our premise. Our neighbors do not aim at Earth before Year 0.
- **[Haqq-Misra 2026, standards of evidence for life claims](https://arxiv.org/abs/2612.31440)** · Preprint, December 18, 2026. Abstract read by the agent. 11 claims since 1906, none with nature ruled out.
- **Saide, Garrett and Heeralall-Issur’s radar paper** · still not posted, by an arXiv author search by the agent.

### Engineering, defense and compute

- **[Song et al. 2026, DART’s push from its debris](https://arxiv.org/abs/2611.17649)** · Preprint, November 13, 2026, v2 November 16. Abstract read here.
  - They rebuild the debris cloud in 3D from its changing shape and brightness. The push factor is 2.13 ± 0.19 for Dimorphos, 2.04 ± 0.19 for the pair. Dimorphos’s density is about 1,435 kg/m³, found without assuming its mass.
  - A [2026 Science Advances paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12965290) gives a push of 2.0 ± 0.3 on the pair’s path round the Sun, a different measure, and a density of 1,540 ± 220 kg/m³. Search summary only.
  - Matters: the game uses 3.6, Cheng et al. 2023’s middle, in game/lib/game/rocks.ts, plan.ts and sites.ts. *Ours,* a density near 1,400 to 1,500 sits low in Cheng et al.’s range, toward its 2.2. Two readings. **Keep 3.6** until Hera weighs Dimorphos in 2027. **Or use about 2.1**, which would make the Rock Deflector weaker. Flagged for the owner. The game is unchanged.
- **Hera** · [ESA, December 17, 2026](https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-closes-in-on-worldlet-in-motion), read by the agent. Hera flies 13 to 25 km from the pair, with a December 13 image at about 1.7 m a pixel. Juventas and Milani go down during January. No mass or push factor yet.
- **Rubin’s Data Preview 2** · out December 15, 2026, read by the agent at [dp2.lsst.io](https://dp2.lsst.io/index.html) and [Rubin’s forum](https://www.rubin.community/t/2026-12-15-rsp-data-lsst-cloud-dp2-now-live/13139). No Planet Nine result.
- **HWO’s budget** · a stopgap passed December 9 to 11 funds the government at current levels to March 19, 2027 ([KPBS](https://www.kpbs.org/news/politics/2026/12/11/senate-passes-stopgap-bill-to-extend-government-funding-averting-a-shutdown), read by the agent). Nothing specific to HWO. *The agent’s inference,* it runs at $150M.
- **Starship** · Flight 16 on December 21, 2026. The first V3 booster and Ship 43 were both caught, the ship after about 22 hours in orbit. Orbital refilling is still “early 2027”. The first Florida flight is no earlier than January 27, 2027, by FAA papers, unconfirmed. Read by the agent from press.
- **OHISAMA** · may have slipped to Japan’s fiscal 2027, from a December 16 article read by the agent and a METI paper seen in a search summary. No JAXA source. Kairos flight 4 is set for January 22, 2027.
- **Planetary defense** · no rock rated above 0 on the Torino scale, by JPL’s Sentry, queried by the agent on 2027-01-01. NEO Surveyor and RAMSES hold.
- **Fusion** · Realta’s mirror passed 2 keV, December 11, page read by the agent. ITER has 7 of 9 modules in, about 6 months ahead, page read by the agent. Zap’s 2.4 GPa, search summary. Nothing new for NIF, SPARC, Helion or Wendelstein.
- **Epoch AI** · December insights, read by the agent: small open models match the frontier about 11.2 months later, and Nvidia’s AI chips used 6 to 9% of the world’s EUV capacity in 2026. No new chip stock or efficiency figure. The 27.6 million H100-equivalents and 2.6 times a year hold.
- **3I/ATLAS** · [Bolin and Delbo, arXiv 2612.48202](https://arxiv.org/abs/2612.48202), abstract read by the agent. JWST’s heat gives a nucleus about 2.2 km across. No fourth interstellar object.
- **Nothing new found** for Cowboy Space’s Reason-1, PLATO, LuSEE-Night, SPARC, Helion’s plant, Tianwen-3, the ELT, or glass storage.

### Drafts we cited, rechecked

The agent fetched every arXiv page we cite as a draft, 73 in all, and searched Crossref for each by title. No arXiv id has a version newer than November 26, 2026.

- **Published in December, marked in place:** Bennett et al. on LHS 1140 b, ApJL 1014, L13. Garrett’s “Beyond the Beacon”, Acta Astronautica 252. Garrett’s ionospheric cut-off, MNRAS 554, stag2244. Kravtchenko et al. on Epsilon Indi Ab, A&A 715, A479. Jankowski et al. on 70 Ophiuchi, ApJ 1012, 272.
- **Published earlier, which this log had missed.** Crossref records read by the agent. None changes a number we use.
  - [Li et al. 2026, 70 Oph AB](https://doi.org/10.3847/1538-4357/ae9f52), ApJ 1009, 199, with an arXiv v2 of August 31 not logged.
  - [Garrett 2026, BRaTs](https://doi.org/10.1093/mnras/stag991), MNRAS 549, stag991, already logged as such above.
  - [Feinberg et al. 2026, HWO’s concept and technology](https://doi.org/10.1117/1.JATIS.12.4.041031), JATIS 12(4), 041031.
  - [Wang et al., USTC’s memory-assisted interferometer](https://doi.org/10.1103/qpzn-h7p9), PRL 136, 240801.
  - [Marshall et al. 2025, 133 disks](https://doi.org/10.1093/mnras/staf2221), MNRAS 545, staf2221.
  - [Thoss and Loeb 2025](https://doi.org/10.1103/g3wh-hg4x), Physical Review D 112, 083050, not the PRL its arXiv comment names.
  - [Meynardie et al. 2025, Ross 458 c](https://doi.org/10.3847/1538-4357/ae0ad0), ApJ 994, 237.
  - [Benford 2019, looking for lurkers](https://doi.org/10.3847/1538-3881/ab3e35), AJ 158, 150.
  - [Chaussidon et al.](https://doi.org/10.1088/1475-7516/2025/06/029), JCAP 2025(06), 029.
  - [Trachenko et al. 2025](https://doi.org/10.1088/1361-648X/adbc39), J. Phys.: Condensed Matter 37, 165401.
  - [Palle et al., ANDES](https://doi.org/10.1007/s10686-025-10000-4), Experimental Astronomy 59, 29.
  - [Ho, Erdil and Besiroglu 2023](https://doi.org/10.1109/ICRC60800.2023.10386559), IEEE ICRC 2023.
  - [Siraj and Loeb](https://doi.org/10.1016/j.asr.2022.03.001), Advances in Space Research 69, 3891, 2022.
  - [Hein, Matheson and Fries](https://doi.org/10.1016/j.actaastro.2019.05.009), Acta Astronautica 168, 104, 2020.
- **Wording only:** the UNIONS paper, arXiv 2611.34775, is now accepted by ApJ, no journal reference.
- **Still drafts:** the rest, among them Hu et al., Croft’s VLASS search, Garrett’s Slysh haloes, Curtis et al.’s Ĝ V, Hephaistos III and IV, Turyshev 2602.04198, Matthews et al. and Wow! II.

## Watch list

Results the design is waiting on, in date order. Check each when its date comes. Rewritten 2027-01-01 from that day’s sweep. Resolved since 2026-12-01: Gaia DR4, out December 2 and used December 3. Rubin’s DP2, out December 15, with no Planet Nine result. Roman’s first images, out December 7. The HWO stopgap of December 11, replaced by one to March 19, 2027. See Monthly recheck, 2027-01-01.

- **Gaia DR4’s loose ends** · any time. ESA’s final update, the DR4 papers marked for 2027, and the Athens DR4 conference. Still to do here: the atlas’s sky, and a fresh fetch of the red dwarf surveys when CDS is back.
- **Hera’s small craft** · Juventas and Milani go down during January 2027. Dimorphos’s mass and the final DART push factor follow in early to mid 2027, with close operations through June 2027. Replaces 3.6, range 2.2 to 4.9, or confirms Song et al.’s 2.1.
- **Kairos flight 4** · January 22, 2027. Space One’s rocket must reach orbit before OHISAMA can fly.
- **The Terra Hunting Experiment’s start** · January 25 and 26, 2027, a Royal Society talk on the HARPS3 repair. Its cryostat exploded at first light in June 2026.
- **Starship’s first Florida flight** · no earlier than January 27, 2027, by FAA papers. Its propellant transfer demo · early 2027, per a NASA chart at IAC.
- **Gaia BH21’s and BH27’s velocities** · any time, a guess. BH27, about 421 ly, is a preprint. BH21, about 650 to 657 ly, is the nearest the game names. If velocities refute BH21, Gaia BH1 returns, in game/lib/game/leads.ts and reach-scale.tsx.
- **JWST programme 12628, Alpha Centauri A’s S1** · any time. Observed August 11 and 12, 2026. Not published as of 2027-01-01. Adopt the result for candidate S1.
- **Cowboy Space’s Reason-1 power beaming** · any time. Launched October 1, 2026. No result as of 2027-01-01.
- **Roman’s coronagraph on planets** · 2027. Watch for Epsilon Eridani b, which needs 2 × 10⁻⁹, best seen early 2027 to early 2028.
- **The HWO budget** · the stopgap ends March 19, 2027. The Senate gives $300M, the House $150M.
- **PLATO launch** · March 2027 by DLR, April by ESA’s page.
- **JAXA’s OHISAMA** · fiscal 2026, which ends March 2027, or fiscal 2027 by a December 2026 report. The first beam of power from orbit to the ground at about 1 kW.
- **Artemis III**, the docking test with both landers · May to September 2027. Artemis IV’s landing, 2028.
- **LuSEE-Night** · no earlier than 2027, on Blue Ghost Mission 2. The first radio telescope on the far side.
- **SPARC’s first plasma**, then Q over 1 · 2027.
- **AstroForge’s DeepSpace-2** · 2027, by its own page. **Karman+’s High Frontier** · 2027 or later.
- **The UN’s next World Population Prospects** · possibly July 11, 2027, unconfirmed.
- **NEO Surveyor** · no earlier than September 2027.
- **Siwarha, Betelgeuse’s companion, back in view** · 2027.
- **SPHEREx’s second release** · late 2027. Its planet-host and star catalogs · about March 2028.
- **NASA’s Mars sample strategy** · the team reports in winter 2027 to 2028.
- **Helion’s Orion, power for Microsoft** · 2028 or 2029 by source.
- **Tianwen-3 launch** · 2028, carrying China’s Mars sample return. Samples back on Earth in 2031.
- **RAMSES launch** · April 2028. **Apophis’s flyby**, April 13, 2029, with OSIRIS-APEX after.
- **IPCC AR7 Working Group I** · proposed for April or May 2028, timeline not agreed, search summary.
- **Rubin’s DR1** · July to November 2028. Tests Planet 9 and the Kuiper Belt’s tilt.
- **ELT first light** · March 2029.
- **Each year:** the IEA’s energy and AI figures each April, the WMO decadal update each May, the Energy Institute’s Statistical Review each June.
- **No date yet:**
  - **Andromeda’s motion, a third DR4 reading** that settles Wu et al. against the Gaia team’s. Then Andromeda’s card.
  - **Saide, Garrett and Heeralall-Issur, “Modelling Earth’s Radio Leakage: Detectability of Civilian and Military Radar Systems”** · in preparation, still not posted 2027-01-01. Its observing times set v2’s odds of Earth being heard.
  - **Epsilon Indi Ab’s air** · Kravtchenko et al. now in A&A, Matthews et al. accepted in ApJL. Feed Earth’s leads (v2 open question 3).
  - **TRAPPIST-1 e’s 15-transit JWST programme**, and **Gliese 12 b**, the last Rocky Worlds target.
  - **The Hephaistos candidates’ follow-up** with JWST or ALMA, above all F, the one Rodriguez leaves viable.
  - **The ATA anti-solar point re-observations** of 10 coordinates.
  - **The next Local Volume Database release**, after v1.1.3. Diff our ten galaxies.
  - **China’s Hongmeng** far-side array.
  - **NIF’s 20% energy upgrade**, aiming at 30 MJ.
  - **Vaire’s first commercial reversible chips** · “later this decade”, no firm date found.
  - **Curtis et al.’s Ĝ V** · journal version, under review at ApJ.
  - **Journal versions** of Garrett’s Slysh haloes (arXiv 2608.31153), Croft’s VLASS search (arXiv 2611.31943), Hu et al. (arXiv 2601.14630), Turyshev 2602.04198, Song et al. (arXiv 2611.17649), El-Badry et al. (arXiv 2612.05617), Wu et al. (arXiv 2612.10982), the DR4 papers, Wow! II, and the IAA declaration’s full text.

## To check

Added 2027-01-01, from that day’s sweep:

- **For the owner: Gaia BH27.** Name it the nearest black hole, or keep BH21 until BH27 is reviewed. And whether to apply DR4’s parallax bias, which puts BH21 at 650 ly, not 657, with BH1, BH2, BH3 and BH26 moving the same way.
- **For the owner: DART’s push.** Keep 3.6 until Hera weighs Dimorphos, or take Song et al.’s 2.1 now.
- **For the owner: Andromeda’s card.** Gaia DR4’s two readings disagree. Keep the coin flip, or take Wu et al.’s 94%.
- **For the owner: the Hephaistos candidates.** The design says the rest are unexplained. Rodriguez says only F is left.
- **Gaia-7 b to Gaia-14 b.** Check whether any of DR4’s new confirmed planets lies within 50 ly, in arXiv 2612.15775.
- **HYG v4.4.** We use v4.1, from the archived GitHub copy. Diff v4.4 on Codeberg against the atlas’s stars and the names in calcs/hosts.py.
- **Xuan et al.’s true masses.** Revisit game/data/planets-50ly.json when the NASA archive takes them.

Added 2026-12-01, from that day’s sweep:

- Closed 2027-01-01: **Xuan et al.’s true masses.** Read, see Monthly recheck, 2027-01-01. Each is at or above the least mass the game shows.
- **Andromeda’s card.** Still pending from 2026-11-07. Gaia DR4 did not settle it, see above.

- Closed 2026-12-03: Gliese 48 b in the sim. The archive was fetched again for the DR4 rebuild, and the planet is out of game/data/sim-hosts.json. Seed 3 now draws a world at Gliese 48. The refetch’s only other change is HD 219134’s planets, see Gliese 48 b retracted.
- Closed 2026-11-11: the seven dates of Earth’s past an old mind may show. Six held, and the last world-wide freeze moved from 650 to 635 million years ago. See A settled Galaxy.
- Open 2026-11-11: when our kind first kept fire, which the youngest old minds show, in game/lib/sim/old-minds.ts as 300,000 years. Not yet read from a source. And that trilobites, with the first eyes, begin near 521 million years ago.

- Added 2026-11-07, the nine sources missing from the alpha-1 list. All read through search summaries only. Read the primary texts: Curtis et al. 2608.12458, Huang et al. 2601.07297, Lazio 2606.13797, the Project Silica Nature paper, NASA’s post-flight O2O release (484 GB or half a terabyte), and SPHEREx’s release calendar at IRSA.

Added 2026-11-07, from that day’s sweep:

- **Andromeda’s card.** Sawala et al. 2025 give even odds, Wu et al. 2026 about 90%. The user picks the reading. Pending.
- **GJ 887 d** belongs in the warm-zone list and perhaps Earth’s leads. Read the A&A paper first.
- **Ho et al.’s interval.** We quote a 95% interval of 5 to 14 months. The published abstract gives a 90% interval of about 2 to 22. Read the NeurIPS version. Then weigh Epoch’s 4.6 to 6.0 months against GIFT_STEPS in game/lib/sim/messages.ts.
- **Rubin’s warning times.** We quote 1,218 days over 140 m and 106 days for 50 to 140 m. The published AJ summary gives 106 days for all impactors. Read the paper.
- **A young mind’s 20,000 years.** Rahvar and Rouhani 2026 cap a common civilization’s life near 5,000 years. Check whether Holos’s sparse density keeps our top end clear of it.
- **The lens’s distance.** Turyshev 2026 puts useful science at 650 to 900 AU, past our 548 AU. Check the lens’s 17 Years.
- **HARPS3’s ten years.** If the survey starts in 2027 or later, does “by 2040 its results are in” still hold?
- **Groombridge 34 A and B** were listened to by FAST (Hu et al. 2026). Add them to the research page’s star map.
- **Energy Institute 2026.** Its new method may not compare with 592 EJ for 2024. Check before swapping the 19 TW.
- **2017 OF201** is 830 AU, not 838. Check any game text that uses it.
- **Epsilon Indi Ab** is 7.6 Jupiters, not about 6. Check the leads.
- **LVDB v1.1.2.** Diff the ten pinned objects and rerun scripts/prepare-galaxies.py.
- **The SpaceNews HWO article** could not be read, HTTP 429. Read it.
- **Epoch’s chip stock.** 27.6 million H100-equivalents by June 2026 is still the figure cited. Closed 2026-12-01: Epoch’s [capacity insight](https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling) is read, logged under the chip stock. It corrects the 3.4× a year in the design, not the 27.6 million. Grace et al.’s ESPAI PDF did not parse, so it is not rechecked.
- **Not checked 2026-11-07:** Metaculus returned 403. The ASML annual report, BryceTech, ESA DISCOS and HYG were not searched.

- Closed 2026-10-18: Chen and Kipping 2017’s break between rock and gas, read at source: 2.0 Earth masses, +0.7 or −0.6.

- Closed 2026-10-16: the long roads’ schedules. The telescope and the mass driver hold. The megatonne mine and belt mining have no real schedule, and stay v1’s. See The long roads, rechecked.

- Companion masses in calcs/binaries.py are rough: dynamical masses depend on distance cubed, and white dwarfs read as light from their brightness.
- About 15 red dwarfs are unconfirmed young-group candidates with no age of their own. They stay. Gliese 393 is listed in AB Doradus but [Amado et al. 2021](https://arxiv.org/abs/2105.13785) put it older than 0.7 billion years.
- 31 of the F, G and K hosts have no published age in any table opened, mostly K companions.
- HD 221503 is a candidate member of a 210 million year group ([Thao et al. 2024](https://arxiv.org/abs/2406.05234)) and stays until someone dates it.
- Closed 2026-10-15: stars dated by a slow spin. Checked by a research agent against Praesepe’s slow sequence, from table medians in Douglas et al. 2019 ([VizieR J/ApJ/879/100](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/879/100)) and Curtis et al. 2020 ([VizieR J/ApJ/904/140](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/904/140)), with Gaia DR3 colours.
  - Gliese 208, BP-RP 1.82: spins in 11.5 to 12.3 days in five studies. Praesepe’s stars of its colour: 14.3 to 14.6, never under 13.3. NGC 6811’s match them. So it is younger than about 670 million years. Out. Its other ages: 0.4 to 0.5 billion.
  - DS Leonis, BP-RP 2.01: a median of 14.3 days over about 15 values, one season 15.7. Praesepe: 16.0 to 16.4. Probably younger. Out, the weakest of the three. Its other ages: 0.4 to 0.7 billion.
  - HD 82106, BP-RP 1.21: TESS gives 11.1 ± 1.2 days ([Schmitt et al. 2026](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/709/A180)). An older estimate gives 13.3. Praesepe: 10.7 to 11.3, and NGC 6811 the same. NGC 752, at 1.4 billion, spins slower. So it sits on the stalled sequence or past it, and its age is open past a billion. A host again. Its ten published ages, 0.2 to 0.9, all come from spin or what follows spin.
  - Not corrected: Praesepe is metal-rich. The verdict for HD 82106 rests on one TESS period and one estimate.
  - Used: calcs/hosts.py, 2026-10-15. 881 hosts.
- Closed 2026-10-15: YZ Canis Minoris stays out. It is too bright for its colour, and nothing but youth explains it well.
  - [Kerr et al. 2021](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/917/23), table 1, queried on VizieR: 91% likely under 50 million years, fitted at 36.5. It sits in none of their groups.
  - My check against [Mamajek’s dwarf table](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt): at BP-RP 3.00 a settled dwarf has absolute G 11.44. YZ CMi has 10.80, from Gaia DR3. That is 0.64 magnitudes too bright.
  - Corrected: its size is not ordinary. Its radius, 0.37 Suns (Cifuentes et al. 2020), is about 1.5 times a settled dwarf’s of its colour. Its mass, 0.36, is computed from that radius.
  - Kerr et al. name unseen twins as their main false alarm. A twin adds up to 0.76 magnitudes. Gaia’s fit quality, RUWE 1.35, sits just under the usual 1.4 alarm.
  - My reasoning, not a paper’s: a twin is unlikely. The Gemini Deep Planet Survey imaged it (Lafrenière et al. 2007, as compiled in Meshkat et al. 2017’s table, checked on VizieR), and CARMENES models its velocities as one spotted star ([Baroch et al. 2020](https://arxiv.org/abs/2006.16608)). A twin too close to image would show two sets of lines.
  - My calculation: it moves at U -19, V -22, W -8 km/s, about 10 km/s from the beta Pictoris group. Not a member, despite Nakajima and Morino 2012.
  - Not ruled out: extra metals and dark spots also brighten a red dwarf for its colour, by part of this.
- Closed 2026-10-15: DT Virginis stays out. JWST finds its companion light for its temperature, so young.
  - [Burgasser et al. 2010](https://arxiv.org/abs/1009.5722), as summarized by the 2025 paper: 150 to 800 million years. No lithium and a light companion set the floor. Ross 458 A’s activity sets the ceiling.
  - [Ross 458 c with JWST, 2025](https://arxiv.org/abs/2509.22803) · Preprint, accepted to ApJ by its arXiv comment, checked 2026-12-01. Read through a summary of the text. Surface gravity log g 4.1 to 4.6, and 5 to 16 Jupiters, by four methods. Its retrieval finds metals like the host’s, within 1 sigma, so the low gravity isn’t heavy elements in disguise.
  - From memory, not checked: an old field T dwarf has log g near 5. BANYAN puts the system in no young group, 99.9% field.
  - So the worry under this item fails. The drop stands.
- calcs/observing.py: the split of noise between leaked starlight and dust is an estimate. Find a published count-rate budget for an Earth twin at 10 pc.
- Closed 2026-10-16: Alpha Centauri A’s warm zone and the coronagraph’s outer edge. Alpha Centauri A’s warm zone is a full arcsecond wide, perhaps past a coronagraph’s outer edge, and B’s light leaks in. Check the outer working angle of the telescope’s designs. Searched 2026-10-14: the first design case is a 6 m off-axis mirror, but no working angles were found in text I could read. The systems paper, [arXiv 2602.11046](https://arxiv.org/abs/2602.11046), has no HTML version.
  - Checked 2026-10-16, decision pending.
    - **[HWO concept and technology paper, 2026](https://arxiv.org/abs/2601.11803)** · Preprint, January 2026. Read through a summary of its HTML. The first design case, 6 m off-axis, has 96 × 96 deformable mirrors in four channels. The fourth, 6.5 to 7 m, has two of 64 × 64. The fifth, 8 to 8.5 m, has 96 × 96 in the visible and 64 × 64 in the near infrared. Bandpass 450 to 1,700 nm, contrast 10⁻¹⁰. No working angles stated, and no word on binaries.
    - The rule, from the [HabEx](https://arxiv.org/abs/2001.06683) and [LUVOIR](https://arxiv.org/abs/1912.06219) reports via a search summary: a mirror N actuators across corrects out to about N/2 wavelengths over the aperture. HabEx’s 64 gave 32. LUVOIR needed about 96 for 48.
    - My arithmetic for the game’s 6.5 m mirror. With 96 actuators the dark spot ends at 0.76 arcseconds in green, 0.91 at ozone’s band, 1.16 at oxygen’s and 1.43 at water’s. With 64: 0.51, 0.61, 0.77, 0.95.
    - Alpha Centauri A’s warm zone spans 0.89 to 1.56 arcseconds. B’s spans 0.48 to 0.84. No other host’s zone reaches past 0.51.
    - **A and B’s separation**, my arithmetic from [Akeson et al. 2021](https://arxiv.org/abs/2104.10086)’s orbit as [Wikipedia](https://en.wikipedia.org/wiki/Alpha_Centauri) lists it, checked against its 4.0 arcseconds in February 2016: 1.7 in mid-2037, 5.5 in 2040, 9.2 in 2042, 13.6 in 2045, 18.5 in 2050, widest at 21 in 2056.
    - **Cancelling B’s light.** Multi-star wavefront control drives one mirror against both stars. Lab results found: two stars’ light cut tenfold or more ([Belikov et al. 2016](https://proceedings.spiedigitallibrary.org/conference-proceedings-of-spie/9904/990422/High-contrast-imaging-in-multi-star-systems--technology-development/10.1117/12.2233914.full)), and 4 × 10⁻⁶ on SCExAO’s bench ([Pluzhnik et al. 2021](https://repository.arizona.edu/handle/10150/662395)). Both from search summaries. A vacuum test is planned. Nothing near 10⁻¹⁰ yet.
    - **[ECLIPS, LUVOIR-A’s coronagraph](https://arxiv.org/abs/1912.06219)** · Search summary of a 2019 SPIE briefing and an ExEP colloquium: 128 × 128 deformable mirrors, a dark zone from about 3 to 64 wavelengths over the aperture. A FALCO design study assumed 64 × 64 instead.
    - Used 2026-10-16: calcs/observing.py, 48 for the first mirror, and calcs/signs.py, 64 for the 15 m. Seed 11’s next-door reading loses its smog.
    - Small telescopes suit the pair: the warm zones sit at 0.7 and 0.4 arcseconds from their inner edges, so a 0.3 m class telescope could image them ([Project Blue](https://arxiv.org/abs/1803.04872), search summary).
- JWST’s August 2026 look at the Alpha Centauri A candidate. Searched 2026-10-14 and 10-15: no result published yet. The team predicted S1 visible again in 2026 or 2027 ([AAS Nova](https://aasnova.org/2025/08/11/potential-discovery-of-a-world-next-door/)). If it confirms a giant in the warm zone, the seed can’t put a world there.
- Closed 2026-10-16: which red dwarfs were watched. Each gets its real 2026 floor, halved by 2040.
  - Checked 2026-10-16. Three public survey sets, matched by position to the 715 red dwarf hosts:
    - **[Ribas et al. 2023, CARMENES DR1](https://arxiv.org/abs/2302.10528)** · Published, A&A 670, A139. [VizieR](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/670/A139). 362 M dwarfs, 2016 to 2020. Read in the paper’s text: a median of 30 nights a star, a median scatter of 3.9 m/s, an internal precision of 1.27.
    - **[Trifonov et al. 2020, the HARPS RV bank](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/636/A74)** · Published, A&A 636, A74. 212,000 velocities of 2,912 stars, to 2018. Downloaded.
    - **[Tal-Or et al. 2019](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/484/L8)**, correcting [Butler et al. 2017](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/153/208) · Published. 64,000 Keck velocities of 1,699 stars. Downloaded.
    - **[Sabotta et al. 2021](https://arxiv.org/abs/2107.03802)** · Published, A&A 653. Read through a summary of the text. On CARMENES’s 71 best-watched M dwarfs, detection rises steeply from 2 Earth masses, and Earth-mass planets are undetectable at stars over 0.34 Suns.
    - My rule of thumb: a sine of K in scatter σ over N nights reaches a 1% false alarm near K = 6.8 σ / √N.
    - My counts: 294 of the 715 have 10 or more nights in at least one set. 27 could feel under 2 m/s, 58 under 3. 421 have none.
    - Not counted: surveys after 2020, such as NIRPS, ESPRESSO and MAROON-X. So real 2026 coverage is better than this.
    - Measured on 200 games: real floors keep 152 red dwarf worlds a game, not 121. If the watched stars’ floors halve by 2040, Earth knows about 4 worlds at Year 0, not 2.
    - Used 2026-10-16: the floors in calcs/hosts.py, written to data/hosts-50ly.csv, and the 2026 and 2040 checks in calcs/neighbors.py. The surveys download through calcs/fetch_hosts.py. In the mocks, seeds 11 and 62 now lead with a red dwarf’s world.
- **How long a Close Reading and a ranging take, checked 2026-11-08.** Used in `inViewAt`, `READ_HOURS` and `RANGE_HOURS`, lib/sim/minds.ts.
    - **[MIRI Sensitivity, STScI](https://jwst-docs.stsci.edu/jwst-mid-infrared-instrument/miri-performance/miri-sensitivity)** · Point-source continuum limits at 10σ in 10,000 s, from the ETC. The LRS figures weren’t in the snippet read.
    - **[MIRI cheatsheet, Greene](https://irsawebops2.ipac.caltech.edu/data/SOFIA/docs/sites/default/files/2023-05/09_09_09_Greene_MIRI_cheatsheet.pdf)** and **[Glasse et al. 2015, MIRI IX](https://arxiv.org/abs/1508.02427)** · Pre-launch LRS continuum about 1.35 to 2.9 µJy at 10σ in 10,000 s, R about 100. Read through search summaries.
    - This project’s arithmetic: our 8 m mirror gathers 1.5 times Webb’s light, so about 2 µJy at 10σ. Our faintest glow, about 70 µJy at the Warm Sky Watch’s floor, reaches 100σ per pixel in about 15 minutes. A Sun’s output from 30,000 ly, dimmed 3 times by dust, about 500 µJy, in seconds. With an hour of pointing, 2 hours.
    - Ranging, 4 hours, a sample: a near-infrared spectrum of the star behind the glow, a Sun-like star at 20,000 ly near K 20 through A_K of 2 to 3.
    - The wait is the **JWST field of regard**, logged above: 85° to 135° from the Sun. The Sun’s place by the Astronomical Almanac’s low-precision formula, Year 0 set at 1 January 2040. Checked over 2,000 sky points: 40% in view at once, a median wait of 0.7 months, the longest 5.8.
- **Telling a warm glow from nature, checked 2026-11-03.** Used in `warmReadings`, lib/game/leads.ts: a warm glow’s odds climb the longer it refuses to fade. The odds words are this project’s judgment.
    - **[Green et al. 2016, The Mid-Infrared Evolution of the FU Orionis Disk](https://arxiv.org/abs/1609.01765)** · FU Ori lost about 14% of its light over 12 years below about 20 µm, about 1.2% a year. Its 10 µm silicate feature held unchanged. It erupted in 1936 and has dimmed about 0.013 mag a year. Sets the 30%, 70% and 97% at 30, 100 and 300 Years. Only one object, and the class fades over decades, some unchanged over 15 years ([Kóspál et al.](https://arxiv.org/abs/astro-ph/0402292), read through a summary).
    - **[Late-time luminous red novae, A&A 706, A154, 2026](https://www.aanda.org/articles/aa/abs/2026/02/aa55226-25/aa55226-25.html)** · Stellar merger remnants stay bright in mid-infrared for years, and are seen years to decades on. No measured mid-infrared fade rate found, so “a merger’s dust should have cooled” by a century is this project’s reading. V838 Mon is still active 24 years on ([review, arXiv 2609.00130](https://arxiv.org/abs/2609.00130)).
    - **[Project Hephaistos IV, arXiv 2607.09460](https://arxiv.org/abs/2607.09460)** · JWST MIRI imaging and spectra of two Dyson-sphere candidates. Press reports say a background dusty galaxy lined up behind each. Read through search summaries only. Why a Close Reading of a glow’s light is a real move: `READ_HOURS` in lib/sim/minds.ts and components/close-reading.tsx. Two natural glows for each mind’s is a sample. Its time is now from physics, below. FU Orionis’s unchanged 10 µm silicate feature (Green et al., above) is why dust shows there.
- Closed 2026-10-14: the bright hosts with only a Gaia name have HD names. HYG had them, and the match was too tight. See Where neighbors can live.
- Closed 2026-10-15: HYG misspells GJ 1214 as “Onkaria”. The IAU named it Orkaria in 2023, from the Maa word for red ochre, and its planet Enaiposha ([IAU NameExoWorlds list](https://nameexoworlds.iau.org/_files/ugd/042af1_62a2c9fa6cfa44518808aacf598dafe6.pdf), [GJ 1214](https://en.wikipedia.org/wiki/GJ_1214)). Fixed in calcs/hosts.py, scripts/prepare-catalog.py and the atlas.
- Closed 2026-10-15: Gliese 428’s one Gaia source is B. A is HD 99279, K7, V 7.51. B is M0, V 8.82. The pair’s orbit is 5.76 arcseconds and 421.5 years ([ARI’s nearby star pages](https://wwwadd.zah.uni-heidelberg.de/aricns/cnspages/4c00875.htm), 1998). The Gaia source shines at G 8.08, near B’s expected 8.3 and far from A’s 7.1, by this project’s colour conversion. A has no Gaia parallax in the census. At about 67 AU it leaves B’s warm zone, 0.2 AU out, stable.
- Natural warm worlds: NASA’s 164 targets reach 23.3 pc, about 76 ly. The seed draws nothing past 50 ly, so the game’s sweep covers 110 stars.
- Gaia’s FLAME ages differ from asteroseismic and spin ages by a median of 4.7 billion years on 9 hosts. Closed 2026-10-15: calcs/hosts.py’s rule that drops an F or G star when FLAME’s upper bound is under a billion years drops none. Within 50 ly no F or G star has an upper bound under 2 billion.
- 58 Eridani has six spin ages from 0.43 to 1.1 billion years. It stays a host under the rule, since two reach a billion.
- Closed 2026-10-16: the warm zone’s outward drift. A world born frozen thaws at 62% of Earth’s light. See Warm worlds born frozen.
- Closed 2026-10-16: red dwarfs’ bright youth stays out of the rung draw. See Red dwarfs’ bright youth.
- Closed 2026-10-16: Nguyen et al. 2026’s fitted shorelines don’t replace the single line. See What sets a natural world’s rung.
- Closed 2026-10-16: the unknown powers of Earth’s aimed messages change nothing. Altair is no host. Gliese 581’s 2009 knock, about 3 × 10¹¹ W, clears the floor whatever 2008’s was. Lone Signal’s 3 kW is logged. See Earth’s aimed messages.
- Closed 2026-10-16: links for Project Daedalus’s 1978 report and Criswell 1985. Daedalus has no free text: the BIS sells a reprint, and its shop link works. Criswell’s book is in the Internet Archive’s lending library.

### Wrecking the watcher: a kill vehicle's flight, 2026-11-13

- **[Apollo's translunar injection](https://en.wikipedia.org/wiki/Trans-lunar_injection)** · Reference, from memory, checked against the article's figures. About 3.1 km/s from low Earth orbit sends a craft to the Moon's distance, and Apollo's crews took about 3 days.
  - Why it matters: the Moon's L4 and L5 points sit at the Moon's distance, so a craft that needs only to hit, not to stop, gets there on that one burn.
  - Used: `game/lib/sim/minds.ts` `WRECK_FLIGHT.moon`, 3 days. This project's arithmetic: a tonne kill vehicle on storable fuel at about 3.1 km/s of exhaust burns about 0.63 t, and 0.37 t hits at about a km/s.
- To a rock beside us the flight is a probe's, a Year, as our Close Look takes and Tianwen-2 took to Kamoʻoalewa, logged with the Close Look.

### A Close Look at the Sun–Earth L4 or L5, 2026-11-14

- **[ESA Vigil](https://en.wikipedia.org/wiki/Vigil_(space_mission))** and **[ROOM, “Vantage Vigil”, 2025](https://room.eu.com/article/vantage-vigil-europes-first-operational-space-weather-mission-nears-approval)** · Planned mission, not yet flown. Vigil would launch in 2031 to the Sun–Earth L5 point. On a shared launch it cruises about 44 months. On a dedicated launcher, 12 to 14 months. A NOAA/NASA summit deck gives about 3.5 Years.
  - Why it matters: a watcher found only by its laser at the Sun–Earth L4 or L5 opened nothing, a dead end in play. Its laser fixes the line it sits on, so a craft can search that line.
  - Used: `game/lib/sim/minds.ts` `CLOSE_FLIGHT.sun`, 1.5 Years. About 13 months on its own launcher, then a sweep along the line. This project's arithmetic: a telescope fixes a laser's direction to about an arcsecond, about 700 km at 1 AU. Where along it, we can't tell, across a zone some 30 million km deep. The camera sees a dark 10 cm body within about 200,000 km, so drifting along the line at 2 km/s it covers the zone in under half a Year.

### Taking the watcher home: what a lab could read of it, 2026-11-14

- **[Cosmic-ray exposure ages](https://en.wikipedia.org/wiki/Cosmic_ray_exposure_dating)** · Reference, from memory, checked against the article. Galactic cosmic rays make stable noble-gas isotopes such as neon-21 and helium-3 in anything left in space, at known rates. Counting them in milligrams dates a meteorite’s time in space, from about a million years to billions, to about 10 to 20%.
  - Why it matters: a watcher brought home would carry its own clock. It is the one thing a self-erased shell can’t hide.
  - Used: `game/lib/sim/minds.ts` `TAKE_STUDY` and `ageText`. The age shown is the world’s `arrivedYearsAgo`, in two figures.
- **[Presolar grains](https://en.wikipedia.org/wiki/Presolar_grains)** · Reference. Dust grains older than the Sun, found in meteorites, are known by isotope ratios unlike anything formed in our system.
  - Why it matters: the same test would show the watcher was made from another star’s matter, though not which star.
  - Used: the lab’s reading on the watcher’s page, `game/lib/game/leads.ts`, and the Mind’s, `game/lib/sim/knowledge.ts`.
