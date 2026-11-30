import { test } from 'node:test';
import assert from 'node:assert/strict';
import { rankSuggestions } from '../../web/js/suggest.js';

const values = ['stage 2027', 'finance', 'banque', 'stage', 'césure stage'];

test('an empty query lists every value, in order', () => {
  assert.deepEqual(rankSuggestions(values, '  '), values);
});

test('values containing the query, prefix matches first, case ignored', () => {
  assert.deepEqual(rankSuggestions(values, 'STAGE'), ['stage', 'stage 2027', 'césure stage']);
  assert.deepEqual(rankSuggestions(values, 'an'), ['banque', 'finance']);
  assert.deepEqual(rankSuggestions(values, 'xyz'), []);
});
