"""Render public backpack data into static, offline-friendly pages and a BOM."""
import argparse
import csv
import io
import json
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/256ericpan/rephone2027'
SITE = 'https://256ericpan.github.io/rephone2027/'
DATA = json.loads((ROOT / 'hardware/packs.json').read_text(encoding='utf-8'))
PARTS = DATA['parts']
PACKS = DATA['packs']
BEGIN, END = '<!-- AUTO:BEGIN -->', '<!-- AUTO:END -->'
FIELDS = [('spec', '器件'), ('power', '供电'), ('fit', '安装'), ('extra', '配套'), ('logic', '事件'), ('test', '验收')]


def parts(p):
    for key, count in p['parts'].items():
        part = PARTS[key]
        yield f"{count} × {part['name']} · {part['sku']}", part['url']


def catalog():
    out = [' | '.join(['| Build', 'Bench goal |']), '| --- | --- |']
    for p in PACKS:
        out.append(f"| [{p['id']}](#{p['id'].lower()}) | {p['summary']} |")
    for p in PACKS:
        pid = p['id']
        links = ' · '.join(f'[{n}]({u})' for n, u in parts(p))
        refs = ' · '.join(f'[{n}]({u})' for n, u in p['refs'].items())
        out += ['', f'## {pid}', '', f"**{p['name']} · {p['priority']}**　{p['task']}",
                '', links, '', '`' + p['route'] + '`', '', '| 项目 | A0 |', '| --- | --- |']
        out += [f'| {label} | {p[key]} |' for key, label in FIELDS]
        out += ['', f'[试一条规则]({SITE}?pack={pid}#backpacks) · {refs} · [返回选型](#接口与试装)']
    return '\n'.join(out)


def bom():
    buf = io.StringIO()
    rows = csv.writer(buf, lineterminator='\n')
    rows.writerow(['revision', 'pack', 'priority', 'role', 'qty', 'sku', 'part', 'source', 'status'])
    for p in PACKS:
        for key, count in p['parts'].items():
            part = PARTS[key]
            role = {'s3': 'bridge', 'c3': 'bridge', 'station': 'external station',
                    'cam': 'CSI camera'}.get(key, 'module')
            def row(kind, qty):
                rows.writerow([DATA['revision'], p['id'], p['priority'], kind, qty,
                               part['sku'], part['name'], part['url'], 'proposed'])
            row(role, count)
            if key == 'radio':
                row('external peer', 1)
    return buf.getvalue()


def decks():
    buttons, cards = [], []
    for i, p in enumerate(PACKS, 1):
        pid = p['id']
        buttons.append(f'<button type="button" data-pack="{pid}" aria-controls="card-{pid}" '
                       f'aria-pressed="{str(i == 1).lower()}"><small>{i:02} / {pid}</small>{esc(p["name"])}</button>')
        components = ''.join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for label, url in parts(p))
        refs = ' · '.join(f'<a href="{esc(url)}">{esc(name)}</a>' for name, url in p['refs'].items())
        rows = '\n'.join(f'<div><dt>{label}</dt><dd>{esc(p[key])}</dd></div>' for key, label in FIELDS)
        rule = esc(json.dumps(p['rule'], ensure_ascii=False))
        cards.append(f"""<article class="pack-card" id="card-{pid}" data-rule="{rule}">
  <div class="pack-info">
    <span class="mono">{pid} / {p['priority']} · {p['category']}</span>
    <h3>{esc(p['task'])}</h3>
    <ul>{components}</ul>
    <p class="wire mono">{esc(p['route'])}</p>
    <button type="button" class="btn primary try-pack" data-try="{pid}">用这组样例试规则 ↓</button>
    <a class="pack-url" href="{SITE}?pack={pid}#backpacks">本款链接 ↗</a>
  </div>
  <div class="pack-details">
    <dl>{rows}</dl>
    <div class="ref">{refs} · <a href="{REPO}/blob/main/hardware/README.md#{pid.lower()}">GitHub 卡片 ↗</a></div>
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
    assert all(len(v['sku']) == 9 and v['sku'].isdigit() for v in PARTS.values())
    assert all(v['url'].startswith(('https://www.seeedstudio.com/', 'https://wiki.seeedstudio.com/'))
               for v in PARTS.values())
    doc, page = ROOT / 'hardware/README.md', ROOT / 'index.html'
    files = {ROOT / 'hardware/BOM.csv': bom(), doc: replace(doc, catalog()), page: replace(page, decks())}
    for path, content in files.items():
        if check:
            if content != path.read_text(encoding='utf-8'):
                raise SystemExit(f'Out of sync: {path.name}')
        else:
            path.write_bytes(content.encode('utf-8'))
    print(f'{len(PACKS)} packs, {len(PARTS)} unique parts')


if __name__ == '__main__':
    main()
