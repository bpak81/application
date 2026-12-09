# BRIEF: weekly-checkin

**Self-authored under explicit creative delegation.** The user said: "Use your
judgment and write the brief yourself." There is no interview. Every answer
below is a decision I made and is labeled as one. The only user evidence is
the repository the page is built from.

## Evidence vs assumption

| Source | What it establishes |
|---|---|
| `README.md` (repo) | A coaching practice runs a weekly client check-in. One live Google Sheet per client, one column per week (Monday dates), a coach dashboard of Latest / Change vs last wk / Trend. The coach reads answers the moment they are entered. |
| `generate_checkin_csv.py`, `checkin-template.csv` | The exact metrics: mobility sessions, strength sessions, working sets, mood before/after training, body weight, waist, cardio sessions/type/length, resting HR, HR recovery, free-text notes. 26 weeks. |
| Assumed | The site is a landing page for that coaching practice, and the check-in is its proof of method. |
| Assumed | No brand kit, logo, photography, footage, testimonials, pricing or client results were supplied. None are invented. |
| Assumed | No kie.ai key and no spend: zero generated imagery. |

## The eight topics (authored decisions)

1. **Vibe:** measured, plain, patient, exact. References: a hand-ruled training
   log, a ship's logbook, the first page of a lab notebook.
2. **Journey:** the sheet already open on a sample client's first week; the
   weeks arrive and the numbers bounce; the coach's notes read the noise; what
   the sheet actually watches; weeks seven to twelve land and the numbers turn
   into lines; the empty column at the end is yours.
3. **Energy:** quiet open, mild unease, calm clarity, steady breadth, a held
   silence, then the one loud moment, then a quiet close.
4. **Feeling and the one moment:** see the feeling curve and peak below.
5. **The thing no other site does:** the visitor scrolls through a stranger's
   twelve Mondays inside the real check-in sheet, and the empty column that sat
   at the end of the sheet the whole way down becomes the visitor's own input.
6. **Range:** dense (information-forward, small type, tabular) with editorial
   restraint. Not premium-minimal.
7. **One world or scenes:** distinct states of one working surface. Not a
   worldflight.
8. **Assets:** none. The working surface is the imagery. Two self-hosted
   faces (Archivo, Geist; both OFL).

## Step 1 decisions

- **What it is:** weekly check-in coaching. One sheet, one column every Monday,
  read by the coach the same day.
- **Belief by the end:** progress you write down every Monday is progress you
  can see, and keep.
- **One action, one label:** `Start week one`. It is a real outcome: the visitor
  fills in their first column and downloads their own check-in sheet in the
  exact format of the practice's template (imports into Google Sheets).
- **Art direction:** the working surface. Deep forest ground, bone ink, one
  amber accent. No photography.

## Journey

```
1  Recognition   a check-in sheet, already open, one Monday filled in
2  Doubt         weeks two to six arrive and the scale goes up and down
3  Clarity       the coach's notes say what actually moved
4  Breadth       every question the sheet asks, and why it asks it
5  Payoff        weeks seven to twelve land; the numbers become lines
6  Commitment    the empty column at the end is yours
```

## Feeling curve (written before the acts)

```
1  Curiosity   a live sheet in a state, and an empty column labelled You at its edge
2  Doubt       columns commit under the scroll; weight 204.6, 205.8, 204.1: noise
3  Clarity     a short log of the coach's notes, one sentence per week, calm
4  Breadth     the questions travel sideways, each with its reason and its line so far
5  Awe (peak)  a held silence, then six Mondays land and every row turns into a line
6  Resolve     the You column takes the cursor; one Monday; a sheet in your hand
```

Adjacent acts never share a feeling.

## The peak

> "I scrolled through twelve weeks of somebody's Mondays and then all the
> numbers turned into lines, and every one of them was going somewhere."

Lives in act 5 (Trends). Largest span on the page. Preceded by authored
silence.

## Authored silence

Act 5, progress 0 to ~0.14: the sheet holds at week six, dimmed, with only the
status line changing to "Weeks 7 to 12". This is deliberate and is published
through `data-sc-verify-state` so the harness can tell it from dead scroll.

## Tell-someone sentence

> It's the site where you watch a stranger's twelve Mondays fill in a
> spreadsheet, the numbers turn into lines, and then the empty column at the
> end turns out to be yours.

## Honesty constraints

- The sample client is fictional. Every screen that shows its numbers carries
  "Sample client. Illustrative numbers, not a real result." No counters on
  real-world claims, no testimonials, no prices.
- The sheet's Latest / Change / Trend columns are computed in the page from
  the sample data arrays, using the same logic as the template's formulas.
- The coaching inquiry, booking and the coach's identity are not configured.
  The close produces a real downloadable sheet, nothing more is claimed.

## Feel check (after build)

| Act | Intended | Felt (cold scroll) |
|---|---|---|
| Sheet | Curiosity, then doubt | Curiosity, doubt |
| Notes | Clarity | Clarity |
| Questions | Breadth | Breadth (quiet) |
| Trends | Silence, then awe | Held breath, then satisfaction |
| Your week | Resolve | Resolve |

Diff: the peak lands as satisfaction rather than awe. The trend lines live
inside ~34px rows, so their amplitude is modest on desktop. Raised line height
and stroke once; further lift would mean a dedicated trend layout at the peak.

## Verification record

- Desktop 1440x900, phone 390x844, compact 360x640, reduced motion: no dead
  scroll, all cues clear 4.5:1, zero console errors, zero failed requests.
- Rail overflow measured: 1048px at 1440 wide; last panel fully visible at act end.
- Form: focus lands in the first field from the bar CTA; non-numeric input is
  refused with a message and focus; the downloaded CSV diffs against the repo
  template only in the date seed and the visitor's answers.
- Not verified: a real phone (iOS Safari), screen readers, Google Sheets import
  of the downloaded file (format matches the template that already imports).
