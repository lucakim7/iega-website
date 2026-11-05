# -*- coding: utf-8 -*-
"""외국어판 기준 페이지(site_f)를 만들고, 번역할 문장(세그먼트)을 뽑는다."""
import os, re, json, shutil
from bs4 import BeautifulSoup, NavigableString, Comment
import build3 as b3

F = 'site_f'
PAGES = ['index', 'about', 'greeting', 'history', 'organization', 'location', 'research', 'guardian', 'exchange',
         'news', 'members', 'join', 'support', 'privacy', 'thanks', '404']

INLINE = {'b', 'strong', 'em', 'i', 'u', 'span', 'br', 'small', 'a', 'sup', 'sub'}
HANGUL = re.compile(r'[가-힣]')

def build_foreign_base():
    b3.POSTS = b3.POSTS[:3]
    b3.OUT = F; b3.b.OUT = F
    if os.path.exists(F): shutil.rmtree(F)
    os.makedirs(F)
    b3.b.build_pages(); b3.build_pages(); b3.build_news(); b3.build_index()
    return [p['id'] for p in b3.POSTS]

def is_leaf_block(el):
    """자식이 모두 텍스트 또는 인라인 태그인 요소."""
    for c in el.children:
        if isinstance(c, NavigableString): continue
        if c.name not in INLINE: return False
        if c.name in ('a', 'span', 'small') and not is_leaf_block(c): return False
    return True

def own_hangul(el):
    return any(isinstance(c, NavigableString) and not isinstance(c, Comment) and HANGUL.search(str(c)) for c in el.children)

def segments_of(soup):
    segs = []
    def walk(el):
        if el.name in ('script', 'style', 'svg', 'title', 'meta', 'head'): return
        if own_hangul(el) and is_leaf_block(el):
            segs.append(el.decode_contents().strip()); return
        for c in el.children:
            if not isinstance(c, NavigableString): walk(c)
    walk(soup.body)
    body = soup.body
    for el in body.find_all(True):
        for att in ('alt', 'placeholder', 'aria-label', 'title'):
            v = el.get(att)
            if v and HANGUL.search(v): segs.append(v)
    t = soup.title.string if soup.title else ''
    if t and HANGUL.search(t): segs.append(t)
    m = soup.find('meta', attrs={'name': 'description'})
    if m and HANGUL.search(m.get('content', '')): segs.append(m['content'])
    return segs

if __name__ == '__main__':
    ids = build_foreign_base()
    files = [p + '.html' for p in PAGES] + [f'post-{i}.html' for i in ids]
    order, seen = [], set()
    for f in files:
        soup = BeautifulSoup(open(os.path.join(F, f), encoding='utf-8').read(), 'lxml')
        for s in segments_of(soup):
            if s not in seen: seen.add(s); order.append(s)
    json.dump(order, open('data/segments.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('posts', ids, 'files', len(files), 'segments', len(order), 'chars', sum(len(s) for s in order))
