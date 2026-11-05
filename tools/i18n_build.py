# -*- coding: utf-8 -*-
"""5개 언어 사이트 생성: 한국어(site3 기준) + en/ja/zh-cn/zh-tw. 결과물: site4/"""
import os, re, json, shutil, sys
from bs4 import BeautifulSoup, NavigableString, Comment
sys.path.insert(0, 'data')
from i18n_extract import PAGES, is_leaf_block, own_hangul, HANGUL
import tr_1, tr_2, tr_3

OUT = 'site4'
LANGS = [  # (폴더, html lang, 표시 이름, 번역 열, 글꼴)
    ('en', 'en', 'English', 0, None),
    ('ja', 'ja', '日本語', 1, 'Noto+Sans+JP:wght@400;500;700'),
    ('zh-cn', 'zh-CN', '简体中文', 2, 'Noto+Sans+SC:wght@400;500;700'),
    ('zh-tw', 'zh-TW', '繁體中文', 3, 'Noto+Sans+TC:wght@400;500;700'),
]
ALL = [('', 'ko', '한국어')] + [(f, l, n) for f, l, n, _, _ in LANGS]

SEG = json.load(open('data/segments.json', encoding='utf-8'))
TR = {}
for m in (tr_1, tr_2, tr_3): TR.update(m.T)
missing = [i for i in range(len(SEG)) if i not in TR]
assert not missing, f'번역 누락: {missing}'
DICT = {SEG[i]: TR[i] for i in range(len(SEG))}

POST_IDS = sorted({int(m) for f in os.listdir('site_f') for m in re.findall(r'^post-(\d+)\.html$', f)})
FOREIGN_FILES = [p + '.html' for p in PAGES] + [f'post-{i}.html' for i in POST_IDS]

ASSET = re.compile(r'^(img/|style\.css|script\.js)')

def frag(html):
    return BeautifulSoup(f'<div>{html}</div>', 'html.parser').div

def lang_switch(soup, fname, cur_folder, prefix):
    """헤더에 언어 선택 메뉴 추가. prefix: 사이트 루트까지의 상대 경로('' 또는 '../')."""
    items = []
    for folder, code, name in ALL:
        exists = (folder == '') or (fname in FOREIGN_FILES)
        target = fname if exists else 'news.html'
        href = prefix + (f'{folder}/' if folder else '') + target
        on = ' aria-current="true"' if folder == cur_folder else ''
        items.append(f'<a href="{href}" lang="{code}" hreflang="{code}"{on}>{name}</a>')
    cur_name = next(n for f, c, n in ALL if f == cur_folder)
    html = (f'<details class="lang"><summary aria-label="Language"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
            f'<span>{cur_name}</span></summary><div class="lang-list">{"".join(items)}</div></details>')
    wrap = soup.select_one('.site-header .wrap')
    btn = wrap.select_one('.menu-btn').extract()
    gnb = wrap.select_one('.gnb')
    gnb.insert_after(frag(html).details)
    wrap.append(btn)
    # 검색엔진용 언어 대체 링크
    if fname in FOREIGN_FILES:
        for folder, code, _ in ALL:
            l = soup.new_tag('link', rel='alternate', hreflang=code, href=prefix + (f'{folder}/' if folder else '') + fname)
            soup.head.append(l)

def translate(soup, col):
    def walk(el):
        if el.name in ('script', 'style', 'svg', 'title', 'meta', 'head'): return
        if own_hangul(el) and is_leaf_block(el):
            key = el.decode_contents().strip()
            if key in DICT:
                new = frag(DICT[key][col])
                el.clear()
                for c in list(new.contents): el.append(c)
            return
        for c in list(el.children):
            if not isinstance(c, NavigableString): walk(c)
    walk(soup.body)
    for el in soup.body.find_all(True):
        for att in ('alt', 'placeholder', 'aria-label', 'title'):
            v = el.get(att)
            if v and v in DICT: el[att] = DICT[v][col]
    if soup.title and soup.title.string in DICT: soup.title.string = DICT[soup.title.string][col]
    for sel in ({'name': 'description'}, {'property': 'og:description'}, {'property': 'og:title'}, {'property': 'og:site_name'}):
        m = soup.find('meta', attrs=sel)
        if m and m.get('content') in DICT: m['content'] = DICT[m['content']][col]


