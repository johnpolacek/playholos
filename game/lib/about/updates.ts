// What /about/updates shows: each recheck of the research, newest first, and the results the game waits on, by date.
// A recheck adds a round here, moves what resolved off the watch, and logs its sources in HOLOS_RESEARCH.md.

/** A result the game waits on. `when` is a month as YYYY-MM, the earliest date given when sources differ. */
export type Watch = {
  when: string;
  name: string;
  settles: string;
  /** Only a rough date is known, so the month is a guess. */
  rough?: boolean;
};

/** One recheck: what changed, and what in the game changed with it. */
export type Round = {
  date: string;
  checked: number;
  changed: { what: string; game?: string }[];
};

export const WATCH: Watch[] = [
  {
    when: "2027-01",
    name: "Hera’s small craft land",
    settles: "Two small craft go down to the rocks DART hit. Dimorphos’s weight follows.",
  },
  {
    when: "2027-01",
    name: "HARPS3 repair",
    settles: "When the ten-year hunt for Earth twins at Sun-like stars starts.",
  },
  {
    when: "2027-01",
    name: "Alpha Centauri A, rechecked",
    settles: "Whether the giant JWST glimpsed in our nearest twin’s warm zone is real.",
    rough: true,
  },
  {
    when: "2027-01",
    name: "Kairos flies again",
    settles: "Whether Japan’s small rocket reaches orbit. OHISAMA waits on it.",
  },
  {
    when: "2027-02",
    name: "Roman’s first science",
    settles: "A coronagraph in space, and Epsilon Eridani b’s clouds.",
    rough: true,
  },
  {
    when: "2027-03",
    name: "PLATO launch",
    settles: "A search for Earth-sized worlds in Sun-like stars’ warm zones.",
  },
  {
    when: "2027-03",
    name: "Starship refuels in orbit",
    settles: "Whether a ship can fill up in orbit, the key to cheap deep space.",
    rough: true,
  },
  {
    when: "2027-03",
    name: "OHISAMA",
    settles: "The first power beamed from orbit to the ground.",
    rough: true,
  },
  {
    when: "2027-05",
    name: "Dimorphos weighed",
    settles: "How hard DART pushed, and so how well we can move a rock.",
    rough: true,
  },
  {
    when: "2027-06",
    name: "Artemis III",
    settles: "Both Moon landers dock with Orion in Earth orbit.",
  },
  {
    when: "2027-06",
    name: "LuSEE-Night",
    settles: "The first radio telescope on the Moon’s quiet far side.",
    rough: true,
  },
  {
    when: "2027-09",
    name: "NEO Surveyor",
    settles: "A telescope to find the dark rocks that could hit Earth.",
  },
  {
    when: "2027-10",
    name: "SPARC’s first plasma",
    settles: "Whether a compact magnet can hold fusion fire at a gain.",
    rough: true,
  },
  {
    when: "2028-03",
    name: "SPHEREx star catalogs",
    settles: "102 colors of every star, a new screen for odd warm ones.",
    rough: true,
  },
  {
    when: "2028-04",
    name: "RAMSES launch",
    settles: "A craft to ride beside Apophis as it passes Earth.",
  },
  {
    when: "2028-06",
    name: "Helion’s power plant",
    settles: "The first fusion electricity sold, to Microsoft.",
    rough: true,
  },
  {
    when: "2028-06",
    name: "Tianwen-3 launch",
    settles: "Mars rocks home by 2031, and a test of past life.",
    rough: true,
  },
  {
    when: "2028-07",
    name: "Rubin’s first data release",
    settles: "A year of the deep sky, where Planet Nine gets tested.",
    rough: true,
  },
  {
    when: "2029-03",
    name: "ELT first light",
    settles: "A 39 m mirror, and air read on worlds next door.",
  },
  {
    when: "2029-04",
    name: "Apophis flyby",
    settles: "A 340 m rock passing inside our satellites’ orbits.",
  },
];

