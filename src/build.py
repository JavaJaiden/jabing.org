"""Builds docs/index.html, the Jabing site (GitHub Pages serves the docs folder), from src/template.html and the shared project list.

The docs folder is self-contained: the pictures it uses are copied into docs/assets/work/.
Run:  python src/build.py
"""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, 'docs')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from projects import PROJECTS, SERVICES, STEPS, EMAIL, esc, fill  # noqa: E402
from PIL import Image  # noqa: E402

BY = {p['slug']: p for p in PROJECTS}
# Order of the "Our work" cards, as the user set it.
WORK_ORDER = ['baltimore-dynamics', 'nexus', 'notestudo', 'metal-men', 'hvac-t', 'stem-space',
              'narb', 'erinys', 'surety', 'starlarp']
assert sorted(WORK_ORDER) == sorted(BY), 'WORK_ORDER must list every project once'


def pic(slug, view):
    """Copy a screenshot into the site and return (src, width, height)."""
    name = f'{slug}-{view}.webp'
    src = os.path.join(ROOT, 'assets', 'shots', name)
    dst_dir = os.path.join(SITE, 'assets', 'work')
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copy2(src, os.path.join(dst_dir, name))
    w, h = Image.open(src).size
    return f'assets/work/{name}', w, h


def img(slug, view, cls='', alt='', lazy=True):
    src, w, h = pic(slug, view)
    c = f' class="{cls}"' if cls else ''
    load = ' loading="lazy" decoding="async"' if lazy else ''
    return f'<img{c} src="{src}" alt="{esc(alt)}" width="{w}" height="{h}"{load}>'


def svg(paths, cls='ic', box='0 0 24 24'):
    return f'<svg class="{cls}" viewBox="{box}" aria-hidden="true">{paths}</svg>'


