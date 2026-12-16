# Learning loop: instructions

**Mode from 1 Dec 2026: option B, one daily batch (owner's choice).** The 15-minute timer kept dying with container
restarts, so it's retired. Each night at 00:00 SGT one scheduled run does a batch of learning first, then writes the
daily report. Owner can also ask for a batch any time.

## Daily batch
**Changed 17 Dec 2026 (owner):** Jun Yuh is retired from the batch after 13 dry days in a row. His 4 slots now go to
**Alex Hormozi in his own words**: his long-form YouTube videos (transcripts), his books ($100M Offers, $100M Leads,
$100M Money Models), his own podcast transcripts and his own site. `jun-yuh-learning-log.md` stays as an archive.

8 sessions, one WebSearch each on angles not yet covered (or 2 if the first is thin):
- **4 × Hormozi, own words:** a specific long video, book chapter or podcast transcript, quoted or closely
  paraphrased from the source itself. Mark these **confirmed** when read in his own words.
- **4 × Hormozi, topic angles:** the angle list below; summaries are allowed but marked **reported**.
If a slot comes up dry, say so in one line rather than padding. Log only genuinely new findings in
`hormozi-learning-log.md` (confirmed/reported, sources, Maxsen application), classify into `maxsen-playbook.md`,
never invent facts about Maxsen. Then write the daily report.

The owner asked for a week of learning from Jun Yuh and Alex Hormozi, classified and customised to Maxsen, with
a summary report every day at 12am Singapore time.

- **Runs:** 29 Nov 2026 to 6 Dec 2026, 00:00 SGT (= 5 Dec 16:00 UTC)
- **Rotation (every 15 minutes):** :00 and :30 → Jun Yuh · :15 and :45 → Alex Hormozi
- **Daily report:** 00:00 SGT (16:00 UTC), from 30 Nov (day 1) to 6 Dec (day 7, the week summary)
- **Times:** the container runs on UTC. Singapore (SGT) = UTC + 8.

## The 15-minute job (cron `*/15 * * * *`, UTC)
If this session's container restarts, recreate it with CronCreate using exactly this prompt:

```
Maxsen learning loop, one 15-minute slot. Read /home/user/maxsen_story/training/learning-loop.md first. Stop condition: if the current UTC time is after 2026-12-05 16:00, do nothing except delete this cron job (CronList then CronDelete) and say the week of learning is finished. Otherwise work out the slot from the current minute: 0-14 or 30-44 means study Jun Yuh (@jun_yuh); 15-29 or 45-59 means study Alex Hormozi. Steps: (1) In /home/user/maxsen_story/training, read that creator's log (jun-yuh-learning-log.md or hormozi-learning-log.md) and maxsen-playbook.md to see what is already known. (2) Run 2 WebSearch queries in standard mode on an angle not yet covered (angle lists are in learning-loop.md). (3) Append only genuinely new findings to that creator's log under a heading with the UTC and SGT time, each marked confirmed or reported, with source links and one concrete Maxsen application; if nothing new, write one line naming the angles tried. (4) Classify each new finding into the right section of maxsen-playbook.md, written as a skill customised to Maxsen; keep only what fits Maxsen, merge duplicates, and never invent facts, prices, numbers or results about Maxsen. (5) Commit with a clear message and push to branch claude/zealous-wright-0zzi8w. Keep the run short and do not message the user unless something needs their decision.
```

## Angles to cover
**Jun Yuh (archived 17 Dec 2026, no longer searched):** specific reels and their hooks; re-hooks; the five steps of silent film reels; LIFE letters F and E; the
CREATE framework; the 4-step framework; captions and calls to action; editing style; series formats; audience
engagement; monetisation; his podcast episodes; his Substack posts.

**Alex Hormozi:** lead magnets; Grand Slam Offer; guarantees; scarcity and urgency; bonuses; naming offers (MAGIC);
warm outreach scripts; cold outreach; content and give-ask ratio; paid ads; CLOSER sales framework; pricing;
retention; Money Models; referrals; hooks; proof; "more, better, new".

## Playbook sections
1 Hooks and openings · 2 Story structure · 3 Offers · 4 Getting leads · 5 Content strategy and calendar ·
6 Sales conversations · 7 Delivery and confidence · 8 Systems and production · 9 Proof and trust

## Daily report (scheduled with send_later, so it survives a container restart)
At each report: write `training/reports/day-N.md` covering what was learned that day from each creator, grouped by
playbook section; the top 5 things for Maxsen to try next; and open questions for the owner. Commit, push, and post the
summary in chat. Then check CronList and recreate the 15-minute job if it is missing. Then schedule the next report with
send_later for 00:00 SGT the next day, until day 7 (6 Dec), which is the week summary and the last report.

## Current schedule IDs
- **Daily batch + report, automatic, every day at 00:00 SGT** (owner, 4 Dec: "run them everyday yourself").
  Scheduled task `trig_01NDAwv2UMgN3cEnjYtx6kvP`, recurring until the owner says stop. The 6 Dec run also writes
  the week summary. Earlier one-off report reminders are finished or deleted.
