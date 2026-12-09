# sample report mailer

The "get the full report" form on the home page (`src/components/SampleReport.astro`) posts the visitor's email to a Google Apps Script web app. The script emails the PDF as an attachment, so a fake address gets nothing. The PDF is not on the website.

Until the web app exists (`REPORT_ENDPOINT` in `SampleReport.astro` is empty), the form goes to Formspree and the visitor reads "we'll email it to you within one business day". You then send the PDF by hand.

## Setup (about 10 minutes, once)

1. Upload `C:\Entropica\#marketing\sample report\261130 entrópica sample report - white roof coating.pdf` to Google Drive, in the account that sends from info@ (or your own). Keep it private. Copy its id: the part between `/d/` and `/view` in the share link.
2. Go to https://script.google.com and click **New project**. Name it "sample report mailer".
3. Delete the starter code. Paste the full contents of `sample-report.gs`. Put the file ids in `REPORTS`.
4. Optional: to send from info@entropica-lab.com, set `FROM` to it. It must be a "send mail as" address in that Gmail account.
5. Select `testSendBank` in the function menu and click **Run**. Allow the permissions (Gmail, Drive). Check that the email arrives at info@ with the PDF attached.
6. Click **Deploy → New deployment → Web app**. Set **Execute as: Me** and **Who has access: Anyone**. Deploy and copy the web app URL (it ends in `/exec`).
7. Give the URL to Claude, or paste it into `REPORT_ENDPOINT` in `src/components/SampleReport.astro`. Then build and push.
8. On the live site, request the report with your own email. Check that it arrives, then check the "sample report sent" notice at info@.

## Two reports (2026-12-09)

The form sends `report` (`bank` or `tower`) with the email. The script keeps one Drive file per key in `REPORTS`. To add or replace the code: paste the whole of `sample-report.gs` over the old code, run `testSendTower`, then **Deploy → Manage deployments → edit → New version**. The URL stays the same. Until that redeploy, every request gets the old bank PDF.

## Follow-up email (2026-12-09)

Three business days after a report goes out, the script replies once in the same thread: a short note that asks for the drawings and the deadline if there is a project behind the question. It sends on weekdays between 9:00 and 17:00 Panamá time. It skips an address that has written to us since the report, and our own addresses. One follow-up per address, ever. The text is `FOLLOW_UP` in the script.

1. Paste the new script and save.
2. Run `testFollowUp`. A reply in the thread of your last tower test arrives at info@.
3. Run `installFollowUps` once and allow the new permission (it runs the script every hour). `removeFollowUps` stops it. `listFollowUps` shows what is waiting, in the log.
4. Deploy a new version (below), so the website's requests queue the follow-ups.

## When the report changes

Replace the file in Drive. **Manage versions → Upload new version** keeps the same id, so nothing else changes. Then render the preview pages again (see the comment in `SampleReport.astro`).

## Limits

- One send per address every 6 hours.
- 50 sends a day in total. Change `DAILY_CAP` in the script.
- Gmail's own quota is 100 recipients a day on a free account and 1,500 on Google Workspace.

If the code changes, use **Deploy → Manage deployments → edit → New version**. That keeps the same URL.