# 문장 조각(텍스트 노드) 단위 번역: 블록 단위로 잡히지 않는 곳
FB = {
 '협회명 : (사)국제교육후견인협회 | 이사장 : 이지희 | 고유번호 : 879-82-00528': [
   'International Educational Guardian Association (IEGA) | Chair: Lee Ji-hee | Registration no.: 879-82-00528',
   '社団法人国際教育後見人協会 | 理事長：イ・ジヒ | 固有番号：879-82-00528',
   '社团法人国际教育监护人协会 | 理事长：李智熙 | 登记编号：879-82-00528',
   '社團法人國際教育監護人協會 | 理事長：李智熙 | 登記編號：879-82-00528'],
 '주소 : 서울특별시 강서구 양천로 357, 7층 | 전화번호 : 02-6338-1730': [
   'Address: 7F, 357 Yangcheon-ro, Gangseo-gu, Seoul, Korea | Phone: +82-2-6338-1730',
   '住所：ソウル特別市江西区陽川路357 7階 | 電話：02-6338-1730',
   '地址：首尔特别市江西区阳川路357号7层 | 电话：02-6338-1730',
   '地址：首爾特別市江西區陽川路357號7樓 | 電話：02-6338-1730'],
 '국제교육후견인협회 이사장': ['Chair, International Educational Guardian Association', '国際教育後見人協会 理事長', '国际教育监护人协会理事长', '國際教育監護人協會理事長'],
 '양천향교역': ['Yangcheon Hyanggyo Stn.', '陽川郷校駅', '阳川乡校站', '陽川鄉校站'],
 '4번 출구': ['Exit 4', '4番出口', '4号出口', '4號出口'],
 '국제교육후견인협회': ['IEGA', '国際教育後見人協会', '国际教育监护人协会', '國際教育監護人協會'],
 '양천로 357, 7층': ['7F, 357 Yangcheon-ro', '陽川路357 7階', '阳川路357号7层', '陽川路357號7樓'],
 '개인정보 수집·이용에 동의합니다. (필수)': ['I agree to the collection and use of my personal information. (Required)', '個人情報の収集・利用に同意します。（必須）', '我同意收集和使用个人信息。（必填）', '我同意蒐集和使用個人資料。（必填）'],
 '협회소개': ['About', '協会紹介', '协会介绍', '協會介紹'],
 '오시는길': ['Directions', 'アクセス', '交通指南', '交通指南'],
 '전화문의': ['Call us', '電話', '电话咨询', '電話諮詢'],
 '메일문의': ['Email us', 'メール', '邮件咨询', '郵件諮詢'],
 '비워 두세요': ['Leave this empty', '空欄のままにしてください', '请留空', '請留空'],
}

def translate_fallback(soup, col):
    for t in list(soup.body.find_all(string=True)):
        k = t.strip()
        if k in FB and t.parent.name not in ('script', 'style'):
            t.replace_with(t.replace(k, FB[k][col]))

def fix_assets(soup):
    for el in soup.find_all(True):
        for att in ('src', 'href', 'content'):
            v = el.get(att)
            if v and ASSET.match(v): el[att] = '../' + v

def tidy_foreign(soup, fname):
    # 글이 없는 분류 버튼·빈 게시판 칸 숨기기
    for b in soup.select('.cat-chips button'):
        s = b.find('small')
        if s and s.get_text(strip=True) == '0': b.decompose()
    for g in soup.select('.board-group'):
        ul = g.find('ul')
        if ul is not None and not ul.find('li'): g.decompose()
    # 외국어판에서는 한국어 전용 글 안내
    if fname == 'news.html':
        board = soup.select_one('[data-board]')
        note = frag('<p class="ko-only"></p>').p
        board.append(note)

KO_ONLY = {'en': 'More news is available on the <a href="../news.html" lang="ko">Korean site</a>.',
           'ja': 'その他のニュースは<a href="../news.html" lang="ko">韓国語サイト</a>でご覧いただけます。',
           'zh-cn': '更多动态请访问<a href="../news.html" lang="ko">韩语网站</a>。',
           'zh-tw': '更多動態請造訪<a href="../news.html" lang="ko">韓語網站</a>。'}

