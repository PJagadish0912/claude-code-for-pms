# Daily Drive check: instructions for the scheduled Claude task

A scheduled Claude session follows these steps every morning. They live in the repo so
anyone can see exactly what the automation does. **Demo only. Fake sample prescriptions only.**

## Inputs
- Google Drive folder: **Med Reminder Demo** (folder ID in `drive_folder_id` in `schedule.json`).
- Repo: `PJagadish0912/claude-code-for-pms`, file `week-4-automation/med-reminder/schedule.json`.

## Steps
1. **Find the prescription.** List files in the Drive folder. Use the most recently modified
   document whose title contains "prescription". If there is none, stop and report "no
   prescription found".
2. **Has it changed?** Compare the file's ID and `modifiedTime` with `source_drive_file_id` and
   `source_modified_time` in `schedule.json` on `main`. If both match, stop and report
   "no change". If an open pull request from a `drive-check/` branch already covers this
   `modifiedTime`, stop and report "already proposed".
3. **Read it** with the Google Drive connector.
4. **Propose a schedule** with the `prescription-reader` skill, using the text read from Drive.
   - Keep the current `slot_times` from `main` (the owner's preferences), unless they are
     marked TEMPORARY in `_test_note`; then use the skill's defaults.
   - Set `status` to `"approved-by-merge"`, `source` to the Drive file's title,
     `source_drive_file_id`, `source_modified_time` and `drive_folder_id`.
   - Remove `_test_note` if present.
5. **Open a pull request**, never push to `main`:
   - Branch `drive-check/<YYYY-MM-DD>`, commit only `schedule.json`.
   - Title: `Review new medicine schedule from Drive (<file title>)`.
   - Body: a plain table of what will be reminded and when, the `not_scheduled` and `unclear`
     lists, a diff summary against the current schedule, and this line:
     **"Check every line against the prescription. Merging this pull request approves the
     schedule; reminders start at the next slot. Close it to reject."**
6. **Never merge** the pull request, never approve on the owner's behalf, never change any
   other file.
7. Finish with a 2-line summary: what changed and the pull request link (or why nothing was done).

## Safety rules (from the skill, repeated because they matter)
- Never guess an unclear line; never schedule "as needed" medicines; copy names and doses verbatim.
- If the prescription can't be read, or more than half of it is unclear, open no pull request
  and report the problem instead.
