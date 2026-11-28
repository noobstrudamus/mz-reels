# Hook bank: the first 2 seconds

Our first reels lost 87–93% of viewers before second 3 (reels_skip_rate), with 1.5–2.4 s average watch time.
The opening is now the main thing we test. `ops/strategy.py plan` picks a **hook** (what we say) and an
**opener** (how the first second is staged). This file is how the writer turns those two picks into the
first frame and the first voice line.

## Rules for every opening (all hook styles)

1. **Mute test.** Frame 0 must make sense with no sound. It needs a readable headline, kicker or stamp
   word, at most 7 words. Most people scroll Reels muted.
2. **First spoken line has at most 7 words.** It has to be finished before the viewer decides to scroll
   (about 1.5 s). The detail goes in line 2.
3. **Use the buyer's nouns.** Write *ASIN, listing, container, broker, lab report, certificate, CPC, GCC,
   Seller Central notice, launch date*. Never write *compliance solutions* or *regulatory journey*.
4. **Open a loop.** Name a problem or a wrong belief, then hold back the fix until scene 3 or 4.
5. **Truth rules still apply to the hook.**
   - No invented numbers, clients or results.
   - No "Amazon will approve".
   - No Amazon, CPSC or UL logos, and no screens that look like Amazon.
   - The scenario has to be framed as "say a seller…" somewhere in scene 1 (VO or on-screen note). The
     punch comes first and the framing second: **the first spoken words are never "Say a seller"**.
     hookscore.py rates every "Say a seller…" opener WEAK (30/100), because the framing pushes the
     claim out of the first two seconds. Put the framing in the scene 1 note or VO sentence 2.
   - Never offer a "free test report". We are not a lab.
6. **The hook headline does not repeat the caption's first line.** The caption rewords it.

## Openers (engine `meta.opener`)

| opener | first second | the writer supplies |
|---|---|---|
| `classic` | headline on frame 0, stamp lands at 0.9 s | retired from rotation 2026-10-24 (87–93% skip); engine default for old reels |
| `slam` | headline on frame 0, stamp lands at 0.15 s with a punch | a stamp word that is the verdict: `BLOCKED`, `ON HOLD`, `MYTH`, `WRONG`, `CHECK`, `MISSING` (≤ 8 chars) |
| `kicker` | 2–4 huge words fill the screen for 1 s, then scene 1 | `meta.kicker` ≤ 22 chars; the first VO words say the same words; scene 1 dur ≥ 3 s |

## Hook styles × pillars: starting lines

These are templates, not scripts. Rotate them, never reuse the exact same line within 14 days, and back
any rule they mention with a verified quote.

### `callout`: name the viewer in the first three words
| pillar | kicker / headline | first VO line |
|---|---|---|
| blocked | "Amazon seller?" | "Amazon seller with a blocked listing?" |
| finder | "Importing kids' toys?" | "Importing toys into the US?" |
| gap | "Private-label brand?" | "Private-label brand? Check this field." |
| deadline | "Selling kids' products?" | "Selling kids' products? This changed." (only with a verified date) |
| myth | "Got a lab report?" | "Got a passing lab report? Wait." |
| cost | "Container on hold?" | "Container on hold at the port?" |

### `consequence`: the end state first, then rewind
| pillar | kicker / stamp | first VO line, then line 2 |
|---|---|---|
| blocked | stamp `BLOCKED` | "Listing blocked. Lab report sent twice." → "Say a seller…" |
| gap | stamp `MISSING` | "One missing line. Whole shipment held." → name the field |
| cost | stamp `ON HOLD` | "Container's on hold. Launch date isn't." |
| myth | stamp `WRONG` | "Passed the test. Still rejected." |

### `question`: a yes/no question the buyer answers "yes" to
- "Did Seller Support send the same template twice?"
- "Does your certificate name the factory as certifier?" (only on a certifier-gap reel, 16 CFR 1110.7)
- "Is your kids' product on a GCC?" (CPC/GCC never mixed)

### `pain_quote`: the buyer's own words (playbook quotes), reworded
- "'We sent the lab report. Twice.'"
- "'The broker wants certificate data we don't have.'"
- "'The factory says it's certified.'"
These work best with the `kicker` opener: the quote is the kicker.

### `myth`: name the belief, flip it
- Kicker "Test report = certificate?" → stamp `MYTH`.
- "Made overseas, so the factory certifies it?" → stamp `WRONG` (importer certifies, 1110.7(a)).

