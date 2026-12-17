// Tests of the Python card kit through its command line: the samples lint clean, the
// brand comes only from the local config, a bad config fails loudly, and the posting
// script stops before any call when no flow is set. Python 3 must be on the path.
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const here = import.meta.dirname;
const plugin = join(here, '..');

function findPython() {
  for (const cmd of ['python3', 'python']) {
    const r = spawnSync(cmd, ['--version'], { encoding: 'utf8' });
    if (r.status === 0 && /Python 3\./.test(`${r.stdout}${r.stderr}`)) return cmd;
  }
  return null;
}
const python = findPython();

function py(args, configPath, extraEnv = {}) {
  assert.ok(python, 'Python 3 is not on the path. The card kit needs it.');
  const env = { ...process.env, TEAMS_CARD_CONFIG: configPath, ...extraEnv };
  delete env.TEAMS_CARD_FLOW_ENVIRONMENT;
  delete env.TEAMS_CARD_FLOW_ID;
  Object.assign(env, extraEnv);
  return spawnSync(python, args, { encoding: 'utf8', env });
}

const tmp = () => mkdtempSync(join(tmpdir(), 'teams-card-'));
const samples = ['update', 'decision_request', 'approval', 'status_digest', 'alert', 'metric_summary'];

test('cards: with no config, the six samples lint clean and carry no brand band', () => {
  const dir = tmp();
  const none = join(dir, 'missing.json');
  const r = py([join(here, 'patterns.py'), join(dir, 'out')], none);
  assert.equal(r.status, 0, r.stderr);
  for (const name of samples) {
    const file = join(dir, 'out', `${name}.json`);
    const lint = py([join(here, 'cardkit.py'), 'lint', file], none);
    assert.equal(lint.status, 0, `${name}: ${lint.stdout}${lint.stderr}`);
    const first = JSON.parse(readFileSync(file, 'utf8')).body[0];
    assert.notEqual(first.bleed, true, `${name} has a brand band with no brand in the config`);
  }
});

test('cards: a brand color in the config gives a band as the first element', () => {
  const dir = tmp();
  const config = join(dir, 'config.json');
  writeFileSync(config, JSON.stringify({ brand: { color: '#2B6CB0' } }));
  const r = py([join(here, 'patterns.py'), join(dir, 'out')], config);
  assert.equal(r.status, 0, r.stderr);
  const card = JSON.parse(readFileSync(join(dir, 'out', 'update.json'), 'utf8'));
  assert.equal(card.body[0].bleed, true);
  assert.match(card.body[0].backgroundImage.url, /^data:image\/png;base64,/);
  const lint = py([join(here, 'cardkit.py'), 'lint', join(dir, 'out', 'update.json')], config);
  assert.equal(lint.status, 0, lint.stdout);
});

test('cards: a brand color that is not hex fails and names brand.color', () => {
  const dir = tmp();
  const config = join(dir, 'config.json');
  writeFileSync(config, JSON.stringify({ brand: { color: 'blue' } }));
  const r = py([join(here, 'patterns.py'), join(dir, 'out')], config);
  assert.notEqual(r.status, 0);
  assert.match(r.stderr, /brand\.color/);
});

test('cards: a logo that does not exist fails and names the file', () => {
  const dir = tmp();
  const config = join(dir, 'config.json');
  writeFileSync(config, JSON.stringify({ brand: { color: '#2B6CB0', logo: 'nope.png', logo_alt: 'X' } }));
  const r = py([join(here, 'patterns.py'), join(dir, 'out')], config);
  assert.notEqual(r.status, 0);
  assert.match(r.stderr, /nope\.png/);
});

test('post: with no flow set, a dry run stops with the setup message before any call', () => {
  const dir = tmp();
  const card = join(dir, 'card.json');
  writeFileSync(card, JSON.stringify({ type: 'AdaptiveCard', body: [] }));
  const r = py([join(here, 'post_card.py'), card, '--chat', '48:notes', '--dry-run'], join(dir, 'missing.json'));
  assert.equal(r.status, 1);
  assert.match(r.stderr, /No card flow is set/);
  assert.match(r.stderr, /TEAMS_CARD_FLOW_ENVIRONMENT/);
  assert.doesNotMatch(r.stdout, /card size|dry run/);
});

test('post: --chat has no default', () => {
  const dir = tmp();
  const card = join(dir, 'card.json');
  writeFileSync(card, JSON.stringify({ type: 'AdaptiveCard', body: [] }));
  const r = py([join(here, 'post_card.py'), card, '--dry-run'], join(dir, 'missing.json'));
  assert.notEqual(r.status, 0);
  assert.match(r.stderr, /--chat/);
});

test('plugin: no file names a path on one computer', () => {
  const found = [];
  const walk = (d) => {
    for (const name of readdirSync(d)) {
      if (name === 'results' || name === '__pycache__') continue;
      const p = join(d, name);
      if (statSync(p).isDirectory()) walk(p);
      else if (/\.(md|py|json|yaml)$/.test(name)) {
        const text = readFileSync(p, 'utf8');
        if (/\/Users\/|\/home\/[a-z]|\.claude\/skills\/teams-card-design/.test(text)) found.push(p);
      }
    }
  };
  walk(plugin);
  assert.deepEqual(found, []);
});
