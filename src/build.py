#!/usr/bin/env python3
"""Build docs/index.html from src/doc.html (an HTML export of the campaign doc)."""
import re, pathlib
from bs4 import BeautifulSoup, NavigableString, Tag
ROOT = pathlib.Path(__file__).resolve().parent.parent
soup = BeautifulSoup((ROOT/'src/doc.html').read_text(), 'html.parser')
for s in soup.select('[data-atom="mention"]'): s.string = 'Tagir'
# unaccepted suggestions are not part of the doc
for s in soup.select('ins'): s.decompose()

# session 2 drafts slot in next to their sections; rewards become one page
import importlib.util
spec = importlib.util.spec_from_file_location('drafts', ROOT/'src/drafts.py'); drafts = importlib.util.module_from_spec(spec); spec.loader.exec_module(drafts)
for before, html in (('gift-shop-floor-57', drafts.MAINS), ('rewards-and-items', drafts.FILLERS)):
    mark = soup.find(id=before)
    for el in list(BeautifulSoup(html, 'html.parser').contents): mark.insert_before(el)
for h in soup.find(id='rewards-and-items').find_next_siblings('h3'): h.name = 'h4'
# the title block (date and author) is not worth a page
h1 = soup.find('h1')
while h1.next_sibling is not None and getattr(h1.next_sibling, 'name', None) != 'h2': h1.next_sibling.extract()
h1.decompose()

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
def clean(t): return re.sub(r'\s*\([^)]*(min|floor|level|token|Favour)[^)]*\)', '', t).strip()

pages, cur, group = [], None, ''
for el in soup.contents:
    if not isinstance(el, Tag): 
        continue
    if el.name in ('h1','h2','h3'):
        t = el.get_text()
        if el.name != 'h3': group = clean(t) if el.name == 'h2' else ''
        title = t
        cur = {'id': el['id'], 'title': title, 'level': int(el.name[1]), 'group': group, 'nodes': []}
        pages.append(cur)
    elif cur: cur['nodes'].append(el)
byid = {p['id']: p for p in pages}

for p in pages:
    p['nodes'] = [n for n in p['nodes'] if not re.match(r'(Vampire Spawn|Minotaur Skeleton|Skeleton|Shadow) \(CR|(Multiattack: two Claws|Gore:|Shortsword or|Draining Swipe)', n.get_text().strip())]
MAPS = {'late-shift': ('late-shift-floor-40-15-min','Late shift map, floor 40'),
  'call-centre': ('call-centre-floor-44-40-min','Call centre map, floor 44'),
  'canteen': ('staff-canteen-floor-50-40-min','Canteen map, floor 50'),
  'hotel-nest': ('hotel-nest-30-min','Hotel nest map'), 'loading-dock': ('loading-dock-30-min','Loading dock map'),
  'lift-shaft': ('lift-shaft-25-min','Lift shaft map, side view'), 'basement': ('basement-levels-30-min','Basement map')}
for n, cap in [('checkpoint','Security checkpoint'),('command-centre','Command centre'),('gravesend-office','Gravesend’s office'),('hr-exit','HR exit interviews'),('trading-floor','Trading floor'),('snipers','Atrium snipers'),('stairwell','Stairwell, side view')]:
    MAPS['s2-'+n] = ('s2-'+n, cap+' draft map')
for name,(pid,cap) in MAPS.items():
    fig = BeautifulSoup(f'<figure><a href="img/{name}.png" target="_blank"><img src="img/{name}.png" alt="{cap}" loading="lazy"></a><figcaption>{cap} (tap to enlarge)</figcaption></figure>','html.parser').figure
    nodes = byid[pid]['nodes']
    nodes.insert(min(3, len(nodes)), fig)

# anchors for bold lead-ins, so links can land on the exact entry
anchors, used = {}, set()
for p in pages:
    for n in p['nodes']:
        for b in n.find_all('strong'):
            par = b.parent
            if par.name not in ('p','li') or par.get('id') or par.get_text().strip().find(b.get_text().strip()) != 0: continue
            key = b.get_text().strip().rstrip('.:')
            i = f"{p['id']}--{slug(key)}"
            if i in used: continue
            used.add(i); par['id'] = i; anchors.setdefault((p['id'], key), i)
def at(pid, key=None):
    if pid not in byid: raise SystemExit('unknown page '+pid)
    if key is None: return pid
    if (pid,key) not in anchors: raise SystemExit(f'unknown anchor {pid} / {key}')
    return anchors[(pid,key)]

