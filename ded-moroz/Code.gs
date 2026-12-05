/**
 * Тайный Дед Мороз — сайт регистрации + жеребьёвка + письма-конверты.
 * Всё живёт в одной Google Таблице. Настройки — в блоке CONFIG ниже.
 */

const CONFIG = {
  TITLE: 'Тайный Дед Мороз',
  SIGNATURE: 'Снегурочка',                         // подпись организатора в письмах

  REG_DEADLINE: '2026-12-12T23:59:00+03:00',        // до какого момента принимаем заявки
  DRAW_DATE_TEXT: '13 декабря',                     // когда придут письма
  GIFT_DAY_TEXT: '25 декабря',                      // день вручения
  PLACE_TEXT: 'в офисе, время сообщим отдельно',    // где вручаем
  BUDGET_TEXT: 'до 1500 ₽',                         // бюджет подарка
  REVEAL_DATE: '2026-12-25T18:00:00+03:00',         // когда на сайте откроется «кто кому дарил»

  // Список отделов для выпадающего списка. Пусто [] — человек впишет отдел сам.
  // Жеребьёвка старается, чтобы подарок выпадал человеку из ДРУГОГО отдела.
  DEPARTMENTS: [],

  // Рабочие домены почты, которые НЕ принимаем (нужна личная почта).
  // Впиши домен своей компании, например ['company.ru'].
  BLOCKED_DOMAINS: [],
};

const SHEET_PEOPLE = 'Участники';
const SHEET_PAIRS = 'Пары';
const HEAD_PEOPLE = ['Дата', 'Имя', 'Отдел', 'Почта', 'Мечтаю о…', 'Только не это', 'Обо мне мало кто знает…'];
const HEAD_PAIRS = ['Дед Мороз', 'Почта Деда Мороза', 'Кому дарит', 'Отдел получателя'];

/* ───────────── сайт ───────────── */

function doGet() {
  const t = HtmlService.createTemplateFromFile('Index');
  t.data = JSON.stringify(getPublicState_()).replace(/</g, '\\u003c');
  return t.evaluate()
    .setTitle(CONFIG.TITLE)
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function getPublicState_() {
  const now = new Date();
  const drawn = PropertiesService.getScriptProperties().getProperty('drawn') === '1';
  let state = 'open';
  if (now > new Date(CONFIG.REG_DEADLINE)) state = 'closed';
  if (drawn) state = 'drawn';
  if (drawn && now > new Date(CONFIG.REVEAL_DATE)) state = 'reveal';

  return {
    title: CONFIG.TITLE,
    state: state,
    count: readPeople_().length,
    deadline: CONFIG.REG_DEADLINE,
    drawDate: CONFIG.DRAW_DATE_TEXT,
    giftDay: CONFIG.GIFT_DAY_TEXT,
    place: CONFIG.PLACE_TEXT,
    budget: CONFIG.BUDGET_TEXT,
    departments: CONFIG.DEPARTMENTS,
    blocked: CONFIG.BLOCKED_DOMAINS.map(d => String(d).toLowerCase()),
    reveal: state === 'reveal' ? readPairs_().map(p => [p.giver, p.receiver]) : [],
  };
}

/** Вызывается со страницы, когда человек отправляет анкету. */
function register(form) {
  if (new Date() > new Date(CONFIG.REG_DEADLINE) ||
      PropertiesService.getScriptProperties().getProperty('drawn') === '1') {
    throw new Error('Приём заявок уже закрыт.');
  }
  const p = {
    name: clean_(form.name, 80),
    dept: clean_(form.dept, 80),
    email: clean_(form.email, 120).toLowerCase(),
    wish: clean_(form.wish, 600),
    nope: clean_(form.nope, 600),
    about: clean_(form.about, 600),
  };
  if (!p.name) throw new Error('Напиши, как тебя зовут.');
  if (!p.dept) throw new Error('Укажи отдел.');
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(p.email)) throw new Error('Проверь адрес почты.');
  const dom = p.email.split('@')[1];
  if (CONFIG.BLOCKED_DOMAINS.some(d => { d = String(d).toLowerCase(); return dom === d || dom.endsWith('.' + d); })) {
    throw new Error('Нужна личная почта, а не рабочая.');
  }
  if (!p.wish) throw new Error('Напиши хотя бы пару слов о том, что тебя порадует.');

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  let updated = false;
  try {
    const sh = sheet_(SHEET_PEOPLE, HEAD_PEOPLE);
    const row = [new Date(), p.name, p.dept, p.email, p.wish, p.nope, p.about].map(safeCell_);
    const emails = sh.getLastRow() > 1
      ? sh.getRange(2, 4, sh.getLastRow() - 1, 1).getValues().map(r => String(r[0]).toLowerCase())
      : [];
    const idx = emails.indexOf(p.email);
    if (idx >= 0) {
      sh.getRange(idx + 2, 1, 1, row.length).setValues([row]);
      updated = true;
    } else {
      sh.appendRow(row);
    }
  } finally {
    lock.releaseLock();
  }

  try {
    MailApp.sendEmail({
      to: p.email,
      subject: '❄ Твоё письмо дошло до Деда Мороза',
      name: CONFIG.TITLE,
      htmlBody: confirmLetter_(p),
    });
  } catch (e) { /* анкета сохранена, даже если письмо не ушло */ }

  return { count: readPeople_().length, updated: updated };
}

