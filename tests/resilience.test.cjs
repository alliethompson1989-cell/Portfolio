const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, '..', 'resilience-assessment.html'), 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
// Evaluate the actual scoring function without requiring a browser.
const start = script.indexOf('function assess(');
const end = script.indexOf("form.addEventListener('submit'", start);
const definitions = script.slice(0, script.indexOf('function renderFields'));
const assess = vm.runInNewContext(definitions + script.slice(start, end) + '\nassess');

const full = ['3', '3', '3', '3', '3'];
const passed = ['pass', 'pass', 'pass'];

test('complete evidence yields maximum maturity', () => {
    const result = assess(full, passed);
    assert.equal(result.score, '15 / 15');
    assert.match(result.status, /^Gates passed/);
    assert.equal(result.priorities.length, 0);
});

test('failed essential gate overrides maximum maturity', () => {
    const result = assess(full, ['pass', 'fail', 'pass']);
    assert.equal(result.score, '15 / 15');
    assert.match(result.status, /^FAIL/);
    assert.equal(result.priorities.length, 1);
});

test('unknown evidence is not treated as zero', () => {
    const result = assess(['', '3', '3', '3', '3'], passed);
    assert.equal(result.score, 'Incomplete');
    assert.match(result.status, /^NOT VERIFIED/);
});

test('unverified gate prevents a passing assessment', () => {
    assert.match(assess(full, ['pass', '', 'pass']).status, /^NOT VERIFIED/);
});

test('zero is valid evidence and failure overrides incomplete evidence', () => {
    assert.equal(assess(['0', '0', '0', '0', '0'], passed).score, '0 / 15');
    assert.match(assess(['', '3', '3', '3', '3'], ['fail', '', 'pass']).status, /^FAIL/);
});