ICON = {
    'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    'bolt': '<path d="M13.5 2.5 5.5 13.5h6l-1 8 8-11h-6z"/>',
    'key': '<circle cx="8" cy="15.5" r="4.5"/><path d="m11.3 12.2 8.7-8.7M17 6.5l2.5 2.5M14.5 9l2 2"/>',
    'check': '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    'tool': '<path d="M15 4.5a4.5 4.5 0 0 0 4.9 6.2L11 19.6a2.2 2.2 0 0 1-3.1-3.1l8.9-8.9A4.5 4.5 0 0 1 15 4.5z"/>',
    'browser': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M6.5 6.5h.01M9.5 6.5h.01"/>',
    'move': '<rect x="3" y="6" width="7" height="12" rx="1.5"/><path d="M13 12h8M17.5 8.5 21 12l-3.5 3.5"/>',
    'product': '<rect x="3" y="5" width="13" height="11" rx="2"/><rect x="15" y="9" width="6" height="11" rx="1.5"/>',
    'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    'chat': '<path d="M4 5h16v11H9.5L4 20z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/>',
    'three': '<rect x="3" y="5" width="5" height="14" rx="1"/><rect x="9.5" y="5" width="5" height="14" rx="1"/><rect x="16" y="5" width="5" height="14" rx="1"/>',
    'code': '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'chev': '<path d="m9 5 7 7-7 7"/>',
    'tick': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
CORNER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4v10h14"/><path d="m15 10 4 4-4 4"/></svg>'
MARK = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="12.5"/><path d="M19 10v8.5a4 4 0 0 1-8 0"/></svg>'

STRIP = [('phone', 'Designed for phones first'), ('bolt', 'Fast, hand-built pages'), ('key', 'A site you own'),
         ('check', 'Every page checked before launch'), ('layers', 'Redesigns that keep every page'),
         ('tool', 'Updates after launch')]

# Per service: icon, tags, the site shown beside it (None: a list instead), and true extra facts about that site.
SERVICE_EXTRA = {
    'New websites': ('browser', ['Business sites', 'Phone first', 'Hand-built'], 'metal-men'),
    'Redesigns': ('layers', ['Every page kept', 'Nonprofits', 'Businesses'], 'stem-space'),
    'Moving off site builders': ('move', ['Wix', 'Weebly', 'Framer', 'Squarespace'], 'narb'),
    'Product sites and web apps': ('product', ['Startups', 'Web apps', 'Launch pages'], 'hvac-t'),
    'Looking after it': ('tool', ['Updates', 'Fixes', 'New pages'], None),
}
EXTRA_FACTS = {'narb': [('Moved from:', 'Framer')], 'stem-space': [('Pages:', '42, each checked against the old site')]}

NEEDS = ['New website', 'Redesign', 'Move off a site builder', 'Product site or web app', 'Looking after my site']

STEP_ICON = ['chat', 'three', 'code', 'globe']
STAIR_LEFT = [3, 27, 51, 75]       # % from the left
STAIR_BOTTOM = [40, 120, 200, 280]  # px from the bottom
STAIR_WIDTH = 22                    # %


def strip():
    def items(hidden):
        lis = ''.join(f'<li>{svg(ICON[i])}<span>{esc(t)}</span></li>' for i, t in STRIP)
        return f'      <ul{" aria-hidden=\"true\"" if hidden else ""}>{lis}</ul>'
    return '\n'.join([items(False), items(True)])


def visit(p):
    """Attributes for a link that opens a project's live site in a new tab."""
    return f'href="{esc(p["url"])}" target="_blank" rel="noopener"'


def collage():
    # Every picture here opens its site, so only live sites go in.
    out = []
    for slug, view, cls in (('metal-men', 'desktop', 'c1'), ('baltimore-dynamics', 'desktop', 'c2'), ('hvac-t', 'phone', 'c3')):
        p = BY[slug]
        assert p['url'], slug
        alt = p['name'] + ' website (opens in a new tab)'
        out.append(f'      <a class="shot {cls}" {visit(p)}>{img(slug, view, alt=alt)}</a>')
    return '\n'.join(out)


def services():
    out = []
    for i, (name, text) in enumerate(SERVICES):
        icon, tags, _ = SERVICE_EXTRA[name]
        on = i == 0
        out.append(
            f'        <div class="svc{" open" if on else ""}" data-reveal style="--d:{0.05 * i:.2f}s">\n'
            f'          <h3><button type="button" id="svc-b-{i}" aria-expanded="{"true" if on else "false"}" aria-controls="svc-{i}">'
            f'{svg(ICON[icon])}{esc(name)}<span class="pm" aria-hidden="true"><svg viewBox="0 0 12 12"><path d="M6 1v10M1 6h10"/></svg></span></button></h3>\n'
            f'          <div class="svc-body" id="svc-{i}" role="region" aria-labelledby="svc-b-{i}"><div>\n'
            f'            <p>{esc(text)}</p>\n'
            f'            <div class="svc-foot"><ul class="tags">{"".join(f"<li>{esc(t)}</li>" for t in tags)}</ul>'
            f'<a class="go" href="#contact">{CORNER}<span>Ask about this</span></a></div>\n'
            f'          </div></div>\n'
            f'        </div>')
    return '\n'.join(out)


def panels():
    out = []
    for i, (name, _) in enumerate(SERVICES):
        slug = SERVICE_EXTRA[name][2]
        on = ' on' if i == 0 else ''
        if slug is None:
            items = ['Text, photos and opening hours kept up to date', 'Fixes when something breaks',
                     'New pages as the business grows', 'Domain and hosting handled']
            lis = ''.join(f'<li>{svg(ICON["tick"], "")}{esc(t)}</li>' for t in items)
            out.append(f'        <div class="panel{on}"><div class="pc"><p class="pc-top">{svg(ICON["menu"], "")}After launch</p>'
                       f'<p class="pc-crumb">Looking after{svg(ICON["chev"], "")}<b>your site</b></p><ul class="pc-list">{lis}</ul></div></div>')
            continue
        p = BY[slug]
        live = bool(p['url'])
        rows = [('Status:', f'<span class="chip{"" if live else " soon"}">{"Live" if live else "Preview"}</span>'),
                ('Type:', esc(p['kind']))] + [(k, esc(v)) for k, v in EXTRA_FACTS.get(slug, [])]
        dl = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows)
        out.append(f'        <div class="panel{on}"><div class="pc"><p class="pc-top">{svg(ICON["menu"], "")}Our work</p>'
                   f'<p class="pc-crumb">Example{svg(ICON["chev"], "")}<b>{esc(p["name"])}</b></p>'
                   f'<p class="pc-row"><i>{svg(ICON["globe"], "")}</i><span>{esc(p["domain"])}</span></p><dl>{dl}</dl>'
                   + (f'<a class="pc-shot" {visit(p)} tabindex="-1">{img(slug, "desktop", "pc-img")}</a>' if live
                      else img(slug, "desktop", "pc-img")) + '</div></div>')
    return '\n'.join(out)


