# Coach Mentorship PDF edit — in progress

Source: Drive file `Muscle-Intelligence-Coach-Mentorship.pdf` (copy in `source.pdf`).
Method: each edited page gets an HTML overlay (rendered with Playwright, fonts from Google Fonts) that patches over the original region; `tools/merge.py` stamps overlays onto `source.pdf`.

Done: pages 1–4 (`work-in-progress.pdf`).
Open: page 2 "Mentorship" section — waiting on full text (draft heading: "Ask the Secret of the Most Successful Men and Coaches in the World...Mentorship!"; body cut off at "You can spend the next 25 years figuring it out,").
Next: page 5 onward.

Rebuild:
    python3 pages/p03.py new 318pt pages/p03.html; python3 pages/p04.py new pages/p04.html
    python3 tools/fill.py pages/p02.tpl.html pages/p02.html pages/p02.json
    for p in p01 p02 p03 p04; do node tools/overlay.js pages/$p.html pages/$p.pdf; done
    python3 tools/merge.py source.pdf work-in-progress.pdf 1=pages/p01.pdf 2=pages/p02.pdf 3=pages/p03.pdf 4=pages/p04.pdf
