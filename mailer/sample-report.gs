/**
 * entrópica · sample report mailer (Google Apps Script web app)
 *
 * The website's "get the full report" form posts a work email here. This
 * script emails the PDF as an attachment to that address, so only a real
 * inbox gets the report, and it tells info@ who asked. The PDF is never on
 * the website. Setup: see mailer/README.md.
 *
 * Abuse limits: a hidden honeypot field, one send per address every 6 hours,
 * and DAILY_CAP sends a day in total (then the form shows an error that
 * offers info@ instead).
 */

// the PDF in Google Drive: the id from its share link
// (https://drive.google.com/file/d/<FILE_ID>/view). keep the file private.
const FILE_ID = '1gUUWV1DkBInsjIda0h9qJZlRfmfeGbpH';
const FILE_NAME = 'entropica sample report - white roof coating.pdf';

const NOTIFY = 'info@entropica-lab.com'; // who hears about each send
const REPLY_TO = 'info@entropica-lab.com';
// optional: send from this address. it must be a "send mail as" alias in
// the gmail account that owns the script. leave '' to send from the account.
const FROM = 'info@entropica-lab.com';
const DAILY_CAP = 50;

const SUBJECT = 'the entrópica sample report: white roof coating';
const BODY = [
  'here is the sample report you asked for: a white roof coating on an existing bank branch, compared with four alternatives. 15 pages, attached.',
  '',
  'if you have a live project or product question, reply to this email with whatever drawings you have and your deadline. we model the building, check the physics, and send back client-ready results in your format or white-label. from USD 1,000. typically 5 business days to deliver.',
  '',
  'entrópica',
  'energy simulation studies',
  'https://entropica-lab.com/en/',
].join('\n');

function doPost(e) {
  const p = (e && e.parameter) || {};
  const email = String(p.email || '').trim().toLowerCase();

  if (p._gotcha) return reply_(true); // a bot filled the hidden field
  if (email.length > 200 || !/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]{2,}$/.test(email)) return reply_(false, 'email');

  const cache = CacheService.getScriptCache();
  if (cache.get('sent:' + email)) return reply_(true); // already sent in the last 6 hours

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const props = PropertiesService.getScriptProperties();
    const day = Utilities.formatDate(new Date(), 'America/Panama', 'yyyy-MM-dd');
    const [d, n] = String(props.getProperty('count') || '|0').split('|');
    const count = d === day ? Number(n) : 0;
    if (count >= DAILY_CAP) return reply_(false, 'busy');
    props.setProperty('count', day + '|' + (count + 1));
  } finally {
    lock.releaseLock();
  }

  const pdf = DriveApp.getFileById(FILE_ID).getBlob().setName(FILE_NAME);
  const options = { attachments: [pdf], name: 'entrópica', replyTo: REPLY_TO };
  if (FROM) options.from = FROM;
  GmailApp.sendEmail(email, SUBJECT, BODY, options);
  cache.put('sent:' + email, '1', 6 * 60 * 60);

  MailApp.sendEmail(NOTIFY, 'entropica-lab.com · sample report sent', [
    'the sample report went to: ' + email,
    'page: ' + (p.page || ''),
    'time: ' + new Date().toISOString(),
  ].join('\n'));

  return reply_(true);
}

// a visit in the browser shows that the web app is live.
function doGet() {
  return reply_(true, 'live');
}

// run this once from the editor: it asks for permissions and sends the
// report to NOTIFY, so you see exactly what a visitor gets.
function testSend() {
  const res = doPost({ parameter: { email: NOTIFY, page: 'test' } });
  Logger.log(res.getContent());
}

function reply_(ok, why) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, why: why || '' }))
    .setMimeType(ContentService.MimeType.JSON);
}