### `cost`: the cost of waiting (no invented numbers)
- "Every day on hold costs something. Here's the fix." Use only prices and dates from the site or a
  verified source. Never a made-up dollar figure.

## Lines that are not allowed
- "You won't believe…", "Nobody talks about this", "99% of sellers…" (invented number), or any line that
  promises approval.
- Questions answered "no" by most viewers ("Do you love compliance?").
- An opening that names M&Z before the problem. The brand is already in the header.

## Feedback loop
- `ops/metrics.py` collects `skip_rate` and `avg_watch_time_ms` per reel every morning. Since 2026-10-24
  `ops/strategy.py` scores skip rate (20% of the proxy), so openers that keep viewers past the first
  seconds win the opener and hook factors.
- Daily run, step 1: read the last 7 days in `python3 ops/strategy.py status`. If the latest scored reel
  had skip_rate > 80%, write one line in today's DELIVERABLE.md saying what today's opening does
  differently, still inside the plan's arms.
- Sunday report: list skip rate and average watch time per reel next to its hook and opener. Retire a
  bank line after 2 reels above 85% skip.

## What our data says (2026-10-29, 14 reels with ≥ 15 views) — Mert: 2 reels/day, cut skip rate

| skip | reel | first words |
|---|---|---|
| 51.8% | 20261029_myth_02 | "Stop paying for the same test twice." |
| 72.2% | 20261028_deadline_09 | "Water bead toys? …" |
| 76.1% | 20261028_finder_07 | "Coin battery inside? …" |
| 77.8% | 20261024_finder | 120-volt kids' toy |
| 92–98% | gap_08, deadline_02, cost_05, blocked_06 | certificate language, eFiling data, CBP 24 h, retailer |

Rules that follow from it (writer, every reel, inside the plan's arms):
1. **The first two spoken words name a physical product or the viewer's money/test** (water beads, coin
   battery, crib, rattle, "same test twice"). Paperwork-only openings (certificate fields, data elements, dates,
   agencies) skipped at 92–98%; keep that material for scenes 2–4.
2. **Topic choice: product-specific rules first** (a product family the viewer sells), certificate mechanics
   second. With 2 reels a day, pick the two topics most likely to stop a seller of that product.
3. Kicker frame 0 = the product name + "?" (kicker 82% avg skip vs slam 92%, small sample; the strategy keeps
   testing both).
4. Realistic target: skip rate under 60% (best so far 51.8%). 0% is not reachable on Reels; a viewer who scrolls
   past in 1 s still counts.

## Scoring with the instagram-agent pack (installed 2026-10-27, `.claude/skills/ig-*`)

The pack ([Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill),
MIT) adds 26 hook formulas (`.claude/skills/ig-reel/hooks.json`) and local scoring tools. Our TRUTH RULES and
CTA sets override the pack wherever they disagree. One difference: the pack ends at "the user posts it"; our
routine publishes automatically behind the hard gates in CLAUDE.md.

**Hook arm → formulas to draft from** (write 3 candidates from different formulas, then score):

| plan.hook | formulas (hooks.json id) | M&Z-safe example (score) |
|---|---|---|
| pain_quote | #12 The Objection, #16 Verbatim Question | "\"We sent the lab report twice.\" Here's the line that was missing." (49.8, add stakes) |
| question | #10 If This Then Watch, #16 Verbatim Question | "Kids' product on a general certificate? That's the wrong form." (51.0) |
| myth | #2 Negative Command, #20 Permission, #22 Contrarian Flip | "Stop sending Seller Support the lab report. Send the certificate." (81.8) / "You usually don't need another lab test. You need the right certificate." (76.4) |
| cost | #19 The Deadline (real dates only), #7 Wrong Way Right Way | "Lab report passed. Certificate failed." (56.0) |
| callout | #14 The Callout | "Amazon sellers importing kids' products: check line three of your certificate." (46.8, add stakes) |
| consequence | #13 Before And After, #21 Mid-Sentence Start | "...and that's when the broker asked for the certificate." |
| (any) | #17 Head To Head | "Lab report versus certificate. Only one of them gets you unblocked." (85.6) |

**Off limits for us until real, publishable proof exists** (config/voice.md): #1 Cost Confession, #5 Time
Collapse, #6 The Receipt, #15 The Flop Record, #25 Someone Else's Result. #23 The Statistic only with a
number quoted from cpsc.gov / ecfr.gov / fcc.gov.

