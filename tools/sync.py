"""Render A1 concept drawings, comparison sheet and bilingual entry points."""
import argparse
import csv
import io
import json
from html import escape as esc
from pathlib import Path

from draw import svg

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/256ericpan/rephone2027'
SITE = 'https://256ericpan.github.io/rephone2027/'
DATA = json.loads((ROOT / 'hardware/packs.json').read_text(encoding='utf-8'))
PACKS = DATA['packs']
BEGIN, END = '<!-- AUTO:BEGIN -->', '<!-- AUTO:END -->'
FIELDS = [('output', '记录'), ('reference', '参数参考'), ('outline', '外形构想'),
          ('module', '定制模组'), ('verification', '首轮验证')]


def size(p):
    return ' × '.join(map(str, p['size_mm'])) + ' mm'


def catalog():
    out = ['', '| Backpack | Proposed dimensions | Design direction |', '| --- | --- | --- |']
    for p in PACKS:
        out.append(f"| [{p['id']}](#{p['id'].lower()}) | {size(p)} | {p['english']} |")
    for p in PACKS:
        pid = p['id']
        out += ['', f'## {pid}', '', f"**{p['name']}**　{p['scene']}", '',
                f"![{pid} concept](../assets/packs/{pid}.svg)", '',
                '| 项目 | A1 设计假设 |', '| --- | --- |', f'| 预估外形 | {size(p)} |']
        out += [f'| {label} | {p[key]} |' for key, label in FIELDS]
        out += ['', f'[查看外形]({SITE}?pack={pid}#backpacks) · [返回对照表](#共用结构)']
    return '\n'.join(out) + '\n'


def dimensions():
    buf = io.StringIO()
    rows = csv.writer(buf, lineterminator='\n')
    rows.writerow(['revision', 'backpack', 'width_mm', 'height_mm', 'max_depth_mm',
                   'design_reference', 'status'])
    for p in PACKS:
        rows.writerow([DATA['revision'], p['id'], *p['size_mm'], p['english'], 'concept only'])
    return buf.getvalue()


def decks():
    buttons, cards = [], []
    for i, p in enumerate(PACKS, 1):
        pid = p['id']
        buttons.append(f'<button type="button" data-pack="{pid}" aria-controls="card-{pid}" '
                       f'aria-pressed="{str(i == 1).lower()}"><small>{i:02} / {pid}</small>{esc(p["name"])}</button>')
        cards.append(f"""<article class="pack-card" id="card-{pid}" data-name="{esc(p['name'])}">
  <figure>
    <img src="assets/packs/{pid}.svg" width="336" height="318" alt="{pid} 背视和侧视草图，{size(p)}">
    <figcaption>背视与侧视 · 外形假设，待试装</figcaption>
  </figure>
  <div class="pack-info">
    <p class="kicker">{pid} · {esc(p['name'])}</p>
    <h3>{esc(p['scene'])}</h3>
    <p>{esc(p['output'])}</p>
    <p>{esc(p['outline'])}</p>
    <details><summary>参数参考与验证方法</summary>
      <p>{esc(p['reference'])}</p><p>{esc(p['verification'])}</p>
    </details>
    <div class="pack-actions">
      <button type="button" class="btn primary" data-choose="{pid}">用这款写实验卡 ↓</button>
      <a href="{REPO}/blob/main/hardware/README.md#{pid.lower()}">设计说明 ↗</a>
      <a href="{SITE}?pack={pid}#backpacks">本款链接</a>
    </div>
  </div>
</article>""")
    return ('<div class="pack-switch" role="group" aria-label="选择背包">\n' + '\n'.join(buttons)
            + '\n</div>\n<div id="deck">\n' + '\n'.join(cards) + '\n</div>')


def replace(path, body):
    current = path.read_text(encoding='utf-8')
    start, tail = current.split(BEGIN)
    _, finish = tail.split(END)
    return start + BEGIN + '\n' + body + '\n' + END + finish


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    assert len({p['id'] for p in PACKS}) == len(PACKS)
    assert all(len(p['size_mm']) == 3 and min(p['size_mm']) > 0 for p in PACKS)
    doc, page = ROOT / 'hardware/README.md', ROOT / 'index.html'
    files = {ROOT / 'hardware/dimensions.csv': dimensions(), doc: replace(doc, catalog()),
             page: replace(page, decks()), ROOT / 'assets/backpacks.svg': svg(PACKS)}
    for p in PACKS:
        files[ROOT / 'assets/packs' / (p['id'] + '.svg')] = svg([p])
    for path, content in files.items():
        if check:
            if content != path.read_text(encoding='utf-8'):
                raise SystemExit(f'Out of sync: {path.name}')
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(content.encode('utf-8'))
    print(f'{len(PACKS)} custom backpack concepts verified')


if __name__ == '__main__':
    main()