def cases():
    out = []
    for p in (BY[s] for s in WORK_ORDER):
        s = p['slug']
        shots = f'{img(s, "desktop", "d", p["alt"])}{img(s, "phone", "p")}'
        if p['url']:
            # The picture, the name and the domain box all open the site.
            name = f'<a {visit(p)}>{esc(p["name"])}<span class="sr"> (opens in a new tab)</span></a>'
            pic_html = (f'<a class="case-pic" {visit(p)} tabindex="-1">{shots}'
                        f'<span class="open" aria-hidden="true">Open site {ARROW}</span></a>')
            site = f'<a class="fact" {visit(p)} tabindex="-1"><b>{esc(p["domain"])}</b><span>Website</span></a>'
            status = 'Live'
            tail = (f'<a class="go" {visit(p)}>{CORNER}'
                    f'<span>Visit {esc(p["domain"])}</span><span class="sr"> (opens in a new tab)</span></a>')
        else:
            name = esc(p['name'])
            pic_html = f'<div class="case-pic">{shots}</div>'
            site = f'<div class="fact"><b>{esc(p["domain"])}</b><span>New site for</span></div>'
            status = 'Preview'
            tail = '<p class="note">This preview shows our redesign. STEM Space still uses its original site.</p>'
        out.append(
            f'        <article class="case" aria-labelledby="case-{s}">\n'
            f'          <p class="tag">{esc(p["kind"])}</p>\n'
            f'          <h3 id="case-{s}">{name}</h3>\n'
            f'          <div class="case-in">\n'
            f'            {pic_html}\n'
            f'            <div class="case-info">\n'
            f'              <p class="k">What it is</p><p class="v">{esc(p["blurb"])}</p>\n'
            f'              <div class="facts">{site}<div class="fact"><b>{status}</b><span>Status</span></div>{tail}</div>\n'
            f'            </div>\n'
            f'          </div>\n'
            f'        </article>')
    return '\n'.join(out)


def tabs():
    return '\n'.join(
        f'        <button type="button" role="tab" id="tab-{i}" aria-controls="steps" aria-selected="{"true" if i == 0 else "false"}"'
        f' tabindex="{0 if i == 0 else -1}" data-text="{esc(t)}">Step {i + 1}</button>' for i, (n, t) in enumerate(STEPS))


def stairs():
    out = []
    for i, (n, t) in enumerate(STEPS):
        left, bottom = STAIR_LEFT[i], STAIR_BOTTOM[i]
        out.append(f'        <div class="stair{" on now" if i == 0 else ""}" style="--l:{left}%;--b:{bottom}px" data-p="{left + STAIR_WIDTH}%">'
                   f'{svg(ICON[STEP_ICON[i]], "")}<b>{esc(n)}</b><span class="d">{esc(t)}</span></div>')
    return '\n'.join(out)


def needs():
    return '\n'.join(f'              <label><input type="checkbox" name="need" value="{esc(n)}"><span>{esc(n)}</span></label>'
                     for n in NEEDS)


assert EMAIL == 'hello@jabing.org'
fill(os.path.join(HERE, 'template.html'), os.path.join(SITE, 'index.html'), {
    'MARK': MARK,
    'STRIP': strip(),
    'COLLAGE': collage(),
    'SERVICES': services(),
    'PANELS': panels(),
    'CASES': cases(),
    'TABS': tabs(),
    'STEP1': esc(STEPS[0][1]),
    'STAIRS': stairs(),
    'NEEDS': needs(),
})


def keep_words_whole(html):
    """Wrap hyphenated words in visible body text in <span class="nw"> so a line never ends on a hyphen."""
    start = html.index('>', html.index('<body')) + 1
    head, body = html[:start], html[start:]
    parts = re.split(r'(<[^>]+>)', body)
    skip = 0
    for i, part in enumerate(parts):
        if part.startswith('<'):
            tag = re.match(r'</?\s*([a-zA-Z0-9]+)', part)
            if tag and tag.group(1).lower() in ('script', 'style', 'textarea', 'svg', 'title'):
                skip += -1 if part.startswith('</') else (0 if part.endswith('/>') else 1)
        elif not skip and '-' in part:
            parts[i] = re.sub(r'(?<![\w&#-])(\w+(?:-\w+)+)(?![\w-])', r'<span class="nw">\1</span>', part)
    return head + ''.join(parts)


out_path = os.path.join(SITE, 'index.html')
with open(out_path) as f:
    page = f.read()
with open(out_path, 'w') as f:
    f.write(keep_words_whole(page))

# GitHub Pages: serve the files as they are, on jabing.org.
with open(os.path.join(SITE, 'CNAME'), 'w') as f:
    f.write('jabing.org')
open(os.path.join(SITE, '.nojekyll'), 'w').close()