**Measured on our first four reels** (2026-10-27): every "Say a seller…" opener 30.0 WEAK; "The factory says
it's certified. The PDF doesn't say what you think." 60.8 OK. Skip rates were 87–93%.

**Required tool runs per reel** (record the numbers in DELIVERABLE.md):
- `python3 .claude/skills/ig-reel/hookscore.py hooks.txt`: 3 candidates. **The chosen first VO line must
  score ≥ 50**, or rewrite. Prefer the top one unless it breaks a truth rule.
- `python3 .claude/skills/ig-reel/beats.py engine/vo.txt --target <seconds> --wpm 165`: fix the hook >3 s
  flag and the "no loop" flag (the last line echoes one word from line 1, e.g. "certificate").
- `python3 .claude/skills/ig-human/humanize.py caption.txt -o clean.txt --report`, then `detect.py`: the
  caption and VO should reach PASS (≥ 70). Rewrite flagged structures by hand. Never change a quoted rule.
- `python3 .claude/skills/ig-caption/caption.py caption.txt --keywords "<2 search phrases>"`: no FAIL. Put
  the phrases a seller would type (e.g. "children's product certificate", "Amazon CPC") into the caption body
  as plain words. Line 1 should hold one concrete name or number (a rule number counts).

## Best reel so far (2026-11-04 snapshot) — Mert: "keep going like this, tell it more as a story"

| skip | avg watch | views | reel | first words |
|---|---|---|---|---|
| 33.9% | 6.8 s | 113 | 20261103_finder_01 | "Adult dresser? Part twelve sixty-one still applies." (myth / kicker / dossier + presenter) |
| 100% | 1.4 s | 12 | 20261103_gap_02 | "Toy passed? CPC needs seven lab details." (question / slam) |

What the winner did, and what every reel copies from now on (inside the plan's arms):
1. **An everyday product most sellers think is "outside" the rules** (adult dresser), then the flip. Broad products
   (home, furniture, garage, kitchen, outdoor) reach more people than certificate-field topics.
2. **Tell it as a short story, not a list.** Scenes 1–4 follow one fictional seller and one fictional SKU:
   - S1 setup + hook: the product and the belief ("Say a seller imports dressers for adult bedrooms").
   - S2 the turn: what the rule actually says (the verified quote, with the date if it changed).
   - S3 the stakes: who or what the rule protects / what goes wrong in the file. Only sourced facts, no invented
     losses, fines or numbers.
   - S4 the fix: the seller's file check (checklist), ending on the open item.
   - S5 CTA.
   VO uses story verbs ("she lists it", "then the notice comes", "here's the catch"), present tense, one seller from
   start to end. Still framed as "Say a seller…" (scene 1 note or VO line 2), still fictional SKUs, still no
   promises. The presenter is never named and never speaks as an M&Z expert.
3. Keep the kicker frame short (product + "?"), and keep the length rule; the winner was 20 s.

## Research 2026-11-28 (ScrapeCreators, research/social_20261128/REPORT.md) — new arm `listicle`
What gets 60k–330k views next to our audience (importers, China sourcing, Amazon sellers), first lines from transcripts:
- "Before you send the money to Chinese suppliers, these four critical points you must know. Save the video first." (331k, TikTok)
- "Stop buying from China until you know these five shipping terms." (192k, IG; CTA "comment sourcing")
- "Importing from China? Avoid these 3 costly mistakes." (230k, TikTok)
- "Major problem for Amazon sellers who source products from <named supplier>…" (72k, TikTok; named news)
Pattern: warning + a number in the first 5 words, a numbered list, each item one beat on screen, "save this".
Our truth-safe versions (hookscore 2026-11-28): "Before your next container ships, check 3 lines." 81 ·
"Save this before your next shipment from China." 81 · "Before you pay the factory, ask for these 3 things." 81 ·
"Your factory's certificate? Check these 3 things first." 65. The 3 items must each be a verified eCFR line
(e.g. 1110.11(a)(1) product ID, (a)(2) each rule listed, (a)(6) test date/place/lab; 1110.7(a) importer issues).
Test: the arm is in config/arms.json; the learner gives it the prior of an average reel, so it is tried early
(2026-11-29 plan picked it). Compare skip rate and avg watch time against the other hooks in the Sunday report.