/* ───────────── меню организатора ───────────── */

function onOpen() {
  SpreadsheetApp.getUi().createMenu('🎅 Дед Мороз')
    .addItem('Провести жеребьёвку и разослать письма', 'drawAndSend')
    .addItem('Отправить письма-конверты ещё раз', 'resendLetters')
    .addItem('Напомнить всем о дне вручения', 'sendReminder')
    .addSeparator()
    .addItem('Сбросить жеребьёвку (для теста)', 'resetDraw')
    .addToUi();
}

function drawAndSend() {
  const ui = SpreadsheetApp.getUi();
  const props = PropertiesService.getScriptProperties();
  if (props.getProperty('drawn') === '1') {
    ui.alert('Жеребьёвка уже проведена. Если нужно отправить письма ещё раз — выбери «Отправить письма-конверты ещё раз».');
    return;
  }
  const people = readPeople_();
  if (people.length < 3) { ui.alert('Нужно хотя бы 3 участника. Сейчас: ' + people.length); return; }

  const ok = ui.alert('Провести жеребьёвку?',
    'Участников: ' + people.length + '. После этого всем уйдут письма, а регистрация закроется.',
    ui.ButtonSet.YES_NO);
  if (ok !== ui.Button.YES) return;

  const res = makeChain_(people);
  const sh = sheet_(SHEET_PAIRS, HEAD_PAIRS);
  if (sh.getLastRow() > 1) sh.getRange(2, 1, sh.getLastRow() - 1, HEAD_PAIRS.length).clearContent();
  const rows = res.chain.map((giver, i) => {
    const r = res.chain[(i + 1) % res.chain.length];
    return [giver.name, giver.email, r.name, r.dept].map(safeCell_);
  });
  sh.getRange(2, 1, rows.length, HEAD_PAIRS.length).setValues(rows);
  sh.hideSheet();

  props.setProperty('drawn', '1');
  const sent = sendLetters_(res.chain);
  ui.alert('Готово! Писем отправлено: ' + sent + ' из ' + people.length + '.' +
    (res.strict ? '' : '\n\nНе получилось развести всех по разным отделам — кому-то выпал коллега из своего отдела.') +
    '\n\nПары записаны на скрытом листе «Пары». Не открывай его, если тоже играешь 😉');
}

function resendLetters() {
  const pairs = readPairs_();
  if (!pairs.length) { SpreadsheetApp.getUi().alert('Жеребьёвки ещё не было.'); return; }
  const people = readPeople_();
  const byEmail = {};
  people.forEach(p => byEmail[p.email] = p);
  // восстанавливаем цепочку в порядке листа «Пары»
  const chain = pairs.map(pr => byEmail[pr.email]).filter(Boolean);
  const sent = sendLetters_(chain);
  SpreadsheetApp.getUi().alert('Отправлено писем: ' + sent);
}

