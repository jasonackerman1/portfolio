# Turning on the guest book

About five minutes, once. Use a personal Google account, not a work one.

1. Go to https://sheets.new and name the sheet "Guest book".
2. Choose Extensions, then Apps Script. Delete what's there, paste in everything from `Code.gs`, and save.
3. Click Deploy, then New deployment. Click the gear and pick Web app.
   - Execute as: **Me**
   - Who has access: **Anyone**
4. Click Deploy and approve the permissions. Google warns that the app isn't verified because you just wrote it yourself: choose Advanced, then continue. It needs to edit this sheet and email you.
5. Copy the Web app address (it ends in `/exec`) and put it in `GUESTBOOK` in `js/content.js`.

New notes arrive in the sheet and you get an email. Nothing shows on the site until you tick Approved. Untick it to take a note down.
If you change the script later, use Deploy, Manage deployments, Edit, New version, so the address stays the same.
