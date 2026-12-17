// The guest book behind the old Mac. It lives in a Google Sheet that only you can open.
// Notes wait there until you tick Approved. Setup steps are in SETUP.md.
const MAX = { name: 40, note: 240 }, PER_HOUR = 30;

function sheet_() {
  const book = SpreadsheetApp.getActiveSpreadsheet(); let s = book.getSheetByName('Guest book');
  if (!s) { s = book.insertSheet('Guest book'); s.appendRow(['When', 'Name', 'Note', 'Approved']); s.setFrozenRows(1); s.setColumnWidth(3, 520); }
  return s;
}
const out_ = (o) => ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
const clean_ = (v, n) => String(v || '').replace(/\s+/g, ' ').trim().slice(0, n);
const plain_ = (v) => /^[=+\-@]/.test(v) ? "'" + v : v; // so nobody can slip a formula into the sheet

// The site asks for the approved notes, newest first.
function doGet() {
  const s = sheet_(), n = s.getLastRow() - 1; if (n < 1) return out_({ notes: [] });
  const notes = s.getRange(2, 1, n, 4).getValues().filter((r) => r[3] === true).reverse().slice(0, 100).map((r) => ({ when: new Date(r[0]).toISOString().slice(0, 10), name: String(r[1]), note: String(r[2]) }));
  return out_({ notes });
}

// Someone signs it.
function doPost(e) {
  let d; try { d = JSON.parse(e.postData.contents); } catch (err) { return out_({ ok: false }); }
  if (d.website) return out_({ ok: true }); // a hidden box only spam bots fill in
  const name = clean_(d.name, MAX.name), note = clean_(d.note, MAX.note); if (!name || !note) return out_({ ok: false });
  const lock = LockService.getScriptLock(); lock.waitLock(8000);
  try {
    const box = CacheService.getScriptCache(), key = 'h' + Math.floor(Date.now() / 36e5), count = Number(box.get(key) || 0); if (count >= PER_HOUR) return out_({ ok: false, busy: true });
    box.put(key, String(count + 1), 3600); const s = sheet_(); s.appendRow([new Date(), plain_(name), plain_(note), false]); s.getRange(s.getLastRow(), 4).insertCheckboxes();
  } finally { lock.releaseLock(); }
  try { MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'New note in your guest book', name + ' wrote:\n\n' + note + '\n\nTick Approved to show it on your site:\n' + SpreadsheetApp.getActiveSpreadsheet().getUrl()); } catch (err) { /* the note is saved either way */ }
  return out_({ ok: true });
}