function sendReminder() {
  const people = readPeople_();
  let sent = 0;
  people.forEach(p => {
    try {
      MailApp.sendEmail({
        to: p.email,
        subject: '🎁 Дед Мороз напоминает: вручение ' + CONFIG.GIFT_DAY_TEXT,
        name: CONFIG.TITLE,
        htmlBody: frame_(
          '<p style="font-size:18px;margin:0 0 12px">' + esc_(p.name) + ', подарок уже готов?</p>' +
          '<p>Вручение — <b>' + esc_(CONFIG.GIFT_DAY_TEXT) + '</b>, ' + esc_(CONFIG.PLACE_TEXT) + '.</p>' +
          '<p>Бюджет — ' + esc_(CONFIG.BUDGET_TEXT) + '. Не забудь открытку с добрыми словами — её обычно хранят дольше подарка.</p>' +
          '<p>Если забыл, кто тебе выпал, — найди в почте письмо «Дед Мороз доверил тебе тайну».</p>'),
      });
      sent++;
    } catch (e) {}
  });
  SpreadsheetApp.getUi().alert('Напоминаний отправлено: ' + sent);
}

function resetDraw() {
  const ui = SpreadsheetApp.getUi();
  if (ui.alert('Сбросить жеребьёвку?', 'Пары удалятся, регистрация снова откроется (если срок не прошёл).',
      ui.ButtonSet.YES_NO) !== ui.Button.YES) return;
  PropertiesService.getScriptProperties().deleteProperty('drawn');
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName(SHEET_PAIRS);
  if (sh) ss.deleteSheet(sh);
  ui.alert('Сброшено.');
}

/* ───────────── жеребьёвка ───────────── */

// Строим одну общую цепочку: А дарит Б, Б дарит В … последний дарит А.
// Так никто не дарит сам себе и не бывает «замкнутых пар» из двух человек.
function makeChain_(people) {
  // «Отдел закупок», «закупки», «ОТДЕЛ ЗАКУПОК» — по возможности считаем одним отделом
  const dep = p => String(p.dept || '').toLowerCase().replace(/ё/g, 'е')
    .replace(/(отдел\S*|отд\.|служб\S*|управлени\S*|групп\S*|сектор\S*)/g, '')
    .replace(/[^a-zа-я0-9]/g, '').slice(0, 5);
  const n = people.length;
  for (let t = 0; t < 50000; t++) {
    const a = shuffle_(people.slice());
    let ok = true;
    for (let i = 0; i < n; i++) {
      if (dep(a[i]) === dep(a[(i + 1) % n])) { ok = false; break; }
    }
    if (ok) return { chain: a, strict: true };
  }
  return { chain: shuffle_(people.slice()), strict: false };
}

