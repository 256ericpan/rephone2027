// Standard Node only. Exercise the same pure functions shipped in the offline page.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {Script, runInNewContext} from 'node:vm';

const read = name => readFileSync(new URL('../' + name, import.meta.url), 'utf8');
const html = read('index.html');
const script = html.split('<script>')[1].split('</script>')[0];
new Script(script);
const {packs} = JSON.parse(read('hardware/packs.json'));
const names = ['tests', 'rebot', 'field', ...packs.map(p => p.id.toLowerCase())];
const SC = Object.fromEntries(names.map(k => [k, true]));
const functions = ['evaluate', 'readRule', 'ruleData'].map(name => {
  const start = script.indexOf('function ' + name + '(');
  assert(start >= 0, name);
  return script.slice(start, script.indexOf('\n  }', start) + 4);
}).join('\n');
const ctx = {SC, own: Object.hasOwn};
runInNewContext(functions, ctx);
let tests = 0;
for (const scenario of names)
  for (const missing of [false, true])
    for (const quiet of [false, true])
      for (const threshold of [1, 2, 3])
        for (const count of [0, 1, 2, 3]) {
          ctx.sim = {scenario, count, threshold, quiet, missing, email:'local only'};
          const data = ctx.ruleData();
          assert(!('email' in data));
          const state = ctx.readRule(JSON.parse(JSON.stringify(data)));
          const expected = missing ? 'UNKNOWN' : count < threshold ? 'LOG' : quiet ? 'DIGEST' : 'CALL';
          assert.equal(ctx.evaluate(state).code, expected);
          tests++;
        }
for (const bad of [{count:-1}, {count:4}, {count:1.1}, {threshold:0}, {threshold:4},
                   {format:'rephone-expcard/1'}, {scenario:'__proto__'}, {scenario:['tests']},
                   {missing:0}, {quiet:'false'}]) {
  assert.throws(() => ctx.readRule({...ctx.ruleData(), ...bad}));
}
const ids = Array.from(html.matchAll(/\sid="([^"]+)"/g), m => m[1]);
assert.equal(ids.length, new Set(ids).size, 'duplicate HTML ids');
for (const [,id] of html.matchAll(/(?:href="#|aria-controls="|for=")([^"]+)"/g))
  assert(ids.includes(id), id);
for (const p of packs) {
  assert(ids.includes('card-' + p.id));
  ctx.readRule({...ctx.ruleData(), scenario:p.id.toLowerCase(), ...p.rule});
  for (const file of ['README.md','README_zh.md']) {
    const md = read(file);
    assert(md.includes('hardware/README.md#' + p.id.toLowerCase()));
    assert(md.includes('?pack=' + p.id + '#backpacks'));
  }
}
console.log(tests + ' rule cases + JSON validation, anchors and catalog links passed.');