export const ROUNDS: Round[] = [
  {
    date: "2027-01-01",
    checked: 146,
    changed: [
      {
        what: "A new draft names Gaia BH27 the nearest black hole, 421 light-years away, nearer than BH21.",
        game: "Not reviewed yet, so BH21 stays the nearest we name until our designer picks.",
      },
      {
        what: "A new draft reads DART’s push from its debris cloud and gets 2.1 times, not 3.6.",
        game: "We keep 3.6 until Hera weighs Dimorphos this year.",
      },
      {
        what: "Gaia’s new release gives two answers for how Andromeda moves, and they disagree. One puts a merger near 94%.",
        game: "Andromeda’s card stays a coin flip for now.",
      },
      {
        what: "A new paper says only one of the Dyson sphere candidates is still unexplained. Another still counts four.",
      },
      {
        what: "Both new Gaia papers doubt the orbit Gaia listed at Beta Hydri. BL Ceti’s planet stays a weak candidate.",
        game: "It fits our reading that Beta Hydri’s orbit is noise.",
      },
      {
        what: "The true weights of five cold giants round red dwarfs are out. Gliese 649 b is three times its least weight.",
        game: "Our map shows least weights, so it stays right.",
      },
      {
        what: "Our catalog of neighbor galaxies has a new release.",
        game: "Pinned to it. Our ten galaxies kept their numbers.",
      },
      {
        what: "MeerKAT listened to 18 clusters of galaxies, and FAST to K2-18. Neither heard anything.",
      },
      {
        what: "Roman sent its first images. Rubin’s second preview is out. Starship’s booster and ship were both caught.",
      },
      {
        what: "Five papers we cited as drafts are now published.",
      },
    ],
  },
  {
    date: "2026-12-03",
    checked: 34,
    changed: [
      {
        what: "Gaia DR4 is out. We rebuilt our census of the stars within 100 light-years from it.",
        game: "Our neighbors are now drawn from the new list. The old one is kept as a record.",
      },
      {
        what: "Within 50 light-years, 882 stars could host a neighbor, where the old list had 881. Nine came in and eight left, most of them near the edge.",
      },
      {
        what: "Five Sun-like stars proved a little hotter than we thought, so each counts half as a host.",
      },
      {
        what: "Gaia found no orbit at Delta Pavonis. The one-year orbit it lists at Beta Hydri is likely noise.",
      },
      {
        what: "Gaia’s nearest new planet candidate circles BL Ceti, 8.8 light-years away. It is about half Saturn’s mass, and unconfirmed.",
      },
      {
        what: "Gaia BH1 is 1,584 light-years away, not 1,560. Two new black hole candidates lie nearer, the closest at 657.",
        game: "BH21 is now the nearest black hole we name. BH1, BH2 and BH3 sit on the map at Gaia’s new distances.",
      },
      {
        what: "Gaia’s new brightness for cool stars disagrees with the old by a lot. We keep the old for now.",
      },
    ],
  },
  {
    date: "2026-12-01",
    checked: 150,
    changed: [
      {
        what: "Gliese 48 b is not a planet after all. Its discovery paper was withdrawn.",
        game: "It is gone from our map of known worlds. Its star may now hold an unseen warm world. 226 remain within 50 light-years.",
      },
      {
        what: "Hera saw the crater DART left, as wide as Dimorphos itself. The moonlet now tumbles.",
        game: "No mass yet, so we keep DART’s push at 3.6 times.",
      },
      {
        what: "The world’s AI chips grew 2.6 times last year, down from 3.5 the year before.",
        game: "The design said 3.4. Our pace is set by power, not by today’s rush, so it holds.",
      },
      {
        what: "LTT 1445 A b, a rocky world 22 light-years away, is bare rock with no real air.",
        game: "It fits the line we draw between worlds that keep air and worlds that lose it.",
      },
      {
        what: "The VLA listened to 210,000 nearby stars for a steady broad hum, and heard none.",
      },
      {
        what: "A new test for a world’s hum: its air blocks it below a set pitch, and that pitch swings with each orbit.",
      },
      {
        what: "A dark forest paper we cite was revised. It no longer says hiding is safest.",
        game: "The design now says so.",
      },
      {
        what: "Starship’s ship came back from orbit and was caught by its tower.",
      },
      {
        what: "SPHEREx’s first map of the whole sky in 102 colors is out. Biomemory now sells DNA storage.",
      },
      {
        what: "Eight papers we cited as drafts are now published.",
      },
      {
        what: "Gaia’s fourth release is due December 2, a day after this check.",
        game: "We rebuild our star census once it is checked.",
      },
    ],
  },
  {
    date: "2026-11-07",
    checked: 525,
    changed: [
      {
        what: "Andromeda’s merger odds: a 2026 study puts it near 90%, not a coin flip.",
        game: "We keep the coin flip for now. The study calls its own answer inconclusive, and Gaia’s next release may settle it.",
      },
      {
        what: "GJ 887 d: a warm-zone world 10.7 light-years away, found in 2026.",
        game: "Our Mind now knows it at Year 0, as a candidate.",
      },
      {
        what: "HARPS3 never started. Its cooler exploded on its first night.",
        game: "Its finds by 2036 still land before Year 0. The source text is fixed.",
      },
      {
        what: "Epsilon Indi Ab weighs 7.6 Jupiters, more than first thought.",
      },
      {
        what: "AI gets twice as efficient every 5 or 6 months, faster than the 8 we used.",
        game: "The yardstick for a neighbor’s gift is updated. Its steps hold.",
      },
      {
        what: "The odd heat of two Dyson sphere candidates came from galaxies behind them. The rest are still open.",
        game: "The design now says so.",
      },
      {
        what: "FAST listened to Groombridge 34 A and B, and heard nothing.",
        game: "Both now show as heard on the Research page’s star map.",
      },
      {
        what: "Hera reached Didymos. Starship reached orbit. Roman launched.",
      },
      {
        what: "Our catalog of neighbor galaxies has a new release, with 250 updated.",
        game: "Pinned to the new release. Our ten galaxies kept their numbers.",
      },
      {
        what: "About 19 papers we cited as drafts are now published.",
      },
      {
        what: "Two surveys of nearby galaxies find no galaxy-wide waste heat, under about 2 to 3%.",
        game: "It fits our quiet sky: no mind fills a galaxy.",
      },
      {
        what: "Mars may hold signs of past life, but the trip home lost its funding. China aims for 2031.",
      },
      {
        what: "Glass archives that last 10,000 years now work in the lab.",
      },
    ],
  },
];

/** A watch month as a fractional year, for placing it on a line. */
export const yearOf = (when: string) => {
  const [y, m] = when.split("-").map(Number);
  return y + (m - 0.5) / 12;
};

/** A watch month as words, like “Dec 2026”. */
export const monthOf = (when: string) =>
  new Date(`${when}-15T12:00:00Z`).toLocaleDateString("en-US", {
    month: "short",
    year: "numeric",
    timeZone: "UTC",
  });