S1='getting-in-20-min'; R='rewards-and-items'
TERMS = {
 r'Lucienne': at(S1,'Lucienne'), r'seven-eleven': at(S1,'Her game (seven-eleven)'),
 r'altars?|Favour': at(S1,'Altar'), r'Rafael': at('table-rules','Fourth body'), r'Seals?\b': at('table-rules','Seals'),
 r'[Kk]eycards?|hotel master key': at('tower-environment','Keycards'), r'Skipped bosses': at('skipped-bosses'),
 r'late shift': at('late-shift-floor-40-15-min'), r'call[- ]centre': at('call-centre-floor-44-40-min'),
 r'canteen|head chef': at('staff-canteen-floor-50-40-min'), r'The Floor|Haunting Revenant': at('seal-boss-the-floor-floor-56-60-min'),
 r'gift shop|Gift shop|reward tokens': at('gift-shop-floor-57'), r'Gravesend': 's2-gravesend-office',
 r'Ashcombe|Death Knight': at('session-3-management-level-12'), r'Trum': at('final-boss-donahew-trum'),
 r'cornerstone': at('final-boss-donahew-trum','The cornerstone (DM only)'), r'Anchors?\b': at('anchors-altars-and-clues','Anchors'),
 r'[Rr]itual|[Ff]ocus(?:es)?': at('the-ritual-the-final-merger'), r'Vampire Spawn': 'hotel-nest-30-min--sb-vampire-spawn',
 r'Minotaur Skeletons?': 'loading-dock-30-min--sb-minotaur-skeleton', r'Shadows?\b': 'basement-levels-30-min--sb-shadow',
 r'Dispel Magic|Revivify|Potion of \w+(?: Healing)?|Flame Tongue|Mizzium Apparatus|Necklace of Fireballs|Decanter of Endless Water|Immovable Rod|Driftglobe': 'gift-shop-tokens',
 r'Cloak of Protection|Periapt of Wound Closure|Gem of Seeing|Wand of Binding|Ioun Stone[\w ]*|Ring of Spell Storing|Chime of Opening': 'boss-loot-1', r'Kell': 's2-hr-exit',
}
pat = re.compile('|'.join(f'(?P<t{i}>(?<![\\w])(?:{k})(?![\\w]))' for i,k in enumerate(TERMS)))
targets = list(TERMS.values())
owner = {e['id']: p['id'] for p in pages for n in p['nodes'] for e in [n, *n.find_all(True)] if e.get('id')}
page_of = lambda a: owner.get(a, a.split('--')[0])
def link(p):
    seen = set()
    for n in p['nodes']:
        for s in list(n.find_all(string=True)):
            if s.find_parent(['a','strong','th','figure','h4']): continue
            text, out, pos = str(s), [], 0
            for m in pat.finditer(text):
                to = targets[int(m.lastgroup[1:])]
                if page_of(to) == p['id'] or to in seen: continue
                seen.add(to); a = soup.new_tag('a', href='#'+to); a.string = m.group()
                out += [NavigableString(text[pos:m.start()]), a]; pos = m.end()
            if out:
                out.append(NavigableString(text[pos:])); s.replace_with(*out)
for p in pages: link(p)
sb = importlib.util.module_from_spec(spec_sb := importlib.util.spec_from_file_location('statblocks', ROOT/'src/statblocks.py')); spec_sb.loader.exec_module(sb)
for pid in sb.ON:
    if pid not in byid: raise SystemExit('unknown page '+pid)

nav, body, last = [], [], None
for i,p in enumerate(pages):
    nav.append(f'<a class="l{p["level"]}" href="#{p["id"]}">{p["title"]}</a>')
    inner = ''.join(str(n) for n in p['nodes']).replace('<table','<div class="t"><table').replace('</table>','</table></div>')
    subs = ''
    if p['level']==2:
        kids=[]
        for q in pages[i+1:]:
            if q['level']!=3: break
            kids.append(f'<li><a href="#{q["id"]}">{q["title"]}</a></li>')
        if kids: subs='<ul class="subs">'+''.join(kids)+'</ul>'
    prev = f'<a href="#{pages[i-1]["id"]}">← {pages[i-1]["title"]}</a>' if i else '<span></span>'
    nxt = f'<a href="#{pages[i+1]["id"]}">{pages[i+1]["title"]} →</a>' if i+1<len(pages) else '<span></span>'
    crumb = f'<p class="crumb">{p["group"]}</p>' if p['level']==3 else ''
    body.append(f'<section id="{p["id"]}">{crumb}<h2>{p["title"]}</h2>{inner}{sb.for_page(p["id"])}{subs}<footer>{prev}{nxt}</footer></section>')
tpl = (ROOT/'src/template.html').read_text()
(ROOT/'docs/index.html').write_text(tpl.replace('{{NAV}}','\n'.join(nav)).replace('{{BODY}}','\n'.join(body)))
print(len(pages),'pages; links:',sum(str(b).count('href="#') for b in body))
