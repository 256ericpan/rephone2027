// Run with Node, no runtime dependencies.
import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';
import {Script} from 'node:vm';

const base = new URL('../', import.meta.url);
const read = name => readFileSync(new URL(name, base), 'utf8');
const page = read('index.html');
const {packs} = JSON.parse(read('hardware/packs.json'));
const notes = read('hardware/README.md');
const ids = Array.from(page.matchAll(/\sid="([^"]+)"/g), m => m[1]);
new Script(page.split('<script>')[1].split('</script>')[0]);
assert.equal(ids.length, new Set(ids).size);
for (const [,id] of page.matchAll(/(?:href="#|aria-controls="|aria-labelledby="|for=")([^"]+)"/g)) {
  assert(ids.includes(id), id);
}
for (const [,id] of page.matchAll(/\bel\('([^']+)'\)/g)) assert(ids.includes(id),id);
for (const [,src] of page.matchAll(/(?:src|href)="((?:assets|hardware)\/[^"]+)"/g)) {
  assert(existsSync(new URL(src, base)), src);
}
assert.equal(packs.length,8);
assert.equal(new Set(packs.map(p => p.id)).size, packs.length);
for (const p of packs) {
  const id = p.id;
  const size = p.size_mm.join(' × ') + ' mm';
  assert(ids.includes('card-' + id));
  assert(page.includes('data-choose="' + id + '"'));
  assert(notes.includes('## ' + id + '\n'));
  assert(notes.includes(size));
  assert(read('assets/packs/' + id + '.svg').includes(size));
  assert(read('assets/backpacks.svg').includes('>' + id + '<'));
  assert(read('hardware/dimensions.csv').includes([id, ...p.size_mm].join(',')));
}
for (const file of ['README.md','README_zh.md']) {
  const md = read(file);
  assert.equal((md.match(/img\.shields\.io/g) || []).length,5);
  for (const [,anchor] of md.matchAll(/\]\(#([^)]+)\)/g)) {
    assert(md.includes('id="' + anchor + '"'),anchor);
  }
  for (const p of packs) assert(md.includes('hardware/README.md#' + p.id.toLowerCase()));
}
console.log('Bilingual navigation, page anchors, eight backpack drawings and dimensions passed.');
