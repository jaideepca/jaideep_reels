# Weekly Reel playbook (for the Monday scheduled run)

Goal: one Reel per week for @jaideep.ca, made and posted without a human. Niche: India GST, income tax, TDS, MCA/ROC, RBI, for SMEs and professionals.
Brand rules: closing line is only "Consultancy Before Compliance". Restrained professional look (emerald and gold, already in the engine). No internal notes on screen. Every dated or rule-based slide carries "Verify before filing." Phone 99842 89289 is allowed on the last scene.

## 0. Before anything
1. Today's real date: run `date`. Use IST. Never build deadline content from memory of the date.
2. If the file `PAUSE` exists in this repo, stop: do not post. Write the draft to `drafts/` and finish.
3. Clone this repo (`git clone https://github.com/jaideepca/jaideep_reels`), `cp engine/fonts/*.ttf ~/.fonts && fc-cache -f`. Needs `pip install cairocffi pillow --break-system-packages` and ffmpeg.

## 1. Learn from the account (Windsor, connector `instagram`, account 17841401224582676)
Pull the last 28 days of Reels and carousels (media_product_type, timestamp, caption, views, reach, shares, saves, skip rate, watch time). Shares and saves matter most. Note which topic and hook style worked. Reuse what works; avoid #viral-style trend content (it performed worst).

## 2. Pick one topic
Search the web (standard mode first) for India news from the past 7 days: CBIC/GST, CBDT/income tax, TDS, MCA, RBI. Pick the one with the nearest deadline or the biggest effect on small businesses. Check `posted.json` and `episodes/` so the topic is not a repeat within 6 weeks (a deadline reminder may repeat once).

## 3. Fact gate (hard rule)
Every number, date, section, rate and limit on screen or in the caption needs either the official source (cbic.gov.in, incometaxindia.gov.in, mca.gov.in, rbi.org.in, gst.gov.in) or two independent reliable sources that agree.
- If any item fails, remove that item from the video. If the topic cannot stand without it, do NOT post: save the script to `drafts/<date>_<slug>.md` with the unconfirmed items listed, commit, and send the user a push notification and a short summary. Posting nothing is the correct outcome.
- Say "as notified" for rules, and keep "Verify before filing." on every dated scene.

## 4. Script
30 to 50 seconds, 5 to 8 scenes, vertical 1080x1920. Hook in the first 2 seconds (a question or a number). One idea per scene, short sentences, plain words. Last scene: a comment keyword (a short caps word) plus "Consultancy Before Compliance". Caption: 6 to 9 short lines, keyword-rich first line, save/send prompt, comment keyword, "Consultancy Before Compliance", "Verify before filing.", then 3 to 5 hashtags.

## 5. Build the episode
Copy `episodes/2026-12-25_gstr9.py` to `episodes/<YYYY-MM-DD>_<slug>.py` and rewrite the scenes. Rules that avoid overflow:
- Content width is 840 px (x from 90 to 930). Headline words go through `words(...)` at size 84 to 112; max about 14 characters per line at 112, 18 at 84.
- Use the existing helpers: `kicker`, `words`, `row`, `tag`, `rr`, `txt`, `check`, `foot`. Scene functions are `S1(c,t,d)` etc. with `t` seconds into the scene. Animate with `eo(seg(t,start,dur))` and `eb(...)`.
- Dark scenes (set `DARKS`) for the first, a middle one and the last; light for the rest.
- Set `D` (seconds per scene) and `SC` (the list of scene functions). Keep total between 30 and 55 s.
Run `python3 engine/make_reel.py episodes/<file>.py --preview` and READ `preview.jpg`. Fix any clipped or overlapping text, then render once:
`python3 engine/make_reel.py episodes/<file>.py reels/<YYYY-MM-DD>-<slug>.mp4` (about 35 s of work).
Check with ffprobe: 1080x1920, h264 + aac, under 90 s.

## 6. Publish
1. `git add reels/ episodes/ && git commit && git push origin main`.
2. Video link: `https://raw.githubusercontent.com/jaideepca/jaideep_reels/main/reels/<file>.mp4` (check it returns HTTP 200).
3. Windsor `execute_action`, connector `instagram`, action `create_video_post`, account 17841401224582676, params `video_url` and `caption`. It publishes immediately. Do not set is_ai_generated unless Windsor requires it.
4. Confirm success from the action result or `get_action_history`. If Instagram rejects the link or the call fails: do NOT retry more than once; send the finished mp4 to the user with SendUserFile and a push notification saying it needs a manual upload.
5. Append `{date, topic, file, caption, status, permalink}` to `posted.json`, commit and push.

## 7. Finish
Send a push notification with one line: what was posted and the link, or why nothing was posted. Add 2 spare Reel ideas to `drafts/` for next week.

## 8. Growth strategy rules (added 25 Dec 2026, from the growth plan)
Full plan: "Instagram growth plan for @jaideep.ca, Jan to Mar 2027" (Claude doc owned by the account owner). Rules the weekly run must follow:
- Audience: Indian business owners and professionals aged 25 to 54 who need GST, tax audit, ROC, NGO/trust and notice help. Never use trend or #viral hashtags (they performed worst and attract the wrong audience).
- Pillars and share: deadline alerts 25%, plain-English explainers 25%, notices and penalties 15%, GeM and MSME selling 10%, NGO/trust/company set-up 10%, proof and people 10%, CA plus AI 5%. Pick the topic that fits the week's nearest real deadline.
- Reel: hook in the first 2 seconds (rupee figure, date or question), 30 to 45 s, one idea, captions on, text large. Keep first-3-second skip rate under 55%.
- Caption: first line states the topic in plain words (e.g. "GSTR-9 due date and late fee"). 3 to 5 topic hashtags. One comment keyword per post: GST (monthly checklist), AUDIT (tax audit self-check), GEM (GeM checklist), NGO (12A, 80G, FCRA checklist), NOTICE (free 15-minute notice review). End with "Consultancy Before Compliance" and "Verify before filing."
- Post time: Monday 9 to 11 am IST unless the Monday run is later; prefer morning slots.
- Law: the Income-tax Act 2025 replaced the 1961 Act from 1 April 2026 (tax year 2026-27 onward). FY 2025-26 income and AY 2026-27 returns remain under the 1961 Act. Always name the correct Act and section for the period the post covers, and verify section numbers against incometaxindia.gov.in.
- Do not invent client stories or testimonials. Proof content only from material the owner supplied.
- Posting authority is still ONE Reel per week unless the owner approves more.
