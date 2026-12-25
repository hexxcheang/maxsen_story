# Planner → Google Drive footage upload: spec for the developer (owner, 25 Dec 2026)

**What the owner wants:** every day, workers upload their clips in the Maxsen planner app. The planner sends them to
Google Drive automatically, filed and tagged with that day's job, so every clip is clearly labelled.

> **Status, 25 Dec 2026: built, not live yet.** It's on a branch of the planner (`claude/zealous-wright-0zzi8w`),
> added to the **Site media** screen, which already sent uploads straight to Google Drive. Where the build differs
> from the plan below, this box is right:
> - **Folders:** `Maxsen site media / <project, or job title> / <date> /` (project first, as the app already did).
>   Folders use the project's or job's title, so keep addresses out of titles.
> - **File names:** `0902 Ali - 04 Key task - STAR - IMG_1234.mov`. There is no `manifest.json`: the day, person, shot
>   and star are read from the folder and file name.
> - **Drive tags:** only the note, the job and the filming answer, in the file's description. Home type and visit
>   number aren't recorded.
> - **Client said no:** videos are blocked for that job. Photos still go up, as a record of the work.
> - **Wi-Fi:** the screen reminds people; a web app can't force Wi-Fi only.
> - **Counting:** at least 10 s and upright; photos don't count. The owner sees everyone under *Today's clips*.
> - **Not built:** the 60-day clean-up list.

## The flow
1. The worker opens **today's job** in the planner and taps **Upload clips**.
2. They pick clips from the camera roll and tap the shot type for each (from the shot list in
   `team-daily-clips.md`: before, task, problem/fix, check, first press, after, time-lapse…). Optional ★ for a
   great moment.
3. The planner uploads each file **straight from the phone to Google Drive** (resumable upload), into the folder for
   that day and job, with a generated name and tags.
4. Once Drive confirms the upload, the planner shows ✅ and reminds the worker to delete the clip from the phone.

## Why straight to Drive
- Videos are heavy (about 1–2 GB per worker per day). If they pass through the planner's own server, it pays for that
  bandwidth and can slow down. If the phone uploads directly to Drive (the planner only asks Drive for an upload
  link), the server load is close to zero.
- **Resumable uploads:** a dropped connection picks up where it left off instead of starting again.
- **"Wi-Fi only" setting on by default,** so workers don't burn mobile data and battery.

## Where files go
Use a **Shared Drive owned by Maxsen** (not a worker's personal Drive), so the company keeps the footage if someone
leaves, and access is staff only.

```
Maxsen Footage/
  2027-01/
    2027-01-06/
      J1042_lim-bto/              ← job ID + site nickname (never the address)
        0106_J1042_ahmad_04-task_01.mp4
        0106_J1042_ahmad_08-first-press_01_star.mp4
        0106_J1042_ahmad_timelapse_01.mp4
      manifest.json               ← one per day, rewritten as uploads arrive
```

**File name:** `date_jobID_worker_shot_count[_star]`.

## Tags on each file
Store these as Drive file properties (`appProperties`), and copy them into the day's `manifest.json`:

| Tag | Example | Where it comes from |
|---|---|---|
| date | 2027-01-06 | Upload day |
| job_id | J1042 | Today's job in the planner |
| site_nickname | lim-bto | The job (never the address) |
| home_type | BTO / resale HDB / condo / landed | The job |
| visit | 3 of 5 | The job |
| task_of_the_day | "Marking switch points" | The planner's schedule for that job |
| worker | ahmad | The logged-in worker |
| shot | 04-task | Tapped by the worker |
| star | true / false | Tapped by the worker |
| client_ok_to_film | yes / no / hands-only | The job (set once, on day 1) |
| duration_s | 34 | From the file |

`client_ok_to_film`: if it's "no", the planner **doesn't allow uploads for that job**.

## What Claude does with it every night
Claude reads each day's `manifest.json` through the Google Drive connection to:
- count clips per worker against the daily minimum (10 usable clips + 1 time-lapse), for the nightly report
- find the ★ clips and the problem/fix and first-press shots
- pick and cut the next reels

## Cost
- **The Drive API is free to use** within Google's normal quotas. The cost is **storage**: about 20–40 GB per worker
  per month. Check Google Workspace or Google One for current plan prices.
- **Planner server:** almost nothing extra if the files upload straight to Drive.
- **Cleanup:** after 60 days, the planner (or Claude) can list clips that aren't ★ and weren't used in a reel, so the
  owner can approve deleting them.

## Privacy
- Footage of client homes stays in the company Shared Drive, never on personal phones or in personal Drives.
- No addresses, unit numbers or client full names in file or folder names.
- Only staff have access to the Shared Drive.
