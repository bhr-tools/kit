import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parseDay, dayText } from '../../web/js/datefield.js';

const today = '2026-11-30';

test('typed days', () => {
  assert.equal(parseDay('2026-12-28', today), '2026-12-28');
  assert.equal(parseDay('28/12', today), '2026-12-28');
  assert.equal(parseDay('3/1', today), '2027-01-03'); // the next one to come
  assert.equal(parseDay('3.1.27', today), '2027-01-03');
  assert.equal(parseDay('today', today), today);
  assert.equal(parseDay('demain', today), '2026-12-01');
  assert.equal(parseDay('+3', today), '2026-12-03');
  assert.equal(parseDay('28 dec', today), '2026-12-28');
  assert.equal(parseDay('15 janv.', today), '2027-01-15');
  assert.equal(parseDay('Mon 28 Dec', today), '2026-12-28');
  assert.equal(parseDay('31/2', today), null);
  assert.equal(parseDay('soon', today), null);
});

test('what dayText writes reads back', () => {
  assert.equal(dayText('2026-12-28', today), 'Mon 28 Dec');
  assert.equal(dayText('2027-01-15', today), 'Fri 15 Jan 2027');
  for (const d of ['2026-12-28', '2027-01-15', '2028-02-29']) assert.equal(parseDay(dayText(d, today), today), d);
});

test('typed times', async () => {
  const { parseTime, clockText, durationLabel } = await import('../../web/js/datefield.js');
  assert.equal(parseTime('9'), 540);
  assert.equal(parseTime('9h30'), 570);
  assert.equal(parseTime('930'), 570);
  assert.equal(parseTime('2pm'), 840);
  assert.equal(parseTime('25'), null);
  assert.equal(clockText(1500), '01:00');
  assert.equal(clockText(null), '');
  assert.equal(durationLabel(105), '1h45');
});

test('weekdays and past days', () => {
  // 2026-11-30 is a Monday.
  assert.equal(parseDay('fri', today), '2026-12-04');
  assert.equal(parseDay('vendredi', today), '2026-12-04');
  assert.equal(parseDay('monday', today), '2026-12-07');
  assert.equal(parseDay('fri', today, { past: true }), '2026-11-27');
  assert.equal(parseDay('hier', today), '2026-11-29');
  assert.equal(parseDay('22/10', today), '2027-10-22');
  assert.equal(parseDay('22/10', today, { past: true }), '2026-10-22');
  assert.equal(parseDay('Thu 22 Oct', today, { past: true }), '2026-10-22');
  assert.equal(parseDay('mar', today), '2026-12-01'); // mardi
  assert.equal(parseDay('mars', today), null); // a month, not a day
});
