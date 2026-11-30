// A day field that looks the same in every browser and theme: a text field
// that reads "Mon 28 Dec 2026" and accepts typing ("28/12", "2026-12-28",
// "today", "tomorrow", "+3"), and a button opening a month calendar in a
// popover (a sheet on phones). The value is an ISO day, or '' when empty.

import { h, icon } from './dom.js';

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const WEEKDAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

const pad = (n) => String(n).padStart(2, '0');
const iso = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const fromIso = (s) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const valid = (y, m, d) => { const x = new Date(y, m - 1, d); return x.getFullYear() === y && x.getMonth() === m - 1 && x.getDate() === d; };

/** "Mon 28 Dec 2026" (the year only when it is not this one's). */
export function dayText(day, today = iso(new Date())) {
  if (!day) return '';
  const d = fromIso(day);
  const text = `${WEEKDAYS[d.getDay()]} ${d.getDate()} ${MONTHS[d.getMonth()].slice(0, 3)}`;
  return day.slice(0, 4) === today.slice(0, 4) ? text : `${text} ${day.slice(0, 4)}`;
}

/**
 * Reads a typed day: ISO, d/m or d/m/y (also with - or .), "today",
 * "tomorrow", "+N" days, or what dayText writes. A day without a year is the
 * next one to come. Returns an ISO day, or null when it is not a day.
 */
export function parseDay(text, today = iso(new Date())) {
  const t = text.trim().toLowerCase();
  if (!t) return null;
  const base = fromIso(today);
  const add = (n) => { const d = new Date(base); d.setDate(d.getDate() + n); return iso(d); };
  if (t === 'today' || t === "aujourd'hui") return today;
  if (t === 'tomorrow' || t === 'demain') return add(1);
  let m = t.match(/^\+(\d{1,3})$/);
  if (m) return add(Number(m[1]));
  m = t.match(/^(\d{4})-(\d{1,2})-(\d{1,2})$/);
  if (m) return valid(+m[1], +m[2], +m[3]) ? iso(new Date(+m[1], +m[2] - 1, +m[3])) : null;
  m = t.match(/^(\d{1,2})[/.-](\d{1,2})(?:[/.-](\d{2,4}))?$/);
  let day; let month; let year = null;
  if (m) {
    [day, month] = [+m[1], +m[2]];
    if (m[3]) year = m[3].length === 2 ? 2000 + +m[3] : +m[3];
  } else {
    m = t.match(/^(?:[a-z]{3,}\.?\s+)?(\d{1,2})\s+([a-zéû]{3,})\.?(?:\s+(\d{4}))?$/);
    if (!m) return null;
    const k = MONTHS.findIndex((name) => name.toLowerCase().startsWith(m[2].slice(0, 3)));
    const fr = ['jan', 'fév', 'mar', 'avr', 'mai', 'jui', 'jui', 'aoû', 'sep', 'oct', 'nov', 'déc'].indexOf(m[2].slice(0, 3));
    if (k < 0 && fr < 0) return null;
    [day, month] = [+m[1], (k >= 0 ? k : fr) + 1];
    if (m[3]) year = +m[3];
  }
  if (year === null) {
    year = base.getFullYear();
    if (iso(new Date(year, month - 1, day)) < today) year++;
  }
  return valid(year, month, day) ? iso(new Date(year, month - 1, day)) : null;
}

/**
 * dateField({ value, onChange, optional, placeholder, label }) → { el, input,
 * value }. Typing is read on Enter or when the field is left; ↑ / ↓ move by a
 * day. `optional` lets the field be emptied ("Clear" in the calendar).
 */
export function dateField({ value = '', onChange, optional = true, placeholder = 'No date', label = 'Day' } = {}) {
  let day = value || '';
  const input = h('input', { class: 'input date-input', value: dayText(day), placeholder, autocomplete: 'off', spellcheck: false, attrs: { 'aria-label': label } });
  const set = (next, notify = true) => {
    const changed = next !== day;
    day = next;
    input.value = dayText(day);
    input.classList.remove('invalid');
    if (changed && notify) onChange?.(day);
  };
  const commit = () => {
    if (!input.value.trim()) return optional ? set('') : set(day);
    const parsed = parseDay(input.value);
    if (parsed) set(parsed);
    else input.classList.add('invalid');
  };
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') { e.preventDefault(); commit(); }
    if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
      e.preventDefault();
      const d = fromIso(day || iso(new Date()));
      d.setDate(d.getDate() + (e.key === 'ArrowUp' ? -1 : 1));
      set(iso(d));
    }
  });
  input.addEventListener('blur', commit);
  const button = h('button', {
    type: 'button', class: 'icon-button date-button', title: 'Pick a day', attrs: { 'aria-label': 'Pick a day' },
    // overlay.js needs a browser: loaded on first use, so parseDay runs in Node.
    onclick: async () => {
      const { openPopover, closePopover } = await import('./overlay.js');
      openPopover(el, monthCalendar(day, (picked) => { set(picked); closePopover(); input.focus(); }, optional),
        { title: label, className: 'date-popover' });
    },
  }, icon('calendar'));
  const el = h('span', { class: 'date-field' }, input, button);
  return {
    el,
    input,
    get value() {
      // A day typed but not yet read (the form is sent with Enter).
      if (input.value.trim() && dayText(day) !== input.value) commit();
      return day;
    },
    set value(next) { set(next || '', false); },
  };
}

/** Month grid, Monday first; onPick(iso | ''). */
export function monthCalendar(selected, onPick, optional = true) {
  const today = iso(new Date());
  const start = fromIso(selected || today);
  let year = start.getFullYear();
  let month = start.getMonth();
  const title = h('span', { class: 'cal-title' });
  const grid = h('div', { class: 'cal-grid', attrs: { role: 'grid' } });
  const render = () => {
    title.textContent = `${MONTHS[month]} ${year}`;
    const offset = (new Date(year, month, 1).getDay() + 6) % 7;
    const cells = [];
    for (let i = 0; i < 42; i++) {
      const d = new Date(year, month, 1 - offset + i);
      const day = iso(d);
      cells.push(h('button', {
        type: 'button',
        class: ['cal-day', d.getMonth() !== month && 'outside', day === today && 'today', day === selected && 'selected'],
        attrs: { 'aria-label': dayText(day, today), 'aria-pressed': String(day === selected) },
        onclick: () => onPick(day),
      }, String(d.getDate())));
    }
    grid.replaceChildren(...['M', 'T', 'W', 'T', 'F', 'S', 'S'].map((l) => h('span', { class: 'cal-weekday' }, l)), ...cells);
  };
  const shift = (n) => { month += n; year += Math.floor(month / 12); month = ((month % 12) + 12) % 12; render(); };
  render();
  return h('div', { class: 'cal' },
    h('div', { class: 'cal-head' },
      title,
      h('span', { class: 'cal-nav' },
        h('button', { type: 'button', class: 'icon-button', title: 'Previous month', attrs: { 'aria-label': 'Previous month' }, onclick: () => shift(-1) }, icon('chevronLeft')),
        h('button', { type: 'button', class: 'icon-button', title: 'Next month', attrs: { 'aria-label': 'Next month' }, onclick: () => shift(1) }, icon('chevronRight')))),
    grid,
    h('div', { class: 'cal-foot' },
      optional ? h('button', { type: 'button', class: 'button', onclick: () => onPick('') }, 'Clear') : h('span'),
      h('button', { type: 'button', class: 'button', onclick: () => onPick(today) }, 'Today')));
}
