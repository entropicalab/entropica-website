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
 *
 * Follow-up (2026-12-09): FOLLOW_UP_DAYS business days after a send, one short
 * reply in the same thread, in working hours, panamá time. Skipped if that
 * address has written to us since, or if it is one of our own addresses.
 * Only one follow-up per address, ever. Turn it on once with
 * installFollowUps (see mailer/README.md).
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
  // jose: upload '261228 entrópica sample report - office tower, ASHRAE 90.1
  // appendix G.pdf' to drive, paste its id here, and deploy a new version.
  // until then this key gets no email (see doPost), never the bank report.
  appendixg: {
    fileId: '1KL86VDhkMtEbaSPN16DhpCHyTRQD1ueW',
    fileName: 'entropica sample report - office tower, ASHRAE 90.1 appendix G.pdf',
    subject: 'the entrópica sample report: ASHRAE 90.1 appendix G',
    intro: 'here is the sample report you asked for: a sample ASHRAE 90.1-2019 appendix G model of a generic 15-floor office tower in panamá (sample · own study, not a client project). 13 pages, attached.',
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

// the follow-up: a reply in the thread of the report email
const FOLLOW_UP_DAYS = 3; // business days after the report
const FOLLOW_UP = [
  'a short follow-up on the sample report we sent you.',
  '',
  'if there is a project behind the question, reply with the drawings you have (CAD, Revit or SketchUp) and your deadline. we send a fixed quote in one business day, and an NDA first if you need one.',
  '',
  'if not, no reply needed. this is the only follow-up.',
  '',
  'entrópica',
];
const SKIP_DOMAINS = ['entropica-lab.com']; // our own tests get no follow-up

function doPost(e) {
  const p = (e && e.parameter) || {};
  const email = String(p.email || '').trim().toLowerCase();
  const key = REPORTS[p.report] ? p.report : 'bank';
  const r = REPORTS[key];
  if (!r.fileId) return reply_(false, 'no file'); // the form then shows the write-to-us line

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
  queueFollowUp_(email, key);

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
function testSendAppendixG() {
  Logger.log(doPost({ parameter: { email: NOTIFY, report: 'appendixg', page: 'test' } }).getContent());
}

// ---- follow-up ---------------------------------------------------------

// run once from the editor: checks the queue every hour from then on.
function installFollowUps() {
  ScriptApp.getProjectTriggers()
    .filter((t) => t.getHandlerFunction() === 'followUpTick')
    .forEach((t) => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('followUpTick').timeBased().everyHours(1).create();
  Logger.log('follow-ups on: checked every hour');
}

// run from the editor to stop them. the queue stays; install again to resume.
function removeFollowUps() {
  ScriptApp.getProjectTriggers()
    .filter((t) => t.getHandlerFunction() === 'followUpTick')
    .forEach((t) => ScriptApp.deleteTrigger(t));
  Logger.log('follow-ups off');
}

// one script property per pending follow-up: fu:<email> -> { key, sent, due }
function queueFollowUp_(email, key) {
  const domain = email.split('@')[1];
  if (SKIP_DOMAINS.indexOf(domain) >= 0) return;
  const props = PropertiesService.getScriptProperties();
  if (props.getProperty('fu:' + email) || props.getProperty('fudone:' + email)) return; // one follow-up per address
  props.setProperty('fu:' + email, JSON.stringify({ key: key, sent: Date.now(), due: addBusinessDays_(new Date(), FOLLOW_UP_DAYS).getTime() }));
}

function addBusinessDays_(d, n) {
  const out = new Date(d.getTime());
  while (n > 0) {
    out.setDate(out.getDate() + 1);
    const wd = Number(Utilities.formatDate(out, 'America/Panama', 'u')); // 1 = monday … 7 = sunday
    if (wd <= 5) n--;
  }
  return out;
}

// the hourly trigger. sends only on weekdays, 9:00–16:59 panamá time.
function followUpTick() {
  const now = new Date();
  const wd = Number(Utilities.formatDate(now, 'America/Panama', 'u'));
  const hour = Number(Utilities.formatDate(now, 'America/Panama', 'H'));
  if (wd > 5 || hour < 9 || hour >= 17) return;

  const props = PropertiesService.getScriptProperties();
  const all = props.getProperties();
  Object.keys(all).filter((k) => k.indexOf('fu:') === 0).forEach((k) => {
    const email = k.slice(3);
    const item = JSON.parse(all[k]);
    if (item.due > now.getTime()) return;
    props.deleteProperty(k);
    props.setProperty('fudone:' + email, String(now.getTime()));
    try { sendFollowUp_(email, item); } catch (err) { Logger.log('follow-up failed for ' + email + ': ' + err); }
  });
}

function sendFollowUp_(email, item, test) {
  const r = REPORTS[item.key] || REPORTS.bank;
  const after = Utilities.formatDate(new Date(item.sent), 'America/Panama', 'yyyy/MM/dd');
  // they wrote to us since the report: a person is already on it
  if (!test && GmailApp.search('from:' + email + ' after:' + after, 0, 1).length) return;

  const body = FOLLOW_UP.join('\n');
  const options = { name: 'entrópica', replyTo: REPLY_TO };
  if (FROM) options.from = FROM;
  const threads = GmailApp.search('in:sent to:' + email + ' subject:"' + r.subject + '"', 0, 1);
  if (threads.length) threads[0].reply(body, options);
  else GmailApp.sendEmail(email, 're: ' + r.subject, body, options);

  MailApp.sendEmail(NOTIFY, 'entropica-lab.com · sample report follow-up sent', [
    'the follow-up went to: ' + email,
    'report: ' + item.key,
  ].join('\n'));
}

// run from the editor: sends the tower follow-up to NOTIFY now, as a reply in
// the thread of the last tower report sent there, so you see what it looks like.
function testFollowUp() {
  sendFollowUp_(NOTIFY, { key: 'tower', sent: Date.now() }, true);
}

// run from the editor to see what is waiting: one line per address and its due date.
function listFollowUps() {
  const all = PropertiesService.getScriptProperties().getProperties();
  Object.keys(all).filter((k) => k.indexOf('fu:') === 0).forEach((k) => {
    const item = JSON.parse(all[k]);
    Logger.log(k.slice(3) + ' · ' + item.key + ' · due ' + Utilities.formatDate(new Date(item.due), 'America/Panama', 'yyyy-MM-dd HH:mm'));
  });
}

function reply_(ok, why) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, why: why || '' }))
    .setMimeType(ContentService.MimeType.JSON);
}
