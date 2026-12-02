import json
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote


PREVIEW_CSS = """<style>
.pages-preview { display:grid; grid-template-columns: minmax(10rem, 16rem) minmax(0, 1fr); gap:1.5rem; margin:1.25rem auto; width:calc(100% - 2rem); max-width:106rem }
.pages-preview nav { display:grid; align-self:start; gap:.5rem; padding:1rem; border:1px solid #d7d3c8; border-radius:.35rem }
.pages-preview #\\/links, .pages-preview:has(#\\/links:target) #\\/blogs { display:none }
.pages-preview #\\/links:target { display:block }
.pages-preview h1 { margin:0 0 .5rem }
.pages-preview-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr)); gap:1rem; align-items:stretch }
.pages-preview-card { min-height:8rem; padding:1rem; border:1px solid #d7d3c8; border-radius:.35rem; background:var(--paper,#faf8f0); overflow-wrap:anywhere }
.pages-preview-card a { color:inherit }
.pages-preview-card p { margin:.5rem 0 0 }
@media (max-width: 48rem) { .pages-preview { grid-template-columns:minmax(0,1fr) } .pages-preview nav { grid-template-columns:repeat(2,1fr) } }
</style>"""


def preview_section(route, heading, entries):
    cards = []
    # Stable ordering matches the public workspace: date descending, then catalog order.
    for _, record in sorted(entries, key=lambda entry: entry[0], reverse=True)[:24]:
        href = '#/record/' + quote(record['id'], safe='')
        title = escape(record['title'])
        tags = ' · '.join(escape(tag) for tag in record['tags'][:3])
        metadata = f'<p>{tags}</p>' if tags else ''
        cards.append(f'<article class="pages-preview-card"><a href="{href}">{title}</a>{metadata}</article>')
    grid = '<div class="pages-preview-grid">' + ''.join(cards) + '</div>' if cards else '<p>还没有公开内容</p>'
    return f'<section id="/{route}"><h1>{heading}</h1><p>{len(entries)} 条</p>{grid}</section>'


def prerender(output):
    # Read only the validated public artifact, never the source notes.
    catalog = json.loads((output / 'workspace.json').read_text(encoding='utf-8'))
    entries = {'article': [], 'link': []}
    for month in catalog['months']:
        records = json.loads((output / month).read_text(encoding='utf-8'))
        for record in records:
            kind = record['kind']
            date = record['date'] if kind == 'article' else month[6:13].replace('/', '-') + '-01'
            entries[kind].append((date, record))

    blogs = preview_section('blogs', '博客', entries['article'])
    links = preview_section('links', '收藏', entries['link'])
    preview = f'''<div class="app-shell">
      <header class="app-header"><a class="brand" href="#/blogs">懒记<span>.</span></a><span class="readonly-label">只读</span></header>
      <main class="main-workspace" aria-label="公开笔记">
        <div class="pages-preview">
          <nav aria-label="分类"><a href="#/blogs">博客</a><a href="#/links">收藏</a></nav>
          {blogs}{links}
        </div>
      </main>
    </div>'''
    path = output / 'index.html'
    html = path.read_text(encoding='utf-8')
    mount = '<div id="app"></div>'
    if html.count(mount) != 1 or html.count('</head>') != 1:
        raise SystemExit('Unexpected LazyNote HTML shell')
    html = html.replace(mount, f'<div id="app">{preview}</div>', 1)
    hints = '<link rel="preload" href="./workspace.json" as="fetch" crossorigin>'
    path.write_text(html.replace('</head>', f'{hints}\n{PREVIEW_CSS}\n</head>', 1), encoding='utf-8')


if __name__ == '__main__':
    prerender(Path(sys.argv[1]))
