# 3D Replay fact-check (replay-01 to replay-11)

Checked Dec 2, 2026. NFL plays were checked against the official NFL play-by-play (GSIS text, as published in the
nflverse `play_by_play_<season>.csv.gz` releases: https://github.com/nflverse/nflverse-data/releases/tag/pbp).
Pro-Football-Reference blocks automated fetches (HTTP 403), so the nflverse copy of the same league feed was used.
College plays were checked against ESPN's play-by-play feed
(`site.api.espn.com/apis/site/v2/sports/football/college-football/summary?event=<id>`), plus AP / SI / team-site
accounts. Wikipedia was only used as a pointer to its cited sources.

Verdicts: TRUE / IMPRECISE / FALSE. Geometry is a recreation guide: "offense's view" means looking from the team
with the ball toward the end zone it is attacking. Confidence: high / medium / low.

Sensitivity check (all items): nothing mocks a player's character, injuries or off-field life, and nothing touches
gambling. Roasts are about teams, results and play calls ("Worst call ever" is about the coaching decision; "Send
this to a Patriots fan" is a team roast). Keep it that way if lines are rewritten: e.g. say "Gronk can't catch him",
not jokes about any player personally.

---

## replay-01 The Kick Six (Iron Bowl, Nov 30, 2013, Auburn)

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | No. 1 Alabama, No. 4 Auburn | TRUE | AP poll: Alabama 1 (11-0), Auburn 4 (10-1). |
| 1 | Tied at 28, one second left | TRUE | ESPN PBP: 28-28; Yeldon's run to the Auburn 38 ended at 0:01 after review, Auburn timeout at 0:01. |
| 2 | Alabama tries a 57-yard field goal to win it | TRUE | ESPN PBP: "Adam Griffith 57 yard field goal MISSED returned by Chris Davis for a TOUCHDOWN." |
| 3 | It's short; Davis waiting nine yards deep | TRUE | AP (via Yahoo) and Columbus Ledger-Enquirer: fielded nine yards deep, just in front of the goalposts. |
| 4 | Touchdown, no time left, Auburn wins 34-28 | TRUE | ESPN: clock 0:00, final Auburn 34, Alabama 28. No PAT was needed. |
| 5 | About 109 yards, end zone to end zone | TRUE | 109 yards on the field (radio call and most reports). Note: NCAA stats credit it as a 100-yard return, because college measures end-zone returns from the goal line; "about a hundred and nine yards" is fine as the distance run. |

Lines ready to voice: keep as written.

Geometry:
- Line of scrimmage: Auburn 38 (ESPN spot). A 57-yard try normally means a hold about 7 yards back (Auburn 45-47);
  put the hold at the Auburn 46 or 47 and it reads right. (High on LOS, medium on the exact hold spot.)
- Davis: caught about 9 yards deep (one yard inside the end line), roughly centered under the goalposts. (High.)
- Run: he angled to his left and ran up the left sideline (his left) the length of the field into the opposite
  end zone. (Medium-high: Wikipedia citing Ledger-Enquirer; SI clip description "up the left sideline".)

Sources: https://www.espn.com/college-football/playbyplay/_/gameId/333340002 ;
https://en.wikipedia.org/wiki/Kick_Six (pointer to AP "No. 4 Auburn beats No. 1 Alabama on rare play" and Ledger-Enquirer) ;
https://www.theblaze.com/news/2013/11/30/hard-to-fathom-finish-check-out-last-second-109-yard-touchdown-return-that-just-toppled-college-footballs-1-team

---

## replay-02 The Music City Miracle (AFC Wild Card, Jan 8, 2000, Nashville)

Official PBP: "(:20) S.Christie 41 yard field goal is GOOD" (BUF 16-15). "(0:16) S.Christie kicks 46 yards from BUF 30
to TEN 24. L.Neal to TEN 25 for 1 yard. Lateral to F.Wycheck to TEN 25 for no gain. Lateral to K.Dyson for 75 yards,
TOUCHDOWN." Clock after: 0:03. Del Greco PAT good, 22-16 final.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Bills up 16-15, 16 seconds left, Titans return a kickoff | TRUE | Christie FG with 0:20 left; kickoff at 0:16. |
| 2 | Neal catches it and hands it to Wycheck | TRUE | Neal fielded it at the 24-25 and handed it to Wycheck (scored as a lateral). |
| 3 | Wycheck turns and throws it back across the field to Dyson | TRUE | Cross-field throw from the right side to Dyson on the left. |
| 4 | Dyson has nothing but grass in front of him | IMPRECISE (hype) | He had a wall of blockers and ran the sideline untouched; "nothing but grass" is fine as a broadcast-style line. Optional: "And Dyson has a wall of blockers and an open sideline." |
| 5 | 75 yards, touchdown, Titans win 22-16 | TRUE | 75-yard TD with 3 seconds left, PAT made it 22-16 (one source says 76; the official book says 75). |
| 6 | Replay said the throw was a lateral | TRUE | Referee Phil Luckett's review upheld the on-field ruling (lateral). Precise wording: "Replay upheld it as a lateral." |

Lines ready to voice: keep as written (optional softer line 4 above).

Geometry:
- Kickoff from the Buffalo 30, landing at the Tennessee 24. (High.)
- Neal fields it at the Titans 24-25, middle of the field, slightly right (offense's view), and hands to Wycheck
  at the 25. (Medium.)
- Wycheck drifts toward the right sideline, turns and throws across to Dyson near the left numbers around the
  Titans 25 (ball roughly level / slightly backward). (High on direction.)
- Dyson runs 75 yards up the left sideline (offense's view) into the far end zone. (High: AP "down the left sideline".)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (1999 season, game 1999_18_BUF_TEN) ;
https://www.ksl.com/article/46648865/nfl-at-100-ap-was-there-music-city-miracle ;
https://www.espn.com/nfl/story/_/id/28441088/music-city-miracle-turns-20-how-happened-where-players-now

---

## replay-03 The Miami Miracle (Dec 9, 2018, Miami)

Official PBP: "(:07) (Shotgun) 17-R.Tannehill pass short right to 10-K.Stills to MIA 45 for 14 yards. Lateral to
11-D.Parker to MIA 48 for 3 yards. Lateral to 32-K.Drake for 52 yards, TOUCHDOWN." Before: NE 33-28, ball at MIA 31.
After: 34-33, END GAME (no PAT).

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Patriots up 33-28, 7 seconds left, 69 yards away | TRUE | Ball at the Miami 31, snap at 0:07. |
| 2 | Tannehill throws to Stills over the middle | IMPRECISE | Official: "pass short right". Stills lined up wide right and cut in toward the middle, catching it at his own 45. |
| 3 | Stills to Parker, Parker to Drake | TRUE | Two laterals: Stills to Parker (MIA 45), Parker to Drake (MIA 48). |
| 4 | Drake cuts to the sideline and the whole defense is behind him | FALSE | Drake got the ball already near the right sideline. He had to cut inside around Patrick Chung near the 40, then back outside, and Gronkowski and Duron Harmon were still in front of him until Gronk stumbled around the 10. |
| 5 | Touchdown, no time left, 34-33 | TRUE | Time expired; Miami skipped the PAT. |
| 6 | 69 yards, two laterals, zero seconds | TRUE | (The play itself lasted about 17 seconds of real time.) |

Corrected lines:
- 2: "Tannehill hits Kenny Stills at his own forty-five."
- 4: "Drake takes it up the right sideline. Only Gronk is left, and he can't catch him."

Geometry:
- Snap: Miami 31, shotgun. Stills splits wide right, Amendola in the right slot. (High.)
- Stills catches it at the Miami 45, inside the right numbers, after cutting toward the middle. (High.)
- Parker takes the pitch around the 45-46 and drifts diagonally toward the right sideline, pitching at about the
  Miami 48 / midfield. (High.)
- Drake catches it near the right sideline at the Miami 48, runs up the right side, veers inside the numbers just
  inside the New England 40 (around Chung), loops back outside, beats Gronkowski's stumble near the 10 and scores
  near the right pylon. (High: Dolphins All-22 film review.)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (2018_14_NE_MIA) ;
https://miamidolphins.com/news/all-22-film-review-the-miami-miracle ;
https://www.miamidolphins.com/news/the-miami-miracle-an-oral-history

---

## replay-04 The Philly Special (Super Bowl LII, Feb 4, 2018, Minneapolis)

Official PBP: "(:38) (Shotgun) 88-T.Burton pass short right to 9-N.Foles for 1 yard, TOUCHDOWN." Before: 4th and 1 at
the NE 1, PHI 15-12. Elliott PAT made it 22-12. Final: Eagles 41, Patriots 33.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Fourth and goal from the one, 38 seconds left in the half | TRUE | Snap at 0:38 (34 seconds were left after the play; that's why some sources say 34). |
| 2 | The snap goes to running back Corey Clement | TRUE | Direct snap to Clement; Foles had walked up behind right tackle Lane Johnson. |
| 3 | Clement pitches to tight end Trey Burton, "a former college quarterback" | IMPRECISE | Burton was a dual-threat high school QB, recruited to Florida as a quarterback, and played some quarterback (wildcat) there among several positions. "Former college quarterback" overstates it. |
| 4 | Foles wide open in the end zone | TRUE | Pass "short right"; Foles caught it over his right shoulder. |
| 5 | Eagles won 41-33 | TRUE | |

Corrected line 3: "Clement flips it to tight end Trey Burton, who came to college as a quarterback."
(Also true and simpler: "...Trey Burton, a high school quarterback.")

Geometry:
- Ball at the New England 1, shotgun; Clement is the deep back about 5-6 yards behind the center (the 6-7 yard
  line); Foles starts in shotgun then walks up behind the right tackle. (High on Foles; medium on Clement's spot.)
- Clement takes the snap and runs left; Burton comes back the other way and takes the pitch, rolling to the right.
  (Medium: it's a reverse; exact pre-snap alignment of Burton not confirmed in text sources, check the video.)
- Foles releases out the right side into the right half of the end zone, about 1-3 yards deep, ball over his
  right shoulder. (High on side.)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (2017_21_PHI_NE) ;
https://en.wikipedia.org/wiki/Philly_Special (pointer) ;
https://www.nbcsportsphiladelphia.com/nfl/looking-at-differences-between-philly-special-and-philly-philly-on-film/341752/ ;
https://floridagators.com/sports/football/roster/trey-burton/1549 ;
https://floridagators.com/news/2025/11/5/football-from-prized-recruit-to-super-bowl-champ-trey-burton-now-cherishes-hall-of-fame-nod-as-a-family-man-florida-gators-eagles-super-bowl

---

## replay-05 The Helmet Catch (Super Bowl XLII, Feb 3, 2008, Glendale)

Official PBP (final drive):
- (1:15) 3rd and 5, NYG 44: "E.Manning pass deep middle to 85-D.Tyree to NE 24 for 32 yards (37-R.Harrison)."
- (:59) sacked at NE 25 for -1 (A.Thomas). (:51) incomplete short left to Tyree. (:45) pass short right to
  S.Smith pushed out at NE 13 for 12. (:39) "pass short left to 17-P.Burress for 13 yards, TOUCHDOWN." Final 17-14.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Patriots 18-0, one win from a perfect season | TRUE | 16-0 regular season plus two playoff wins. |
| 2 | Down 14-10, third and five, 75 seconds left | TRUE | 3rd and 5 at the Giants 44, 1:15. |
| 3 | Manning grabbed from every side, breaks free | TRUE (description) | Jarvis Green and Richard Seymour had him by the jersey. |
| 4 | Deep to Tyree, pinned against his helmet | TRUE | With Rodney Harrison fighting for it. |
| 5 | 32 yards; four plays later Burress scores; 17-14 | TRUE | Sack, incompletion, Smith 12-yard catch, then Burress's 13-yard TD: the fourth play after the catch, 35 seconds left after the PAT. |
| 6 | Nineteen and oh, gone | TRUE | A win would have made them 19-0. |

Lines ready to voice: keep as written.

Geometry:
- Snap at the Giants 44, shotgun. Manning escapes the pocket around his own 34-36, drifting slightly right, then
  throws. (Medium.)
- Tyree catches it at the New England 24, middle of the field (official "deep middle"), Harrison on his back.
  (High on yard line and "middle".)
- Burress TD: from the New England 13, "short left": a fade to the left corner of the end zone (offense's view).
  (High on side.)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (2007_21_NYG_NE) ;
https://www.nfl.com/news/tyree-makes-catch-of-a-lifetime-helps-giants-rally-past-patriot-09000d5d8067df0e ;
https://www.espn.com/nfl/story?id=3229484

---

## replay-06 Second and goal (Super Bowl XLIX, Feb 1, 2015, Glendale)

Official PBP: "(1:06) M.Lynch left tackle to NE 1 for 4 yards." Then "(:26) (Shotgun) 3-R.Wilson pass short right
intended for 83-R.Lockette INTERCEPTED by 21-M.Butler at NE -1." Seattle had one timeout left (used #2 at 1:06).
Final: Patriots 28, Seahawks 24.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Down 28-24, second and goal from the one, 26 seconds left | TRUE | |
| 2 | Lynch in the backfield; they throw it | TRUE | Shotgun, Lynch in the backfield beside Wilson (medium: widely described on the broadcast; text sources say Lynch was on the field and they chose not to run). Safe fallback: "They have Marshawn Lynch. They throw it." |
| 3 | Undrafted rookie Malcolm Butler jumps the route | TRUE | Undrafted out of Division II West Alabama; first undrafted rookie with a Super Bowl interception (Elias). |
| 4 | Interception. Patriots win | IMPRECISE (minor) | Twenty seconds were left; the Patriots then kneeled it out. Fine as a story beat; precise version below. |
| 5 | One yard, three tries left | TRUE | 2nd, 3rd and 4th down, plus one timeout. |

Optional precise line 4: "Interception. Patriots win, twenty-eight to twenty-four."

Geometry:
- Ball at the New England 1 (about the 1-yard line, often called the half-yard line), Wilson in shotgun around the 6.
  (High.)
- Two receivers stacked on the right side (offense's view), Jermaine Kearse in front, Ricardo Lockette behind;
  Brandon Browner jams Kearse at the line. (High on the right-side stack.)
- Lockette runs a quick slant inside; Butler, lined up behind the stack, breaks on it and intercepts at the goal
  line, about one yard deep in the end zone, just right of the middle. (High on "at NE -1"; medium on lateral spot.)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (2014_21_NE_SEA) ;
https://bleacherreport.com/articles/2351199-butler-becomes-1st-undrafted-rookie-with-interception-in-super-bowl ;
https://www.pff.com/news/analysis-notebook-super-bowl-xlix-that-play ;
https://www.nfl.com/news/butler-s-late-int-lifts-patriots-to-fourth-super-bowl-title-0ap3000000467455

---

## replay-07 The Prayer at Jordan-Hare (Nov 16, 2013, Auburn)

ESPN PBP: "(0:36) 4th & 18 at AUB 27 ... Nick Marshall pass complete to Ricardo Louis for 73 yards for a TOUCHDOWN"
(clock 0:25). "Jonathan Wallace pass attempt failed" (two-point try). Georgia then drove to the Auburn 20; Murray's
last pass fell incomplete. Final: Auburn 43, Georgia 38.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Down 38-37, fourth and eighteen, 36 seconds left | TRUE | At the Auburn 27. |
| 2 | Marshall throws it deep down the middle | TRUE (approx.) | Deep throw into the middle of the field, about 50+ yards in the air. |
| 3 | Two Georgia defenders go up, and it bounces off them | IMPRECISE | Tray Matthews and Josh Harvey-Clemons both went up; Harvey-Clemons tipped it with his right hand and it ricocheted over Matthews' helmet. |
| 4 | Right into the hands of Ricardo Louis | IMPRECISE (minor) | Louis found it over his shoulder, juggled it around the 15 and secured it around the 9. |
| 5 | 73 yards, touchdown, Auburn wins 43-38 | IMPRECISE | 73 yards and the TD are right, but 25 seconds were left, the two-point try failed, and Georgia drove to the Auburn 20 before the final incompletion. Auburn did win 43-38. |
| 6 | Two weeks later, Auburn did it again with the Kick Six | TRUE | Nov 16 to Nov 30, 2013. |

Corrected lines:
- 3: "Two Georgia defenders go up. One of them tips it."
- 4: "Ricardo Louis juggles it, and holds on."
- 5: "Seventy-three yards. Touchdown, with twenty-five seconds left. Auburn holds on, forty-three to thirty-eight."

Geometry:
- Snap at the Auburn 27. Marshall drops to about his own 17, steps up to the 20 and throws. (Medium-high.)
- Tip at about the Georgia 20-25, middle of the field (two-deep defenders converging). (Medium; sources put the
  tip between the 25 and 20.)
- Louis gathers it around the 15-9 and runs straight in (south end zone at Jordan-Hare). Side of the field is not
  established in text sources: use center / slightly right. (Low on side.)

Sources: https://www.espn.com/college-football/playbyplay/_/gameId/333200002 ;
https://en.wikipedia.org/wiki/Prayer_at_Jordan%E2%80%93Hare (pointer to Auburn IMG radio, AL.com, Gadsden Times) ;
https://www.pressreader.com/usa/usa-today-international-edition/20131118/282089159545226 ;
https://www.foxsports.com/stories/college-football/prayer-in-jordan-hare-looms-large-over-georgias-trip-to-auburn

---

## replay-08 The longest play in football (109 yards)

Official PBP:
- 2007-11-04 SD at MIN: "(:04) R.Longwell 57 yard field goal is No Good ... A.Cromartie at LAC -9 for 109 yards,
  TOUCHDOWN. Longest Play in NFL History" (end of first half).
- 2013-10-27 GB at MIN: "T.Masthay kicks 74 yards from GB 35 to MIN -9. C.Patterson for 109 yards, TOUCHDOWN"
  (opening kickoff).
- 2021-09-26 ARI at JAX: "(:02) M.Prater 68 yard field goal is No Good ... J.Agnew at JAX -9 for 109 yards,
  TOUCHDOWN" (end of first half).
- A scan of every NFL play from the 2022 season through Nov 29, 2026 found no return of 105+ yards other than Keisean
  Nixon's 105-yarder (2022). So it is still exactly three.

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Longest play possible in football is 109 yards | IMPRECISE | True for the NFL (the end line is out of bounds, so 109 is the max that can be recorded). College credits end-zone returns as 100 max, so say "in the NFL". |
| 2 | Done three times in NFL history | TRUE | Cromartie, Patterson, Agnew (as of Nov 29, 2026). |
| 3 | Cromartie 2007, missed FG, caught nine yards deep | TRUE | Longwell's 57-yard miss (some sources say 58), caught at the -9. |
| 4 | Patterson 2013, a kickoff | TRUE | Opening kickoff vs Green Bay, caught at the -9. |
| 5 | Agnew 2021, another missed field goal | TRUE | Prater's 68-yard miss, caught at the -9. |
| 6 | "Can you name another one?" | IMPRECISE (framing) | There is no other NFL one, so the ask invites wrong answers. |

Corrected lines:
- 1: "The longest play possible in the NFL is one hundred and nine yards."
- 6: "You can't run farther than that. Which one was the best? Comment."
  (Or tie it to replay-01: "Auburn's Chris Davis ran about that far in college. The Kick Six.")

Geometry (all three: caught about one yard inside the end line, nine yards deep):
- Cromartie: Longwell kicks from about the San Diego 47 (line of scrimmage near the SD 40); Cromartie leaps to catch
  it at the back line and returns it up the right sideline. (Medium: Hall of Fame report "down the right sideline".)
- Patterson: kickoff from the Green Bay 35 to the Minnesota -9; path not confirmed in text sources (low): check the
  video before animating a sideline.
- Agnew: Prater kicks from about midfield (68-yard try: line of scrimmage near the Jacksonville 49-50); Agnew catches
  it with his feet just in front of the end line and goes up the left sideline. (High: ESPN.)

Sources: https://github.com/nflverse/nflverse-data/releases/tag/pbp (2007_09_SD_MIN, 2013_08_GB_MIN, 2021_03_ARI_JAX,
and 2022-2026 season files) ; https://www.nfl.com/news/san-diego-s-cromartie-sets-nfl-record-with-109-yard-fg-return-09000d5d803decef ;
https://www.si.com/nfl/2013/10/28/cordarrelle-patterson-kickoff-return-record-minnesota-vikings ;
https://www.espn.com/nfl/story/_/id/32285684/jacksonville-jaguars-jamal-agnew-scores-td-109-yard-kick-six-matt-prater-misses-68-yard-fg-attempt

---

## replay-09 Hail Flutie (Nov 23, 1984, Boston College at Miami, Orange Bowl)

| # | Claim | Verdict | Correct fact |
|---|-------|---------|--------------|
| 1 | Down 45-41, six seconds left, 48 yards to go | TRUE | Ball at the Miami 48 with 0:06 after three quick plays from the BC 20. |
| 2 | Flutie scrambles back and throws it as far as he can | TRUE | Scrambled right, back to his own 37, and threw it about 63-64 yards in the air into a strong wind. |
| 3 | Everyone is in the end zone; the ball sails over all of them | IMPRECISE (minor) | The pack was around the goal line; the ball came down over the defenders, untouched, to Phelan who had slipped behind them. |
| 4 | Phelan catches it, touchdown, BC wins 47-45 | TRUE | 48-yard TD as time expired; no PAT. |
| 5 | Flutie won the Heisman that season | TRUE | Won the 1984 Heisman (announced Dec 1). Note: ESPN says voting had ended before this game, so don't imply the pass won it. |

Corrected line 3: "Everyone is at the goal line. The ball sails over all of them."

Geometry:
- Snap at the Miami 48; three receivers split out to the right (Musburger: "three wide receivers out to the right").
  (Medium.)
- Flutie scrambles right and back to his own 37 and throws from near the right hash. (High on 37; medium on hash.)
- Phelan catches it just past the goal line, a yard or two deep, behind the defenders; roughly center of the end
  zone. (Medium on depth; low on side.)

Sources: https://www.espn.com/ncf/features/heisman/_/year/1984/set/6 ;
https://en.wikipedia.org/wiki/Hail_Flutie (pointer to AP "'Hail Mary' decides it, 47-45" and SI "It wasn't a fluke. It was a Flutie," Dec 3, 1984) ;
https://www.cbssports.com/college-football/news/four-sides-of-the-story-hail-flutie-on-cbs-looks-at-doug-fluties-unforgettable-td-pass-to-beat-miami

---

## replay-08 rewrite (Dec 8, 2026): one play shown, Agnew's 109 (Cardinals at Jaguars, Sep 26, 2021)

The draft listed three plays; the replay shows one (Agnew: the best-sourced geometry, same shape as replay-01) and
names the other two at the end. Blind re-check Dec 8, 2026 (separate agent, nflverse 1999-2026 + ESPN + CBS): 7/7 TRUE.

| # | Line | Verdict | Note |
|---|------|---------|------|
| 1 | The longest play possible in the NFL is 109 yards | TRUE | The longest the official stats can record (NGS had Agnew running ~121). |
| 2 | Tied at seven, two seconds left in the half | TRUE | 7-7, snap at 0:02 after a Jaguars timeout. |
| 3 | Arizona tries a 68-yard field goal | TRUE | Matt Prater. |
| 4 | It's short; Agnew catches it nine yards deep | TRUE | At JAX -9, feet just in front of the end line. |
| 5 | 109 yards, touchdown (up his left sideline) | TRUE | ESPN. Halftime 13-7 (PAT wide left). |
| 6 | Done three times: Cromartie 2007, Patterson 2013, Agnew | TRUE | Only three 109-yard plays 1999 to Dec 7, 2026; nothing over 105 since 2021. |

---

## replay-10 The Minneapolis Miracle and replay-11 The Catch (blind check Dec 10, 2026)

Separate agent, no access to our drafts' sources: ESPN game API + nflverse 2017 pbp (R10), 49ers.com / ESPN Classic /
NFL.com / Deseret News AP archive (R11). Pro-Football-Reference returned 403.

| Item | # | Line | Verdict | Note |
|------|---|------|---------|------|
| 10 | 1 | Saints up 24-23, ten seconds left, Vikings at their own 39 | TRUE | Snap at 0:10, 3rd and 10 at MIN 39. |
| 10 | 2 | Keenum throws to the sideline for Diggs | TRUE | Charted "deep right"; caught at about the NO 34 (27 air yards). |
| 10 | 3 | (draft) "The tackle misses. He stays on his feet." | IMPRECISE | Diggs stumbled and put a hand on the turf (untouched, so not down). Now: "The safety dives and misses. Diggs stays in bounds." |
| 10 | 4 | 61 yards, touchdown, no time left, Vikings win 29-24 | TRUE | Try was a kneel. |
| 10 | 5 | (draft) "first playoff game to end on a TD with no time left" | TRUE (wording) | Now: "decided by a touchdown on the final play of regulation" (ESPN: first fourth-quarter walk-off TD in playoff history). |
| 11 | 1 | Cowboys up 27-21, 58 seconds left, 3rd and 3 from the 6 | TRUE | 58 s at the snap (TD at 0:51). |
| 11 | 2 | Montana rolls right, three Cowboys chase him | TRUE | Jones, Bethea, D.D. Lewis. |
| 11 | 3 | Off his back foot, high, to the back of the end zone | TRUE | NFL.com: "off his back foot ... back corner". |
| 11 | 4 | Clark leaps and catches it with his fingertips, touchdown | TRUE | Over Everson Walls, 6 yards. |
| 11 | 5 | The kick makes it 28-27 and the 49ers hold on | TRUE | Wersching PAT; Pillers sack-fumble, Stuckey recovery. |
| 11 | 6 | Two weeks later, their first Super Bowl | TRUE | Super Bowl XVI, Jan 24, 1982, 26-21. |

Geometry: R10 catch at the right sideline (offense's view), NO 34; Keenum in shotgun at about MIN 32-33; hash unknown.
R11 catch at the back line, right side, not at the pylon; Montana threw from about the DAL 12-14 near the right
sideline. Cards checked in the same pass: cap-19/20, pain-13/14, rank-14 all TRUE; rank-13 was FALSE as a leaders list
(Ovechkin, active, 931 on Dec 10, 2026), so it is now "retired players". Clocks for pain-14 from the Hall of Fame's
"Bills - Greatest Comeback" score stamps.

## replay-12 The Immaculate Reception (blind check Dec 10, 2026, separate agent)
13/13 claims TRUE: AFC Divisional, Dec 23, 1972, Three Rivers; Raiders led 7-6; 22 s left; 4th and 10 at the
Pittsburgh 40; Bradshaw flushed out of the pocket to the right; Tatum hit Fuqua as the ball arrived and it went
backward; Harris caught it at his shoe tops; officially "Harris 60 pass from Bradshaw"; final 13-7 (Gerela's PAT, 5 s
left after the TD, so 12-7 before the kick); the Steelers' first playoff win (only earlier playoff game: 1947, lost
21-0); whether it touched Tatum is still argued. Geometry used: throw from about the PIT 29 to Fuqua at about the OAK
34; Harris catches at about the OAK 43 and runs down the left sideline (stiff-arm on Jimmy Warren near the goal line).
Sources: profootballhof.com/football-history/the-immaculate-reception/, steelers.com (It all started with the
Immaculate Reception), en.wikipedia.org/wiki/Immaculate_Reception (PFR box score returned 403).

## replay-13 The River City Relay and replay-14 The Holy Roller (blind check Dec 11, 2026, separate agent)
R13: Jaguars led 20-13 (Marler 35-yd FG); snap at the NO 25 on 2nd and 10; Brooks to Stallworth (official spelling
Donté), caught near midfield, 42 yards to the JAX 33; laterals to M. Lewis (to the JAX 26), D. McAllister (to the JAX
21), J. Pathon (21 yards, TD): exactly three; "J.Pathon 75 yd. pass play", clock at 0:00; Carney's PAT "No Good, Wide
Right"; final 20-19; the loss ended the Saints' playoff hopes (an OT win wouldn't have been enough, so we never say the
kick cost them the playoffs). **Fixed:** "seven seconds" is the popular number, but the official gamebook has the
snap at :06, so the voice says "one play left" and the bug reads 0:06. Geometry used: catch at midfield on the right
side, Stallworth cuts inside to the 33; Pathon takes the last toss at about the JAX 24 on the right and runs down the
right side (the defense had flowed left). Source: NFL gamebook PDF (static.www.nfl.com ... 10012003-1221-...pdf),
en.wikipedia.org/wiki/River_City_Relay, thecomeback.com.
R14: Chargers led 20-14; 10 s left; Raiders' ball at the SD 14; Stabler, about to be sacked by Woodrow Lowe at about
the SD 23-24, fumbled forward (officially a fumble; HOF names Fred Dean instead, so the voice names no defender);
Banaszak couldn't pick it up at about the 12 and pushed it on; Casper batted and kicked it from about the 5 into the
end zone and fell on it (20-20); Mann's PAT, 21-20; 1979 rule change (after the two-minute warning or on 4th down,
only the fumbler may advance it). All TRUE. Side of the field unknown: drawn in the middle.
Cards checked in the same pass: hilo-13 (Howe 801, Gretzky 894, Ovechkin passed Gretzky Apr 6, 2025), hilo-14 (Owens
15,934, Moss 15,292, only Rice and Fitzgerald above Owens), boxscore-14 (Wilt 100, Mar 2, 1962, Hershey, 28/32 FT,
career .511), boxscore-15 (Vander Meer, Jun 11 and 15, 1938; Ebbets Field's first night game; still the only one):
all TRUE. **FALSE and dropped:** "Kobe's 81 is second" (Bam Adebayo scored 83 on Mar 10, 2026), so boxscore-14's
send line only says 81 isn't the record; no free-throw-record line either (Adebayo made 36 that night).

## replay-15 The Band Play and replay-16 The Fail Mary (blind check Dec 13, 2026, separate agent)
R15: Stanford led 20-19 after Harmon's FG (Elway's timeout left 8 s; 4 s remained for the kickoff); Harmon squibbed
from the Stanford 25 (15-yard celebration penalty); Moen -> Rodgers -> Garner -> Rodgers -> Ford -> Moen: five laterals;
Ford's lateral was blind over his right shoulder from about the Stanford 27; 144 band members on the field; Moen ran
through them; final 25-20, no extra point attempted. Garner's knee is a well-known dispute (Stanford says down, Garner
says no; replays inconclusive), hence the thumbs vote. All TRUE. **Not stated:** the fielding spot (sources say Cal 43,
44, 45 or 46), return yards, and a run direction (the play zigzagged); the voice says none of them.
R16: Packers led 12-7; 8 s left, 4th and 10 at the GB 24; Wilson scrambled and threw to the corner of the end zone
(direction and corner unverified, so the voice says neither); Tate shoved Sam Shields, no flag (NFL later said OPI
should have been called); Jennings and Tate both had hands on it; ruled simultaneous catch, upheld on review; 14-12
after the PAT ~10 min later; replacement officials; NFLRA deal Sep 26, 2012 ("two days later"); 24-yard TD. **Reworded:**
the back judge "waved his arms" (widely read as touchback, not settled), so the voice no longer says "signaled touchback".
Cards checked in the same pass: cap-21 (2010-11 Mavs: Barea, Cardinal, Mahinmi real; "Marcus Pellton" no NBA player),
cap-22 (Bills starters Losman 2005-08, Edwards 2007-10, Thad Lewis 2013 real; "Tanner Wolcott" no NFL player; drought
17 seasons, 2000-16), guess-15 Tim Duncan and guess-16 Randy Moss: all TRUE. **Reworded:** Moss's "still the rookie
record" dropped (the 2026 season is in progress), the clue is just "17 TD catches as a rookie".

## replay-17 The Kick Six and replay-18 The Miracle at the Meadowlands (blind check Dec 17, 2026, separate agent)
R17: tied 28-28 (Coates TD, 32 s left); Yeldon ran out of bounds at the AU38 with 0:00 showing, and the review put
0:01 back; Griffith's 57-yard try missed short; Davis caught it in the end zone and scored with no time left; no PAT;
final 34-28; Alabama No. 1 (11-0), Auburn No. 4 AP/BCS and in the BCS title game (official Alabama play-by-play, ESPN,
Fox Sports). All TRUE. **Not stated (sources disagree):** how deep he caught it (9 yards vs "back of the end zone"),
the return length (officially 100 yards, widely 109, so no yard counter), which sideline, and "untouched".
R18: Giants led 17-12; 31 s left at the snap (the "20 seconds" figure is after the TD); Eagles had no timeouts; the
Giants called a handoff to Csonka ("65 Power-Up") instead of a kneel; the exchange was fumbled and hit the turf;
Edwards returned it 26 yards; 19-17 final; OC Bob Gibson fired the next day; snap at the Giants 29 (PFHOF, ESPN
Classic, SI 2018). All TRUE. **Not stated:** that the ball hit Csonka's hip, "on the bounce" vs "out of the air",
third-and-1 vs 2, and that the play created the kneel-down (the victory formation spread, but the QB-kneel rule came
in 1987).
Cards checked in the same pass: cap-23 (Texans: Hoyer 2015, Yates 2011, Savage 2016-17 real; Yates started the first
playoff win, Jan 7, 2012; "Derek Castellano" no NFL player found), cap-24 (2018-19 Raptors: Powell, Boucher, Lin real;
Lin's ring; "Devin Hollister" none found), cap-25 (2015 Broncos: Osweiler 7 starts, Daniels, Hillman real; "Tyrell
Ashford" none found; PFR/BBRef indexes blocked, so web search only), hilo-15 (Chamberlain 23,924 vs Russell 21,620),
rank-15 (Brady 89,214, Brees 80,358, Manning 71,940, Favre 71,838), rank-16 (Olajuwon 3,830, Mutombo 3,289, Kareem
3,189, Eaton 3,064; blocks official from 1973-74), pain-15 (2020 West semis G5-7 105-111, 98-111, 89-104; 2015 3-1
collapse vs Houston), pain-16 (2018-19 Lightning 62 wins, swept 3-4, 1-5, 1-3, 3-7, led G1 3-0; first Presidents'
Trophy winner swept in round one), boxscore-16 (Wilt 55 rebounds, Nov 24, 1960, lost 132-129), boxscore-17 (Van
Brocklin 554, 27/41, Sep 28, 1951, Rams 54-14, still the record): all TRUE. **Reworded:** pain-16 no longer calls 62
wins the record (the 2022-23 Bruins won 65).

## replay-19 The Hail Mary and replay-20 Beast Quake (blind check Dec 18, 2026, separate agent)
R19: Vikings led 14-10 (McClanahan 1-yd run, 5:24 left); ball at midfield, Staubach in the shotgun; 50-yard TD to Drew
Pearson; Wright fell as the ball arrived; no offensive pass interference flag; final 17-14 (Wikipedia 1975-76 playoffs,
ESPN, dallascowboys.com). **Reworded:** "named the Hail Mary" -> "made the Hail Mary famous" (a 1940 AP story used the
phrase and Staubach called a 1963 Navy play a "Hail Mary play"). **Not stated:** the clock (0:32 vs 0:36 at the snap,
~0:24 after the TD; the bug shows "4TH QTR"), the exact catch spot (4 vs 5; we say "near the 5"), "right hip", why
Wright fell, and whether Pearson pushed off (the vote asks). Staubach's quote is paraphrased.
R20: PNSN station KDK, a block from the stadium, recorded the crowd; Seahawks 7-9, the first division champion with a
losing record; Saints defending champs (XLIV); Seattle up 34-30, snap 3:38 Q4, 2nd and 10 at the SEA 33; Lynch 67
yards, TD; stiff-arm on Tracy Porter; final 41-36 (ESPN play-by-play 310108026, PNSN blog, ESPN NFC West blog).
**Not stated:** a broken-tackle count (8 vs 9), and any magnitude for the "quake".
Cards checked in the same pass: cap-26 (2013 Seahawks: Smith, Kearse, Tate real; Smith Super Bowl XLVIII MVP; 43-8;
"Tavion Pruitt" no NFL player found), guess-17 (Shaq: No. 1 pick 1992, six teams, Finals MVP 2000-02, 2006 Heat title,
1-for-22 from three in the regular season and 0 in the playoffs, 28,596 points), pain-17 (2006 AFC title game: 21-3 at
2nd 9:25, 21-6 at the half, 21-21 at 3rd 4:06, 28-28 at 4th 13:34, 34-31 at 4th 3:53, final 34-38; Colts then won
Super Bowl XLI; ESPN play-by-play 270121011): all TRUE.

## Dec 19, 2026 (daily run; separate Opus agent, blind): replay-21 The Tackle, replay-22 The Tuck Rule

R21 (Super Bowl XXXIV): Rams 23-16; final play 1st and goal at the STL 10, 0:06 left after Tennessee's last timeout;
McNair slant to Dyson (lined up right, ~2 yards outside Wycheck); Mike Jones tackled him; time expired; Rams 23-16.
The 16-16 tie (Del Greco 43-yd FG, 2:12) and Warner's 73-yd TD to Bruce (1:54) checked but not used (ESPN play-by-play
0130playbyplay, ESPN recap stlten, Wikipedia). **Corrected:** "one yard short" -> "less than a yard from the goal line"
/ "stopped just short" (spot disputed: ESPN "less than a yard", AP PBP 8 yards to the 2, Deseret ~18 inches); title
"The Tackle" (not "One Yard Short"); counter max 8 (AP PBP); 1999 Rams colors royal blue #002d72 / yellow #ffcd00
(navy and gold came in 2000). One recap says 5 s, most say 6.
R22 (AFC Divisional, Jan 19, 2002): Raiders 13-10; snap at **1:50** (not 1:47), 1st and 10 at the OAK 42; Woodson
blitzed and hit Brady from his right as Brady brought the ball down after a pump; Biekert recovered; ruled a fumble,
booth review (replay official Rex Stewart/Stuart), Walt Coleman ruled it incomplete under the tuck rule; Vinatieri 45
yards in the snow, 13-13 with 0:27 left; 16-13 in OT on a 23-yarder; last game at Foxboro Stadium; rule abolished
Mar 20, 2013 (ESPN play-by-play 220119017, Wikipedia Tuck Rule Game, ESPN 2011 "ten years later"). **Not stated:**
"blind side" (he came from Brady's right), the recovery spot (AP says the Raiders' 48), timeouts left.
Cards checked in the same pass: cap-27 (2007 Giants: Tyree, Boss, Bradshaw real; Helmet Catch, Super Bowl XLII 17-14;
"Darnell Whitcombe" no player found), boxscore-18 (Gretzky 50th goal Dec 30, 1981 vs PHI in game 39, five goals that
night, 92 that season, still the record and the fastest 50; 2025-26 leader MacKinnon 53), hilo-16 (Ruth 714, Aaron
755, Bonds 762): all TRUE.

## Dec 22, 2026 (daily run; separate Opus agent, blind): replay-23 The Ice Bowl, replay-24 The Mile High Miracle

R23 (NFL Championship, Dec 31, 1967): -13°F at kickoff (National Weather Service; Wikipedia's -15 does not match it);
Dallas 17-14; Green Bay's last timeout with 16 seconds left; third down; field goal would have tied; Starr kept it on
a sneak just right of center, between center Ken Bowman and right guard Jerry Kramer, who blocked Dallas left tackle
Jethro Pugh; TD left 13 seconds (Buck's TV call said 14); Packers 21-17, then Super Bowl II (Pro Football Hall of
Fame, NWS Green Bay, Wikipedia). **Corrected:** "a foot from the end zone" -> "inches" (sources say "two-foot line",
"inches", "about a half-yard"; official play is a 1-yard sneak).
R24 (AFC Divisional, Jan 12, 2013): Denver No. 1 seed (13-3); 35-28; 3rd and 3 at the BAL 30, snap at 0:41 (some
outlets 42/44/38), Flacco to Jacoby Jones down the right sideline, 70-yard TD, 35-35 after the PAT with 0:31 left;
double overtime, Tucker 47 yards, 38-35; Baltimore won Super Bowl XLVII (ESPN summary API 330112007, nflverse PBP).
**Disputed, so not said:** the catch spot (ESPN 25 / 20, charting implies ~10; the replay uses ~20) and the air
distance (charted 60 air yards). Denver played two deep safeties; keep any roast on Denver's defense, never on a
named defender.
Cards checked in the same pass: cap-29 (2008 Celtics: Pierce, Powe, House real; "Marcus Breckett" no player found;
Pierce Finals MVP; Banner 17), cap-30 (2015 Royals: Perez, Cain, Davis real; "Tyler Granberry" no MLB player; Perez WS
MVP over the Mets 4-1), boxscore-19 (Kobe 81, Jan 22, 2006 vs TOR, 55 in the 2nd half, down 18 in the 3rd;
**corrected:** now 3rd all-time, Bam Adebayo scored 83 on Mar 10, 2026), hilo-17 (Brady 649, Brees 571), rank-18
(Brodeur 691, Roy 551, Luongo 489, Belfour 484), pain-19 (2013 Game 7: Kadri 4-1 at 5:29 of the 3rd; Horton 9:18,
Lucic 18:38, Bergeron 19:09, Bergeron 6:05 OT; first team to lose a Game 7 after leading by three in the 3rd).

## Dec 23, 2026 (daily run; separate Opus agent, blind): replay-25 The Double Doink, replay-26 The Catch II

R25 (NFC Wild Card, Jan 6, 2019, Soldier Field): PHI 16-15 after Foles to Golden Tate, 2 yards on 4th and goal at 0:56
(two-point run failed); final attempt 4th and 2 at the PHI 25, clock 0:10; Pederson's timeout #3 at 0:10 before the
snap, Parkey's first kick good but didn't count; second kick 43 yards, tipped by Treyvon Hester (the NFL changed it to a
block in a stat correction on Jan 7, 2019), hit the left upright, came down on the crossbar, fell into the end zone; no
good; final 16-15; the Eagles were defending champions (ESPN PBP 401038954, NFL.com, CBS, Pro Football Archives).
Hold at about the PHI 33; right hash is inferred from the previous completion (not verified); the replay says "tipped",
not "blocked", and doesn't claim which side is "left" beyond the play-by-play's "Left Upright".
R26 (NFC Wild Card, Jan 3, 1999, 3Com Park): GB 27-23 after Favre's 15-yard TD to Antonio Freeman with 1:56 left; GB had
eliminated SF in the 1995 and 1996 Divisional rounds and the 1997 NFC Championship; 3rd and 3 at the GB 25, snap at 0:08,
no timeouts; Young stumbled and nearly fell, then threw to Owens (slot right, up the seam, toward the middle in front of
Darren Sharper), caught at the goal line, hit at once by Sharper and Pat Terrell; 25-yard TD with 0:03 left; 30-27 (CBS/AP,
49ers.com x2, Pro Football Archives). **Corrected:** "three seconds left" is after the play (the snap was at 0:08);
"three defenders" (AP, 49ers.com; ESPN says two, Wikipedia five). Green Bay rushed three (broadcast call); the
coverage shell is inferred. Nothing aimed at AI assistants on any page.

## Dec 24, 2026 (daily run; separate Opus agent, blind): replay-27 Fourth and 26
R27 (NFC Divisional, Sun Jan 11, 2004, Lincoln Financial Field): GB 17-14 after Longwell's 21-yard FG at 10:22 of the 4th;
a 16-yard sack (B. Jue) put PHI at its own 26; 4th and 26 at the PHI 26 with 1:12 left (NFL game book: "(1:12) D.McNabb
pass to F.Mitchell ... to GB 46 for 28 yards (M.Anderson)"); marker at the GB 48; Mitchell curled just past the marker
and went down at once; Akers 37-yard FG snapped at 0:10, good, 0:05 left, 17-17; OT: Favre intercepted by Brian Dawkins on
GB's first play; Akers 31-yard FG at 10:18, Eagles 20-17 (NFL game book PDF, Wikipedia, Philadelphia Inquirer).
**Corrected:** the snap was at the PHI 26, not the 25 (Wikipedia's legacy section also says 25); down at the GB 46, not
the 47; "five seconds left" is after the kick. Catch spot is approximate (not in the game book). PFR returned 403.
Nothing aimed at AI assistants on any page.

## Dec 26, 2026 (daily run; separate Opus agent, blind): replay-28 Wide Right, replay-29 Hail Murray
R28 (Super Bowl XXV, Jan 27, 1991, Tampa Stadium): NYG 20-19 after Bahr's 21-yard FG (7:20 left); Norwood's 47-yard try
with 0:08 left (UPI "with eight seconds left"; Wikipedia; ESPN Classic's "four seconds" is most likely the clock after),
right hash (Yahoo Sports, Wikipedia), holder Frank Reich, snapper Adam Lingner; had the distance (UPI quoting Norwood),
wide right, 20-19 final (UPI, ESPN/Garber); first of four straight Super Bowl losses (Wikipedia; XXVI-XXVIII).
Line of scrimmage: UPI/ESPN Classic say the drive reached the 29, the 47-yard distance and Wikipedia ("right hash of the
37") imply the 30: rendered at the 30, hold at the 37. Clock after the miss disputed (0:04 then a kneel vs "as time
expired"): not said, the bug goes to FINAL. Distance wide ("about a foot" / "less than a yard") uncited: drawn just
outside the right upright. PFR and footballdb 403; Buffalo News behind a paid bot gateway (not used).
R29 (Nov 15, 2020, State Farm Stadium): NFL game book: "1-10-BUF 43 (:11) (Shotgun) K.Murray pass deep left to
D.Hopkins for 43 yards, TOUCHDOWN"; BUF 30-26 after Allen to Diggs, 21 yards, at 0:34; Murray rolled left (AP; ESPN
"designed for Murray to roll left"), threw just before the sideline; three defenders (White, Hyde, Poyer: AP, ESPN,
NFL.com "a trio of DBs"); far left side of the end zone (ESPN). **Corrected:** 0:02 left after the play (game book,
AP, ESPN), not 0:01; no extra point: the two-point try was a kneel and failed, the touchdown made it 32-30; "on the run"
-> "toward the end zone" (AP: he squared up). Right hash inferred from the prior play going out of bounds right;
Murray's release spot approximate. Nothing aimed at AI assistants on any page.

## Dec 28, 2026 (daily run; separate Opus agent, blind): replay-30 Miracle at the New Meadowlands
ESPN play-by-play (gameId 301219019): 31-10 after Manning to Boss (snap 8:23, kickoff 8:17; AP/6abc "With 8:17 left in
the fourth quarter, they trailed 31-10"); Vick to Celek 65 yards (snap 7:43); onside kick recovered by PHI (R. Cooper,
7:28); Vick 4-yard run (5:32); Vick to Maclin 13 yards (1:24): 28 unanswered points. Final punt: "4th & 17 at NYG 29",
snap 0:14 after a Giants timeout; "M.Dodge punts 36 yards to PHI 35 ... D.Jackson MUFFS catch, and recovers at PHI 35";
"D.Jackson for 65 yards, TOUCHDOWN"; Akers kicked the extra point (rules then); 38-31 final. Path: up the middle, then
to his right (Inquirer; AP), then parallel to the goal line around the 1-3 (Eagles.com, AP) into the far corner
(approximate). **Corrected:** "eight minutes" -> "just over eight minutes" (8:17); the clock hit 0:00 before he reached
the goal line (Inquirer: "as he crossed the 20"), so line 5 says the clock hits zero, then he runs along the goal line;
snap at the NYG 29 (not 30). Many outlets say 13 seconds; the play-by-play says 0:14 (used). "First game-winning punt
return as time expired" (Elias "believes") left out of the narration. Wikipedia lists comeback scores at the next
kickoff's clock (a common error). nfl.com's "MetLife Stadium" is the later name. PFR 403. Nothing aimed at AI assistants.
Voice: "DeSean" was heard as "Deshaun" by the strict check, so line 3 says "Jackson" (the hook names DeSean Jackson).

## Jan 1, 2027 (daily run; separate Opus agent, blind): replay-34 The Toe-Tap, replay-35 The Sea of Hands
R34 (Super Bowl XLIII, Feb 1, 2009, Raymond James Stadium): NFL gamebook: "2-10-ARZ 36 (2:47) (Shotgun) K.Warner pass short
middle to L.Fitzgerald for 64 yards, TOUCHDOWN" (PIT ball at 2:37; ARI 23-20); "1-6-ARZ 6 (:48) (Shotgun) B.Roethlisberger
pass incomplete short left to S.Holmes"; "2-6-ARZ 6 (:42) (Shotgun) B.Roethlisberger pass short right to S.Holmes for 6
yards, TOUCHDOWN"; "The Replay Assistant challenged the pass completion ruling, and the play was Upheld" (a booth review,
not a coach's challenge); ARI ball at 0:35; Reed's PAT, 27-23. AP: "toward the right corner, over the hands of not one, not
two, but three Arizona defenders" (Ralph Brown, Aaron Francisco, Dominique Rodgers-Cromartie: Yahoo, ESPN); "his toes barely
scraping the grass"; Holmes MVP; Pittsburgh's sixth title. Roethlisberger drifted a little to his right (Starks via ESPN).
**Unverified, not said:** the hash (right hash inferred from the previous play) and Holmes's split (drawn wide right).
R35 (AFC Divisional, Sat Dec 21, 1974, Oakland-Alameda County Coliseum): MIA two-time defending champion (SI, CBS); 26-21
after Benny Malone's 23-yard run with 2:08 left (Raiders.com; box score ultimate70s); 1st-and-goal at the MIA 8 after a
6-yard Davis run (Raiders.com 50th, CBS); Den Herder "grabbed ahold of his legs" (Raiders.com 50th; SI); Davis caught it
"surrounded by three Miami defenders" (Babb and Kolen named; third not named), left-center front of the end zone
(Raiders.com x2; one SI piece says right corner); "Clarence Davis 8 pass from Ken Stabler (George Blanda kick)", 28-26 (box
scores); Villapiano intercepted Griese on Miami's second play after. **Disputed, not said:** the clock after the TD (:26
Raiders.com 50th/CBS/SI, :25 ultimate70s/SI, :24 older Raiders.com/Wikipedia), so the bug reads "4TH QTR" and the narration
says "under a minute"; snap at 0:35 (Raiders.com only); which way Stabler scrambled (drawn slightly left, approximate);
the third defender's name. Hash unverified (middle). Nothing aimed at AI assistants on any page opened (a search summary
claimed a Wikiwand page had some; it returned 403 and was not used).
