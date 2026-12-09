/**
 * entrópica · sample report mailer (Google Apps Script web app)
 *
 * The website's "get the full report" form posts a work email here. This
 * script emails the PDF the visitor picked as an attachment to that address, so only a real
 * inbox gets the report, and it tells info@ who asked. The PDF is never on
 * the website. Setup: see mailer/README.md.
 *
 * Abuse limits: a hidden honeypot field, one send per address every 6 hours,
 * and DAILY_CAP sends a day in total (then the form shows an error that
 * offers info@ instead).
 */

// the PDFs in Google Drive: the id from each share link
// (https://drive.google.com/file/d/<FILE_ID>/view). keep the files private.
// the keys match `reports` in src/components/SampleReport.astro; the form
// sends one of them as `report`. an unknown or missing key gets the bank one.
const REPORTS = {
  bank: {
    fileId: '13pSqcLSRRJxEb3ZEtg6gp7yrIVkvuK8a',
    fileName: 'entropica sample report - bank offices, white roof coating.pdf',
    subject: 'the entrópica sample report: white roof coating',
    intro: 'here is the sample report you asked for: a white roof coating on an existing bank branch, compared with four alternatives. 15 pages, attached.',
  },
  tower: {
    fileId: '1Yq-Au4mW7LxER8epEqu8K0UL0Epj05zX',
    fileName: 'entropica sample report - office tower, glass and facade.pdf',
    subject: 'the entrópica sample report: glass and facade',
    intro: 'here is the sample report you asked for: six glass types and a facade with overhangs, tested on a 30-floor office tower. 17 pages, attached.',
  },
};

const NOTIFY = 'info@entropica-lab.com'; // who hears about each send
const REPLY_TO = 'info@entropica-lab.com';
// optional: send from this address. it must be a "send mail as" alias in
// the gmail account that owns the script. leave '' to send from the account.
const FROM = 'info@entropica-lab.com';
const DAILY_CAP = 50;

// the rest of the email, the same for both reports
const BODY_END = [
  '',
  'if you have a live project or product question, reply to this email with whatever drawings you have and your deadline. we model the building, check the physics, and send back client-ready results in your format or white-label. from USD 1,000. typically 5 business days to deliver.',
  '',
  'entrópica',
  'energy simulation studies',
  'https://entropica-lab.com/en/',
];

function doPost(e) {
  const p = (e && e.parameter) || {};
  const email = String(p.email || '').trim().toLowerCase();
  const key = REPORTS[p.report] ? p.report : 'bank';
  const r = REPORTS[key];

  if (p._gotcha) return reply_(true); // a bot filled the hidden field
  if (email.length > 200 || !/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]{2,}$/.test(email)) return reply_(false, 'email');

  const cache = CacheService.getScriptCache();
  if (cache.get('sent:' + key + ':' + email)) return reply_(true); // this report already went to this address in the last 6 hours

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

  const pdf = DriveApp.getFileById(r.fileId).getBlob().setName(r.fileName);
  const options = { attachments: [pdf], name: 'entrópica', replyTo: REPLY_TO };
  if (FROM) options.from = FROM;
  GmailApp.sendEmail(email, r.subject, [r.intro].concat(BODY_END).join('\n'), options);
  cache.put('sent:' + key + ':' + email, '1', 6 * 60 * 60);

  MailApp.sendEmail(NOTIFY, 'entropica-lab.com · sample report sent', [
    'the sample report went to: ' + email,
    'report: ' + key,
    'page: ' + (p.page || ''),
    'time: ' + new Date().toISOString(),
  ].join('\n'));

  return reply_(true);
}

// a visit in the browser shows that the web app is live.
function doGet() {
  return reply_(true, 'live');
}

// run these from the editor: each sends one report to NOTIFY, so you see
// exactly what a visitor gets. (the 6-hour limit applies to NOTIFY too.)
function testSendBank() {
  Logger.log(doPost({ parameter: { email: NOTIFY, report: 'bank', page: 'test' } }).getContent());
}
function testSendTower() {
  Logger.log(doPost({ parameter: { email: NOTIFY, report: 'tower', page: 'test' } }).getContent());
}

function reply_(ok, why) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, why: why || '' }))
    .setMimeType(ContentService.MimeType.JSON);
}