EXTRA_CSS = r"""
/* ── 언어 선택 ── */
.site-header .wrap { justify-content: flex-start; gap: 16px; }
.gnb { margin-left: auto; }
.lang { position: relative; }
.lang summary {
  list-style: none; cursor: pointer; display: flex; align-items: center; gap: 6px;
  padding: 8px 14px; border-radius: 22px; border: 1px solid var(--line); font-size: 14px; color: #374151; background: #fff;
}
.lang summary::-webkit-details-marker { display: none; }
.lang summary:hover, .lang[open] summary { border-color: var(--blue); color: var(--blue); }
.lang-list {
  position: absolute; right: 0; top: calc(100% + 8px); background: #fff; border-radius: 18px; box-shadow: var(--shadow-pop);
  padding: 8px; min-width: 150px; display: flex; flex-direction: column; z-index: 120;
}
.lang-list a { padding: 10px 14px; border-radius: 12px; font-size: 15px; color: #444; }
.lang-list a:hover { background: var(--blue-soft); color: var(--blue); }
.lang-list a[aria-current] { color: var(--blue); font-weight: 700; }
.ko-only { text-align: center; margin-top: 30px; color: var(--gray); font-size: 15px; }
.ko-only a { color: var(--blue); text-decoration: underline; }

/* ── 언어별 글꼴·줄바꿈 ── */
.gnb > li > a, .btn-join, .lang summary, .subtabs a, .cat-chips button, .btn-sm, .btn-line { white-space: nowrap; }
html:not([lang="ko"]) .gnb > li > a { font-size: 16px; padding: 12px 12px; }
html:not([lang="ko"]) body { word-break: normal; overflow-wrap: anywhere; }
html[lang="en"] body { overflow-wrap: break-word; }
html[lang="ja"] body { font-family: 'Noto Sans JP', 'Hiragino Sans', 'Yu Gothic', sans-serif; line-break: strict; }
html[lang="zh-CN"] body { font-family: 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif; }
html[lang="zh-TW"] body { font-family: 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif; }
html[lang="en"] .gnb > li > a { font-size: 16px; padding: 12px 12px; }
html[lang="en"] .sec-title b { margin-top: 2px; }
@media (max-width: 1180px) { .lang summary span { display: none; } .lang summary { padding: 8px 10px; } }
@media (max-width: 960px) {
  .lang { margin-left: auto; margin-right: 6px; }
  .lang summary span { display: inline; }
}
@media (max-width: 400px) { .lang summary span { display: none; } }
"""

JS_I18N = r"""
// 언어별 짧은 문구
const LANG = document.documentElement.lang || 'ko';
const MSG = {
  copied: { ko: '복사되었습니다 ✓', en: 'Copied ✓', ja: 'コピーしました ✓', 'zh-CN': '已复制 ✓', 'zh-TW': '已複製 ✓' },
  photo: { ko: n => n + '번 사진', en: n => 'Photo ' + n, ja: n => '写真 ' + n, 'zh-CN': n => '第' + n + '张', 'zh-TW': n => '第' + n + '張' },
};
const t = (k, ...a) => { const v = (MSG[k] || {})[LANG] ?? MSG[k].ko; return typeof v === 'function' ? v(...a) : v; };
// 언어 메뉴: 바깥을 누르면 닫기
document.addEventListener('click', e => document.querySelectorAll('details.lang[open]').forEach(d => { if (!d.contains(e.target)) d.removeAttribute('open'); }));
"""

def patch_js(js):
    js = js.replace("btn.textContent = '복사되었습니다 ✓';", "btn.textContent = t('copied');")
    js = js.replace("b.setAttribute('aria-label', (i + 1) + '번 사진');", "b.setAttribute('aria-label', t('photo', i + 1));")
    return JS_I18N + js

def write(path, soup):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    s = str(soup)
    if not s.lstrip().lower().startswith('<!doctype'): s = '<!DOCTYPE html>\n' + s
    open(path, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree('site3', OUT)
    open(f'{OUT}/style.css', 'a', encoding='utf-8').write(EXTRA_CSS)
    js = open(f'{OUT}/script.js', encoding='utf-8').read()
    open(f'{OUT}/script.js', 'w', encoding='utf-8').write(patch_js(js))
    # 한국어 페이지: 언어 메뉴 추가
    for f in sorted(os.listdir(OUT)):
        if not f.endswith('.html'): continue
        soup = BeautifulSoup(open(f'{OUT}/{f}', encoding='utf-8').read(), 'lxml')
        lang_switch(soup, f, '', '')
        write(f'{OUT}/{f}', soup)
    # 외국어 페이지
    leftovers = {}
    for folder, code, name, col, font in LANGS:
        for f in FOREIGN_FILES:
            soup = BeautifulSoup(open(f'site_f/{f}', encoding='utf-8').read(), 'lxml')
            soup.html['lang'] = code
            translate(soup, col)
            translate_fallback(soup, col)
            tidy_foreign(soup, f)
            fix_assets(soup)
            if f == 'news.html':
                soup.select_one('.ko-only').append(frag(KO_ONLY[folder]))
            if font:
                link = soup.new_tag('link', rel='stylesheet', href=f'https://fonts.googleapis.com/css2?family={font}&display=swap')
                soup.head.append(link)
            lang_switch(soup, f, folder, '../')
            write(f'{OUT}/{folder}/{f}', soup)
            # 번역 안 된 한글 확인 (로고 이미지 alt 등 제외)
            body_txt = soup.body.get_text(' ', strip=True)
            left = [w for w in re.findall(r'[가-힣][가-힣\s·]*', body_txt) if w.strip() not in ('한국어',)]
            if left: leftovers[f'{folder}/{f}'] = sorted(set(left))[:8]
    print('foreign files per language:', len(FOREIGN_FILES))
    print('untranslated Korean:', json.dumps(leftovers, ensure_ascii=False)[:1500] if leftovers else 'none')
