# Daily posting playbook (Reels, carousels and single posts). Sections 1 to 8 describe the Reel build; section 9 (daily plan), 10 (verification) and 11 (ICAI rules) override anything earlier.

If anything in an earlier section conflicts with sections 9 to 11, sections 9 to 11 win.

Goal: one item a day (Reel, carousel or single post by weekday) for @jaideep.ca, made and posted without a human. Niche: India GST, income tax, TDS, MCA/ROC, RBI, for SMEs and professionals.
Brand rules: closing line is only "Consultancy Before Compliance". Restrained professional look (emerald and gold, already in the engine). No internal notes on screen. Every dated or rule-based slide carries "Verify before filing." No phone number or email on any slide or scene (see section 11).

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
30 to 50 seconds, 5 to 8 scenes, vertical 1080x1920. Hook in the first 2 seconds (a question or a number). One idea per scene, short sentences, plain words. Last scene: "Save this" or "Send this to someone who files", plus "Consultancy Before Compliance" (NO comment keyword, NO phone). Caption: 6 to 9 short lines, topic-rich first line, save/send prompt, "Consultancy Before Compliance", "Verify before filing.", then 3 to 5 hashtags. Never put drafting notes, alternative versions or comments to the owner in a caption or on a slide.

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
- Pillars and share: SUPERSEDED by section 12 (topic scope, owner decision 25 Dec 2026).
- Reel: hook in the first 2 seconds (rupee figure, date or question), 30 to 45 s, one idea, captions on, text large. Keep first-3-second skip rate under 55%.
- Caption: first line states the topic in plain words (e.g. "GSTR-9 due date and late fee"). 3 to 5 topic hashtags. Call to action: only "Save this" or "Send this to someone who files". No phone number, no "call us", no "DM us", no offers. See section 11 (ICAI advertisement rules). Do NOT ask people to comment a keyword. End with "Consultancy Before Compliance" and, on dated posts, "Verify before filing."
- Post time: the daily run starts at 11:11 am IST (owner's choice); do not change it.
- Law: the Income-tax Act 2025 replaced the 1961 Act from 1 April 2026 (tax year 2026-27 onward). FY 2025-26 income and AY 2026-27 returns remain under the 1961 Act. Always name the correct Act and section for the period the post covers, and verify section numbers against incometaxindia.gov.in.
- Do not invent client stories or testimonials. Proof content only from material the owner supplied.
- Posting authority: see section 9 (one post per daily run, owner-approved on 25 Dec 2026).

## 9. Daily plan (owner-approved 25 Dec 2026, 5:08 pm IST)
One scheduled run per day at 11:11 IST publishes exactly ONE item, chosen by weekday (IST date from `date`):
- Mon, Wed, Fri: Reel (sections 1 to 7 above, `create_video_post`).
- Tue, Sat: carousel, 5 to 8 slides (`create_carousel_post`).
- Thu, Sun: single static post (`create_image_post`), e.g. "date of the week", one rule, one rate, one limit.
Topic choice: the topics and mix in section 12 (seven main topics plus three low-rate secondary topics; GeM removed). Pick by the LATEST first: (1) a statutory deadline falling in the next 14 days, (2) a new notification, circular, rate or rule from the past 7 days, (3) otherwise an evergreen explainer. Never repeat a topic within 6 weeks (check posted.json). Never post about dates already past.
Carousel and static posts:
1. Write a JSON spec in `posts/<YYYY-MM-DD>_<slug>.json` (format in the docstring of `engine/make_post.py`; copy `posts/2026-12-25_gstr9-sample.json`). Carousel: cover, 2 to 5 content slides (points, table, stat), close. The close slide carries the CTA line. Put the full caption in `caption`.
2. `python3 engine/make_post.py posts/<spec>.json --preview`, read `preview_post.jpg`, fix anything cramped. The renderer exits with OVERFLOW if text does not fit: shorten the text, never lower the font by hand.
3. `python3 engine/make_post.py posts/<spec>.json posts/<YYYY-MM-DD>_<slug>/` writes slide-1.jpg ... Commit and push the folder.
4. Wait until `curl -sI https://raw.githubusercontent.com/jaideepca/jaideep_reels/main/posts/<folder>/slide-1.jpg` returns 200, then post with Windsor connector `instagram`: `create_carousel_post` (`image_urls` in order, `caption`) or `create_image_post` (`image_url`, `caption`, `alt_text`). Retry at most once. If it fails, send the slide files to the owner (SendUserFile) and push-notify.
5. Fact gate and "Verify before filing." rules are identical to Reels. Log the result in `posted.json` (date, type, topic, permalink from Windsor).
Safety: PAUSE file stops everything. One post per run, nothing else (no comments, DMs, stories, deletions or edits).

## 10. Verification protocol (owner instruction 25 Dec 2026: everything must be thoroughly checked against sources)
Nothing is published on memory. For EVERY Reel, carousel and static post:
1. **Claim list.** Before designing, list every claim that will appear on screen or in the caption: each date, amount, rate, limit, threshold, section or rule number, form name, notification or circular number, and every "who must" statement.
2. **Primary source for each claim.** Open the official page or PDF with WebFetch (cbic.gov.in, gst.gov.in, incometaxindia.gov.in, mca.gov.in, rbi.org.in, egazette.gov.in, pib.gov.in, ICAI for professional rules). Search results and news snippets are leads, not proof. If the official page cannot be opened, use two independent reliable publishers that agree (a CA-institute or Big-4 note plus a mainstream business paper), and mark the claim "secondary" in the log.
3. **Source log.** Write `sources/<YYYY-MM-DD>_<slug>.md`: one row per claim with the exact wording shown, the source URL, the page's own date, a short quote that supports it, and the status (official or secondary). Commit it with the post. A claim with no quote does not go on a slide.
4. **Freshness.** Check for amendments, extensions and corrigenda after the source date (search "<topic> extended", "<topic> notification" for the past 30 days). Deadlines are always re-checked on the day of posting against the official portal's latest notice. Income-tax content names the correct Act for the period (Income-tax Act 2025 from 1 Apr 2026, 1961 Act for FY 2025-26 income) and the section numbers are checked for that Act.
5. **Independent check.** After the draft is final, start a separate verifier (a sub-agent if the Agent tool exists, otherwise a clean re-read as a different pass) that gets ONLY the finished slide text and caption plus the source log, and must re-open at least the three most important sources and answer: for each claim, supported, contradicted or not found. Any claim not "supported" is removed or fixed, and the verifier runs again. Record the result at the end of the source log.
6. **Hard stops.** Do not publish if: a number or date is only secondary and is the post's main point; two sources disagree; the official page changed after the draft; the verifier reports any contradicted claim. Save a draft in `drafts/` with the open questions and notify the owner instead.
7. **Language.** Say "as per notification X dated Y" only when the log has it. Avoid absolutes ("everyone must") unless the source says so. Add exceptions the source states (turnover limits, categories, state-specific rules).
8. **After posting.** Add the post's claims and source URLs to `posted.json`. The weekly audit re-checks all dated posts from the last 30 days against current official notices and flags any that became wrong (owner decides on edits; never edit or delete automatically).

## 11. ICAI advertisement rules (read 25 Dec 2026; re-check Code of Ethics 2026, Volume I)
ICAI's press release of 12 Dec 2025 says the revised Code of Ethics, with amended Advertisement and Website Guidelines, applies from 1 Apr 2026 (https://icai.org/post/prc-icai-press-release-12-12-2025). A secondary summary (taxroutine.com) of the guidelines says: factual descriptions of services and contact details are allowed; exaggerated claims of expertise, private awards or accreditations, client testimonials, and content that solicits clients or professional work are not; push-mode promotion is allowed only for services not exclusive to CAs (accounting, consultancy), not for exclusive ones (for example audit). The primary text (Volume I) has not been read yet, so treat these as the strict reading.
Rules for every post, caption, reply and slide until the owner confirms otherwise:
- Educational and informational only: rules, dates, rates, how-to. No "hire us", "call us", "DM us", "contact for", "free consultation", discounts or offers.
- No phone number or email in post content or captions. Contact details live in the profile contact buttons only.
- No testimonials, ratings, "best", "No. 1", "expert", "leading" or similar claims. No private awards, certifications or rankings. Client stories only if anonymised AND the owner has approved that story.
- No asking people to follow or like the page.
- Audit, attest and other CA-exclusive services: explain the rule, never promote the service.
- Replies: answer questions about the post only in general terms and invite people to message the profile if they wish to discuss their case; reply to people who message first. Do not solicit.

## 12. Topic scope (owner decision, 25 Dec 2026, 6:39 pm IST)
The owner chose seven main topics. Every post belongs to exactly one topic:
1. Income tax (includes TDS/TCS, advance tax, ITR, the Income-tax Act 2025 transition)
2. GST
3. Audit (tax audit, statutory audit, internal audit basics, audit reports and forms)
4. Export and import (IEC, GST on exports and LUT/refunds, customs duty drawback, RoDTEP/RoSCTL, Export Promotion Mission and other DGFT/CBIC schemes, FEMA realisation, subsidy and incentive treatment in tax and GST)
5. Banking advisory (RBI circulars and rate changes, EMI and loan terms, credit and overdraft facilities, MSME credit schemes, bank compliance for borrowers, how to read a sanction letter)
6. Project loan (project report and CMA data, term loan vs working capital, margin money, subsidy-linked loans and credit-guarantee schemes, what a bank checks)
7. E-commerce (GST for sellers and TCS, marketplace rules, cross-border e-commerce exports, FDI and FEMA rules for e-commerce, income tax on online sellers)
Secondary topics, owner decision 25 Dec 2026 (6:41 pm): also covered, but at a low, relevance-based rate:
8. ROC and MCA (annual filings, director and company compliance)
9. NGO and trusts (12A, 80G, FCRA, trust compliance)
10. (GeM removed by the owner on 25 Dec 2026: do not post on GeM)
11. Labour law and FSSAI (compliance basics)
Target mix per 4 weeks (28 posts), updated 25 Dec 2026 6:43 pm (audit reduced, GeM removed): income tax 5, GST 5, export-import 5, banking advisory 4, audit 2, project loan 2, e-commerce 2 (25 in the seven main topics); ROC/MCA 1, NGO/trusts 1, labour and FSSAI 1 (3 in the secondary topics). A secondary topic may take an extra slot only when a real deadline in the next 14 days or a rule change in the last 7 days makes it urgent, and then it replaces the main topic furthest ahead of its share. Audit may also take an extra slot when a tax audit or audit-report deadline is within 14 days. Pick by urgency first, then by whichever topic is furthest below its share in posted.json. Log the topic number in posted.json. Review the mix after 4 weeks using reach, saves and shares.
Fact sources by topic: ROC/MCA mca.gov.in; NGO and trusts incometaxindia.gov.in, fcraonline.nic.in and the Charity Commissioner or state registry; labour and FSSAI the labour ministry, state labour portals and fssai.gov.in; income tax incometaxindia.gov.in and egazette.gov.in; GST cbic.gov.in and gst.gov.in; audit icai.org and the Income-tax and Companies Act texts; export-import dgft.gov.in, cbic.gov.in, rbi.org.in, pib.gov.in; banking and project loan rbi.org.in, sidbi.in, mudra.org.in, dfs.gov.in, pib.gov.in; e-commerce cbic.gov.in, dpiit.gov.in, rbi.org.in. Scheme names, subsidy rates, fees and limits are the most error-prone: take each from the scheme's own notification or portal, quote it in the source log, and add "Verify before applying". Never promise, imply or advertise getting a subsidy, a loan or an approval. Banking and loan posts are educational: no "we arrange loans", no lender names or products as recommendations.