function shuffle_(a) {
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function sendLetters_(chain) {
  let sent = 0;
  chain.forEach((giver, i) => {
    const r = chain[(i + 1) % chain.length];
    try {
      MailApp.sendEmail({
        to: giver.email,
        subject: '✉ Дед Мороз доверил тебе тайну',
        name: CONFIG.TITLE,
        htmlBody: envelopeLetter_(giver, r),
      });
      sent++;
    } catch (e) {}
  });
  return sent;
}

/* ───────────── письма ───────────── */

function frame_(inner) {
  return '<div style="background:#0d1b3d;padding:28px 12px;font-family:Georgia,\'Times New Roman\',serif">' +
    '<div style="max-width:520px;margin:0 auto;background:#fbf6ec;border-radius:14px;overflow:hidden;' +
    'border:1px solid #e3c98f;box-shadow:0 8px 30px rgba(0,0,0,.35)">' +
    '<div style="background:#b3242f;color:#fbf6ec;text-align:center;padding:18px 16px;font-size:22px;letter-spacing:1px">' +
    '❄ ' + esc_(CONFIG.TITLE) + ' ❄</div>' +
    '<div style="padding:26px 26px 18px;color:#2a2320;font-size:15px;line-height:1.55">' + inner + '</div>' +
    '<div style="padding:0 26px 22px;color:#8a6d3b;font-style:italic;text-align:right">' +
    'С волшебством,<br>' + esc_(CONFIG.SIGNATURE) + '</div></div></div>';
}

function confirmLetter_(p) {
  return frame_(
    '<p style="font-size:18px;margin:0 0 12px">' + esc_(p.name) + ', твоё письмо у Деда Мороза!</p>' +
    '<p>Ты в игре. <b>' + esc_(CONFIG.DRAW_DATE_TEXT) + '</b> придёт ещё одно письмо — в нём будет имя того, ' +
    'кому подарок готовишь ты.</p>' +
    '<p>Захочешь что-то поправить в анкете — просто заполни её ещё раз с той же почтой.</p>' +
    '<p style="color:#8a6d3b;font-size:13px">Если не найдёшь следующее письмо — загляни в «Спам» или «Промоакции».</p>');
}

function envelopeLetter_(g, r) {
  const block = (title, text) => text
    ? '<div style="margin:0 0 14px"><div style="color:#b3242f;font-size:13px;text-transform:uppercase;letter-spacing:1px">' +
      title + '</div><div style="white-space:pre-wrap">' + esc_(text) + '</div></div>'
    : '';
  return frame_(
    '<p style="font-size:18px;margin:0 0 10px">' + esc_(g.name) + ', Дед Мороз доверяет тебе тайну.</p>' +
    '<p style="margin:0 0 18px">В этом году ты — Тайный Дед Мороз для</p>' +
    '<div style="text-align:center;margin:0 0 22px;padding:18px;border:2px dashed #e3c98f;border-radius:12px;background:#fff">' +
    '<div style="font-size:26px;color:#0d1b3d">' + esc_(r.name) + '</div>' +
    '<div style="color:#8a6d3b;margin-top:4px">' + esc_(r.dept) + '</div></div>' +
    block('Мечтает о', r.wish) +
    block('Только не это', r.nope) +
    block('О себе по секрету', r.about) +
    '<div style="margin:18px 0 0;padding:14px 16px;background:#f2e6cc;border-radius:10px">' +
    '🎁 Бюджет: <b>' + esc_(CONFIG.BUDGET_TEXT) + '</b><br>' +
    '📅 Вручение: <b>' + esc_(CONFIG.GIFT_DAY_TEXT) + '</b>, ' + esc_(CONFIG.PLACE_TEXT) + '<br>' +
    '✍ Подпиши подарок — <i>кому</i>, но не <i>от кого</i>. И добавь открытку с пожеланием на год.</div>' +
    '<p style="margin:18px 0 0;text-align:center;color:#b3242f">Тсс… Никому ни слова до самого вручения 🤫</p>');
}

/* ───────────── служебное ───────────── */

function readPeople_() {
  const sh = sheet_(SHEET_PEOPLE, HEAD_PEOPLE);
  if (sh.getLastRow() < 2) return [];
  return sh.getRange(2, 1, sh.getLastRow() - 1, HEAD_PEOPLE.length).getValues()
    .filter(r => r[1] && r[3])
    .map(r => ({
      name: unsafe_(r[1]), dept: unsafe_(r[2]), email: String(r[3]).trim().toLowerCase(),
      wish: unsafe_(r[4]), nope: unsafe_(r[5]), about: unsafe_(r[6]),
    }));
}

function readPairs_() {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(SHEET_PAIRS);
  if (!sh || sh.getLastRow() < 2) return [];
  return sh.getRange(2, 1, sh.getLastRow() - 1, HEAD_PAIRS.length).getValues()
    .map(r => ({ giver: unsafe_(r[0]), email: String(r[1]).toLowerCase(), receiver: unsafe_(r[2]) }));
}

function sheet_(name, head) {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

function clean_(v, max) {
  return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);
}
// защита таблицы от «формул» в ответах
function safeCell_(v) { return (typeof v === 'string' && /^[=+\-@]/.test(v)) ? "'" + v : v; }
function unsafe_(v) { return String(v == null ? '' : v); }

function esc_(s) {
  return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
