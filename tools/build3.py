# -*- coding: utf-8 -*-
"""IEGA 사이트 v3 — 기존 iega.or.kr에 전혀 의존하지 않는 독립 사이트. 결과물: site3/"""
import os, re, json, shutil, html as H
import build2 as b

OUT = 'site3'
b.OUT = OUT
I = 'img/'
PI = 'img/pages/'
AI = 'img/posts/'

CATS = {'협회활동/공지사항': ('notice', '공지사항'), '협회활동/언론보도': ('press', '언론보도'),
        '협회활동/협회활동': ('activity', '협회활동'), '협회활동/관련소식': ('related', '관련소식'),
        '협회활동/자료실': ('archive', '자료실')}
CAT_ORDER = ['notice', 'press', 'activity', 'related', 'archive']
CAT_NAME = {v[0]: v[1] for v in CATS.values()}

# 메뉴: 협회활동 하위를 기존 사이트처럼 5개로
b.MENU[2] = ('협회활동', 'news', [('공지사항', 'news.html#notice'), ('언론보도', 'news.html#press'),
                                 ('협회활동', 'news.html#activity'), ('관련소식', 'news.html#related'),
                                 ('자료실', 'news.html#archive')])

def load_posts():
    P = json.load(open('data/posts.json', encoding='utf-8'))
    out = []
    for p in P:
        key, name = CATS[p['cat']]
        title = re.sub(r'출처\s*:.*$', '', p['title']).strip()
        body = p['body']
        # 이미지 → 자체 저장 파일
        body = re.sub(r'<img data-i="(\d+)">', lambda m: f'<figure><img src="{AI}a{p["id"]}_{m.group(1)}.webp" alt="" loading="lazy"></figure>', body)
        # 기존 블로그 첨부파일 링크 제거(파일명만 남김)
        body = re.sub(r'<a href="https://blog\.kakaocdn\.net[^"]*">(.*?)</a>', lambda m: '<span class="file">📎 ' + re.sub(r'<[^>]+>', '', m.group(1)).replace('\n', ' ') + '</span>', body, flags=re.S)
        # 외부 링크는 새 탭
        body = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', body)
        # 빈 문단 · 과한 줄바꿈 정리
        body = re.sub(r'<p>\s*</p>', '', body)
        body = re.sub(r'(<br>\s*){3,}', '<br><br>', body)
        body = re.sub(r'<(h[234]|p)>\s*(<br>\s*)+', r'<\1>', body)
        body = re.sub(r'\n{2,}', '\n', body).strip()
        thumb = f'{AI}a{p["id"]}_0.webp' if p['imgs'] else None
        text = re.sub(r'<[^>]+>', ' ', p['body'])
        text = re.sub(r'\s+', ' ', H.unescape(text)).strip()
        out.append(dict(id=p['id'], cat=key, catname=name, title=title, date=p['pub'][:10].replace('-', '.'),
                        body=body, thumb=thumb, summary=text[:110], has_files=bool(p['files'])))
    out.sort(key=lambda x: (x['date'], x['id']), reverse=True)
    return out

POSTS = load_posts()

EXTRA_CSS = r"""
/* ── 게시판 ── */
.cat-chips { display: flex; justify-content: center; flex-wrap: wrap; gap: 8px; margin-bottom: 36px; }
.cat-chips button { border: 0; font-family: inherit; cursor: pointer; padding: 10px 20px; border-radius: 25px; font-size: 15px; background: var(--bg-soft); color: #555; transition: all .2s; }
.cat-chips button:hover { color: var(--blue); }
.cat-chips button.on { background: var(--blue); color: #fff; font-weight: 700; }
.cat-chips small { margin-left: 4px; opacity: .7; }
.post-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px; }
.post-card { overflow: hidden; display: flex; flex-direction: column; transition: transform .25s; }
.post-card:hover { transform: translateY(-4px); }
.post-card .th { aspect-ratio: 16/10; background: var(--blue-soft); overflow: hidden; }
.post-card .th img { width: 100%; height: 100%; object-fit: cover; }
.post-card .th.noimg { display: flex; align-items: center; justify-content: center; }
.post-card .th.noimg img { width: 55%; height: auto; object-fit: contain; opacity: .8; }
.post-card .info { padding: 20px 22px 24px; display: flex; flex-direction: column; gap: 8px; flex: 1; }
.badge { align-self: flex-start; font-size: 12px; font-weight: 700; color: var(--blue); background: var(--blue-soft); padding: 4px 10px; border-radius: 20px; }
.post-card h3 { font-size: 17px; font-weight: 700; line-height: 1.5; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.post-card p { font-size: 14px; color: var(--gray); line-height: 1.7; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.post-card time { margin-top: auto; font-size: 13px; color: var(--muted); }
.pager { display: flex; justify-content: center; gap: 6px; margin-top: 40px; flex-wrap: wrap; }
.pager button { min-width: 40px; height: 40px; border-radius: 20px; border: 0; background: var(--bg-soft); font-family: inherit; font-size: 15px; cursor: pointer; color: #555; }
.pager button.on { background: var(--blue); color: #fff; font-weight: 700; }

/* ── 글 보기 ── */
.article-head { text-align: center; max-width: 860px; margin: 0 auto; }
.article-head h1 { font-size: clamp(24px, 3vw, 36px); font-weight: 700; line-height: 1.45; text-wrap: balance; margin: 14px 0 12px; }
.article-head time { color: var(--muted); font-size: 15px; }
.article { max-width: 820px; margin: 0 auto; font-size: 17px; line-height: 1.95; color: #333; }
.article p { margin: 0 0 18px; }
.article h2, .article h3, .article h4 { font-size: 20px; font-weight: 700; color: var(--blue); line-height: 1.6; margin: 10px 0 22px; padding-left: 16px; border-left: 4px solid var(--blue); }
.article figure { margin: 26px 0; }
.article figure img { width: 100%; border-radius: 18px; }
.article a { color: var(--blue); text-decoration: underline; word-break: break-all; }
.article blockquote { background: var(--bg-soft); border-radius: 16px; padding: 18px 22px; margin: 20px 0; }
.article ul, .article ol { padding-left: 22px; margin-bottom: 18px; }
.article table { width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 15px; }
.article td, .article th { border: 1px solid var(--line); padding: 10px 12px; }
.article .file { display: inline-block; background: var(--bg-soft); border-radius: 10px; padding: 4px 10px; margin: 2px 0; font-size: 14px; }
.notice-box { max-width: 820px; margin: 0 auto 26px; background: var(--blue-soft); color: var(--blue); border-radius: 14px; padding: 14px 18px; font-size: 14px; }
.article-nav { max-width: 820px; margin: 50px auto 0; border-top: 2px solid #222; }
.article-nav a { display: grid; grid-template-columns: 80px 1fr; gap: 16px; padding: 18px 6px; border-bottom: 1px solid var(--line); font-size: 15px; }
.article-nav a span:first-child { color: var(--muted); }
.article-nav a:hover span:last-child { color: var(--blue); }
.back-row { text-align: center; margin-top: 34px; }

/* ── 사진 갤러리 / 프로그램 ── */
.gallery { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.gallery figure { border-radius: 18px; overflow: hidden; aspect-ratio: 4/3; box-shadow: var(--shadow-card); }
.gallery img { width: 100%; height: 100%; object-fit: cover; transition: transform .4s; }
.gallery figure:hover img { transform: scale(1.04); }
.prog-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 26px; }
.prog { overflow: hidden; }
.prog .th { aspect-ratio: 4/3; overflow: hidden; }
.prog .th img { width: 100%; height: 100%; object-fit: cover; }
.prog .info { padding: 22px 24px 26px; }
.prog h4 { font-size: 19px; font-weight: 700; margin-bottom: 8px; }
.prog p { font-size: 15px; color: var(--gray); line-height: 1.8; }
.figure-card { padding: 30px; text-align: center; }
.figure-card img { margin: 0 auto; max-height: 520px; object-fit: contain; }
.role-steps { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; counter-reset: r; }
.role-steps div { background: var(--bg); border-radius: 18px; box-shadow: var(--shadow-card); padding: 24px 16px; text-align: center; font-weight: 700; position: relative; }
.role-steps div::before { counter-increment: r; content: counter(r); display: flex; width: 34px; height: 34px; margin: 0 auto 12px; border-radius: 50%; background: var(--blue); color: #fff; align-items: center; justify-content: center; font-size: 15px; }
.chair { display: grid; grid-template-columns: 320px 1fr; gap: 56px; align-items: start; }
.chair-photo { border-radius: var(--radius); overflow: hidden; box-shadow: var(--shadow-card); background: #8fb3d9; }
.chair-photo img { width: 100%; }
.sign { display: flex; justify-content: flex-end; align-items: center; gap: 14px; margin-top: 30px; color: var(--gray); }
.sign img { height: 56px; width: auto; }
.tl { position: relative; max-width: 980px; margin: 0 auto; }
.tl::before { content: ''; position: absolute; left: 50%; top: 0; bottom: 0; width: 2px; background: #D6E3F0; transform: translateX(-50%); }
.tl-item { display: grid; grid-template-columns: 1fr 1fr; gap: 64px; align-items: center; margin-bottom: 56px; position: relative; }
.tl-item::after { content: ''; position: absolute; left: 50%; top: 50%; width: 16px; height: 16px; border-radius: 50%; background: var(--blue); border: 4px solid #fff; box-shadow: 0 0 0 2px var(--blue); transform: translate(-50%, -50%); }
.tl-item .ph { border-radius: 18px; overflow: hidden; box-shadow: var(--shadow-card); aspect-ratio: 16/10; background: #fff; }
.tl-item .ph img { width: 100%; height: 100%; object-fit: cover; }
.tl-item .ph.contain img { object-fit: contain; padding: 18px; }
.tl-item:nth-child(even) .txt { order: -1; text-align: right; }
.tl-item .y { font-size: 26px; font-weight: 700; color: var(--blue); }
.tl-item h4 { font-size: 19px; margin: 6px 0 8px; }
.tl-item p { color: var(--gray); font-size: 15px; line-height: 1.8; }
@media (max-width: 960px) {
  .post-grid, .prog-grid { grid-template-columns: repeat(2, 1fr); }
  .gallery { grid-template-columns: repeat(2, 1fr); }
  .role-steps { grid-template-columns: repeat(2, 1fr); }
  .chair { grid-template-columns: 1fr; gap: 30px; }
  .chair-photo { max-width: 320px; }
  .tl::before { left: 8px; }
  .tl-item { grid-template-columns: 1fr; gap: 16px; padding-left: 34px; margin-bottom: 40px; }
  .tl-item::after { left: 8px; top: 12px; transform: translate(-50%, 0); }
  .tl-item:nth-child(even) .txt { order: 0; text-align: left; }
}
@media (max-width: 600px) {
  .post-grid, .prog-grid { grid-template-columns: 1fr; }
  .gallery { gap: 10px; }
  .role-steps { grid-template-columns: 1fr; }
  .article { font-size: 16px; }
}
"""

JS_EXTRA = r"""
// 협회활동 게시판: 분류 버튼 + 쪽 나누기
const board = document.querySelector('[data-board]');
if (board) {
  const cards = [...board.querySelectorAll('.post-card')];
  const chips = [...document.querySelectorAll('.cat-chips button')];
  const pager = document.querySelector('.pager');
  const PER = 12; let cat = 'all', pageNo = 1;
  function render() {
    const list = cards.filter(c => cat === 'all' || c.dataset.cat === cat);
    const pages = Math.max(1, Math.ceil(list.length / PER));
    if (pageNo > pages) pageNo = pages;
    cards.forEach(c => c.hidden = true);
    list.slice((pageNo - 1) * PER, pageNo * PER).forEach(c => c.hidden = false);
    chips.forEach(b => b.classList.toggle('on', b.dataset.cat === cat));
    pager.innerHTML = '';
    if (pages > 1) for (let i = 1; i <= pages; i++) {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = i;
      if (i === pageNo) b.classList.add('on');
      b.addEventListener('click', () => { pageNo = i; render(); board.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
      pager.appendChild(b);
    }
  }
  chips.forEach(b => b.addEventListener('click', () => { cat = b.dataset.cat; pageNo = 1; try { history.replaceState(null, '', cat === 'all' ? location.pathname : '#' + cat); } catch (e) {} render(); }));
  const fromHash = () => { const h = location.hash.slice(1); if (chips.some(b => b.dataset.cat === h)) { cat = h; pageNo = 1; } render(); };
  window.addEventListener('hashchange', fromHash); fromHash();
}
"""

def post_card(p):
    th = f'<div class="th"><img src="{p["thumb"]}" alt="" loading="lazy"></div>' if p['thumb'] else f'<div class="th noimg"><img src="{I}logo.webp" alt="" loading="lazy"></div>'
    return (f'<a class="card post-card" href="post-{p["id"]}.html" data-cat="{p["cat"]}">{th}<div class="info">'
            f'<span class="badge">{p["catname"]}</span><h3>{H.escape(p["title"])}</h3><p>{H.escape(p["summary"])}</p>'
            f'<time datetime="{p["date"].replace(".", "-")}">{p["date"]}</time></div></a>')

def build_news():
    counts = {k: sum(1 for p in POSTS if p['cat'] == k) for k in CAT_ORDER}
    chips = f'<button type="button" data-cat="all" class="on">전체<small>{len(POSTS)}</small></button>' + ''.join(
        f'<button type="button" data-cat="{k}">{CAT_NAME[k]}<small>{counts[k]}</small></button>' for k in CAT_ORDER)
    b.page('news.html', '협회활동', '국제교육후견인협회의 공지사항, 언론보도, 협회활동, 관련소식, 자료실입니다.', 'news', '협회활동', 'news.html',
           '협회의 소식과 활동 기록을 모두 모았습니다.', None, f'''
<section class="page-body"><div class="wrap" data-board>
  <div class="cat-chips" role="group" aria-label="분류">{chips}</div>
  <div class="post-grid">{''.join(post_card(p) for p in POSTS)}</div>
  <div class="pager"></div>
</div></section>''')
    for i, p in enumerate(POSTS):
        newer = POSTS[i - 1] if i > 0 else None
        older = POSTS[i + 1] if i + 1 < len(POSTS) else None
        nav = ''
        if newer: nav += f'<a href="post-{newer["id"]}.html"><span>다음 글</span><span>{H.escape(newer["title"])}</span></a>'
        if older: nav += f'<a href="post-{older["id"]}.html"><span>이전 글</span><span>{H.escape(older["title"])}</span></a>'
        filebox = '<div class="notice-box">이 글의 첨부 PDF(언론 보도 원문)는 새 홈페이지로 옮겨지지 않았습니다. 필요하시면 협회로 문의해 주세요.</div>' if p['has_files'] else ''
        b.write(f'post-{p["id"]}.html', b.head(p['title'], p['summary']) + b.header('news') + f'''
<main>
<section class="page-hero" style="padding-bottom:30px"><div class="circle c4"></div><div class="circle c3"></div>
  <div class="wrap article-head">
    <div class="crumb"><a href="index.html">홈</a><span>›</span><a href="news.html">협회활동</a><span>›</span><a href="news.html#{p["cat"]}">{p["catname"]}</a></div>
    <span class="badge">{p["catname"]}</span>
    <h1>{H.escape(p["title"])}</h1>
    <time datetime="{p["date"].replace(".", "-")}">{p["date"]}</time>
  </div>
</section>
<section class="page-body" style="padding-top:30px"><div class="wrap">
  {filebox}
  <article class="article">{p["body"]}</article>
  <nav class="article-nav" aria-label="이전·다음 글">{nav}</nav>
  <div class="back-row"><a class="btn-sm fill" href="news.html#{p["cat"]}">목록으로</a></div>
</div></section>
</main>
''' + b.TAIL)

def build_index():
    notice = [p for p in POSTS if p['cat'] == 'notice'][:2]
    press = [p for p in POSTS if p['cat'] in ('press', 'activity')][:5]
    li = lambda p: f'<li><a href="post-{p["id"]}.html">{H.escape(p["title"])}<small>{p["date"]}</small></a></li>'
    slides = ['hero2', 'hero3', 'hero6', 'hero4', 'hero5', 'hero1']
    slide_html = ''.join(f'<div class="slide"><img src="{I}{s}.webp" alt="" loading="{"eager" if k < 3 else "lazy"}"></div>' for k, s in enumerate(slides))
    plogos = ''.join(f'<div class="card plogo"><img src="{I}{f}.webp" alt="{n}" loading="lazy"></div>' for f, n in b.PARTNERS)
    latest = POSTS[:3]
    body = f'''
<main>
<section class="hero" aria-label="협회 소개 슬라이드">
  <div class="slider" data-slider>
    <div class="slides">{slide_html}</div>
    <div class="hero-text">
      <h1>재한 외국인 유학생들을 위한<br>교육후견인 역할을 합니다</h1>
      <p>한국에 유학을 온 외국인 학생들을 위해<br>안전하고 풍요로운 한국 생활을 지원합니다.</p>
    </div>
    <button class="arrow prev" type="button" aria-label="이전 사진"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M16 10H4m5-5-5 5 5 5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
    <button class="arrow next" type="button" aria-label="다음 사진"><svg width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M4 10h12m-5-5 5 5-5 5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
  </div>
  <div class="dots" role="tablist" aria-label="슬라이드 선택"></div>
</section>

<section class="section" id="news">
  <div class="circle c1"></div><div class="circle c2"></div>
  <div class="wrap">
    <div class="sec-head">
      <h2 class="sec-title">국제교육후견인협회<b>협회 소식</b></h2>
      <p class="sec-sub">국제교육후견인협회의 소식을 안내합니다.</p>
    </div>
    <div class="news-wrap">
      <div class="card board">
        <div class="board-group">
          <h3 class="board-title">공지사항 <a href="news.html#notice">더보기 +</a></h3>
          <ul>{''.join(li(p) for p in notice)}</ul>
        </div>
        <div class="board-group">
          <h3 class="board-title">협회 활동·언론보도 <a href="news.html">더보기 +</a></h3>
          <ul>{''.join(li(p) for p in press)}</ul>
        </div>
      </div>
      <div class="tiles">
        <a class="card tile" href="https://www.youtube.com/" target="_blank" rel="noopener"><img src="{I}yt.webp" alt="YouTube"><strong>IEGA 유튜브<br>채널</strong></a>
        <a class="card tile" href="https://www.tiktok.com/" target="_blank" rel="noopener"><img src="{I}tt.webp" alt="TikTok"><strong>IEGA 틱톡<br>채널</strong></a>
        <a class="card tile" href="https://www.nts.go.kr/" target="_blank" rel="noopener"><img src="{I}nts.webp" alt="국세청"><strong>국세청</strong></a>
        <a class="card tile" href="https://www.acrc.go.kr/" target="_blank" rel="noopener"><img src="{I}acrc.webp" alt="국민권익위원회"><strong>국민권익위원회</strong></a>
      </div>
    </div>
  </div>
</section>

<section class="section soft">
  <div class="circle c3"></div>
  <div class="wrap">
    <div class="sec-head">
      <h2 class="sec-title">국제교육후견인협회<b>최근 활동</b></h2>
      <p class="sec-sub">학생들과 함께한 최근 활동을 소개합니다.</p>
    </div>
    <div class="post-grid">{''.join(post_card(p) for p in latest)}</div>
    <div class="more-row"><a class="btn-line" href="news.html">활동 전체 보기 ›</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="intro">
      <div class="intro-photo"><img src="{I}ci.webp" alt="국제교육후견인협회 행사 사진" loading="lazy"></div>
      <div>
        <div class="quote-mark">“</div>
        <h2>한 명의 아이를 키우기 위해서는<br><span>한 마을의 노력</span>이 필요합니다.</h2>
        <p>국제교육후견인협회는 중등교육과정 외국인 유학생의 한국생활 지원을 위한 비영리기관입니다. 교육자(학교), 학부모, 사회와 제도, 그리고 국제교육후견인이 함께 미성년 외국인 유학생의 성장을 돕는 교육안전망을 만듭니다.</p>
        <a href="about.html" class="btn-line">협회소개 보기 ›</a>
      </div>
    </div>
  </div>
</section>

<section class="section soft" id="partners">
  <div class="circle c3"></div>
  <div class="wrap">
    <div class="sec-head">
      <p class="sec-eyebrow">Our Partners</p>
      <h2 class="sec-title inline" style="font-size:clamp(22px,2.4vw,30px);font-weight:700">국제교육후견인협회와 함께해주시는 분들</h2>
    </div>
  </div>
  <div class="partners-viewport"><div class="partners-track">{plogos}{plogos.replace('alt="', 'aria-hidden="true" alt="')}</div></div>
</section>
</main>
'''
    b.write('index.html', b.head(None, '(사)국제교육후견인협회는 한국에 유학 중인 미성년 외국인 학생들의 안전한 생활과 학업을 지원하는 비영리 사단법인입니다.', home=True)
            + b.header() + body + b.TAIL)

def gallery(prefix, n, alt):
    return '<div class="gallery">' + ''.join(f'<figure><img src="{PI}{prefix}_{k}.webp" alt="{alt}" loading="lazy"></figure>' for k in range(n)) + '</div>'

def related(cat_keys, words, n=3):
    picks = [p for p in POSTS if any(w in p['title'] for w in words)][:n]
    if not picks: return ''
    return f'<div class="block"><h2 class="h3">관련 <span>활동 소식</span></h2><div class="post-grid">{"".join(post_card(p) for p in picks)}</div></div>'

def build_pages():
    A, B = ('협회소개', 'about.html'), ('사업영역', 'research.html')
    AT, BT = b.MENU[0][2], b.MENU[1][2]

    b.page('about.html', '협회개요', '국제교육후견인협회의 설립 목적, CI, 역할을 소개합니다.', 'about', *A,
           '중등교육과정 외국인 유학생의 한국생활 지원을 위한 비영리기관입니다.', AT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="big-quote"><div class="quote-mark">“</div><p>"<span>한 명의 아이</span>를 키우기 위해서는<br><span>한 마을의 노력</span>이 필요합니다."</p></div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <div class="intro">
    <div class="card figure-card"><img src="{PI}about_0.webp" alt="국제교육후견인협회 CI: 교육자, 학부모, 사회와 제도, 국제교육후견인이 미성년 외국인 유학생을 둘러싼 구조" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">CI 소개</p>
      <p class="lead">함께 만드는 <span>교육안전망</span></p>
      <p>사단법인 국제교육후견인협회(International Educational Guardian Association)의 로고는 <strong>교육자(학교)</strong>와 한국어와 한국문화에 대한 이해가 미숙한 <strong>학부모</strong>, 이들을 보호하고 지원하는 한국의 <strong>사회와 제도</strong>, 그리고 이들 간의 원활한 소통과 협력을 위한 연결고리인 <strong>국제교육후견인</strong>이 함께 <strong>미성년 외국인 유학생</strong>의 성장을 돕는 교육안전망 구축의 의미를 가지고 있습니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body"><div class="wrap">
  <h2 class="h3">국제교육후견인의 <span>역할</span></h2>
  <p class="prose" style="color:var(--gray);margin:-10px 0 26px">미성년 외국인 유학생의 생활적응 및 학업지원으로 유학생활에 필요한 모든 과정에 대한 지원 및 관리를 수행합니다.</p>
  <div class="role-steps"><div>입국 지원</div><div>한국 생활 적응 지원</div><div>학교생활 적응 지원</div><div>체류관리 지원</div><div>상급학교 진학 지원</div></div>
  <div class="block intro">
    <div class="prose">
      <p class="eyebrow">협회개요</p>
      <p class="lead">미성년 외국인 유학생이 <span>건강한 사회 구성원</span>으로 성장하도록</p>
      <p>학령인구 감소에 따라 중등교육과정 미성년 외국인 유학생이 증가할 것으로 예상되며, 이에 따라 다양성과 문제들이 대두하고 대안을 마련해야 하는 필요성이 나날이 높아지고 있으나, 이들에 대한 사회적 인식 수준과 지원은 많이 부족한 상황입니다.</p>
      <p>전 세계가 1일 생활권이 되면서 국제적인 교류가 빈번해지고 한국으로 향하는 외국인들의 연령대도 점점 내려가는 추세이기에 교육취약계층 미성년 외국인 유학생의 수가 증가하고 있습니다. 미성년 외국인 유학생들이 문화와 언어가 다른 타국에서 성숙하고 건강한 사회 구성원으로 성장할 수 있도록 지원하기 위해 교육 전문가들이 모여 본 기관을 설립하였습니다.</p>
    </div>
    <div class="intro-photo"><img src="{PI}about_6.webp" alt="협회 업무협약 기념 사진" loading="lazy"></div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">협회 <span>개요</span></h2>
  <table class="info-table">
    <tr><th>법인명</th><td>(사)국제교육후견인협회</td></tr>
    <tr><th>영문명</th><td>International Educational Guardian Association (IEGA)</td></tr>
    <tr><th>이사장</th><td>이지희</td></tr>
    <tr><th>법인 형태</th><td>비영리 사단법인 (교육부 산하)</td></tr>
    <tr><th>고유번호</th><td>879-82-00528</td></tr>
    <tr><th>설립</th><td>2023년 9월 설립 추진 · 2024년 1월 최종 승인</td></tr>
    <tr><th>소재지</th><td>서울특별시 강서구 양천로 357, 7층</td></tr>
    <tr><th>연락처</th><td>02-6338-1730 · iega.koreaedu@gmail.com</td></tr>
  </table>
</div></section>''' + b.CTA)

    b.page('greeting.html', '인사말', '국제교육후견인협회 이지희 이사장의 인사말입니다.', 'about', *A, None, AT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="chair">
    <div class="chair-photo"><img src="{PI}greet_0.webp" alt="이지희 이사장" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">The greetings</p>
      <p class="lead">안녕하세요,<br>국제교육후견인협회의 이사장 <span>이지희</span>입니다.</p>
      <p>20여 년간 외국인 유학생을 돌보며 이들의 성장과 안전을 위해 헌신해 왔습니다. 국내의 미성년 외국인 유학생들이 늘어나는 교육 국제화의 흐름 가운데, 이들이 성장하는 과정에서 다양한 도움과 보호가 필요하다는 것을 절감하고 있습니다.</p>
      <p>국제교육후견인협회는 교육 전문가들이 모여 학교, 학부모, 사회와 제도, 그리고 미성년 외국인 유학생들 간의 원활한 소통과 협력을 도와 견고한 교육 안전망을 구축하고자 설립되었습니다. 특히 언어와 문화가 다른 외국인 학부모와 학생들에게는 원활한 소통을 위한 중간 역할을 할 수 있는 국제교육후견인이 필요합니다.</p>
      <p>저희는 미성년 외국인 유학생들이 국내에서 성숙하고 건강한 사회 구성원으로 성장할 수 있도록 지속적으로 상담하고 소통하며, 이들의 행복한 유학생활과 글로벌 인재로의 발전을 위해 최선을 다하고 있습니다.</p>
      <p>우리의 목표는 국내 교육 사각지대에 있는 미성년 외국인 유학생들을 위한 한국 내 사회적 보호자로서 국제화 시대에 발맞춘 교육 기반을 마련하는 것입니다. 국제교육후견인협회에 대한 많은 관심과 격려를 부탁드립니다.</p>
      <p>감사합니다.</p>
      <div class="sign">국제교육후견인협회 이사장 <img src="{PI}greet_1.webp" alt="이지희 서명" loading="lazy"></div>
    </div>
  </div>
</div></section>''')

    hist = [('hist_0', '2023.09', '국제교육후견인협회 설립 추진', '국제교육후견인협회는 중등교육과정의 외국인 유학생 지원을 목표로 설립 추진되었습니다. 한국의 교육 환경 개선과 국제 교류의 활성화를 위한 다양한 프로그램과 연구를 계획하고 있습니다.', True),
            ('hist_1', '2023.12', '제1회 중등교육과정 국제화 및 교육경쟁 강화를 위한 학술연구 포럼 주최', '중등교육과정의 국제화와 교육 경쟁력 강화를 위한 중요한 이슈들을 논의하였습니다. 전문가들과 교육자들이 모여 현 유학 시스템의 개선 방향과 글로벌 교육 트렌드에 대해 심도 있는 토론을 진행했습니다.', False),
            ('hist_2', '2024.01', '국제교육후견인협회 최종 승인 (교육부 산하)', '교육부 산하로 (사)국제교육후견인협회가 공식적으로 승인되었습니다. 이를 통해 보다 체계적이고 폭넓은 활동으로 중등교육과정 유학생들의 복지 및 교육 품질 향상에 기여하게 되었습니다.', True),
            ('hist_3', '2024.03', '유학생들을 위한 재능기부 프로그램 진행', '다양한 분야의 전문가들이 유학생들에게 자신의 지식과 기술을 나누어주는 봉사 활동으로, 학생들에게 실질적인 학습 기회와 멘토링을 제공했습니다.', False),
            ('hist_4', '2024.04', '“한·중 기초 교육 세미나” 포럼 참석', '중국 장가항 외국어학교가 주최하고 중국 교육 관계자와 한국의 고등학교 교장단(안양외고, 명덕외고, 한림연예예술고, 인천외고, 한영외고)이 참석한 포럼에 한국 대표단을 구성하여 참석하였습니다.', False)]
    later = [('2025.04', '서울여대·글로벌청소년센터와 업무협약', 71), ('2025.06', '서강대학교와 ‘국제교육후견’ 업무협약 체결', 101), ('2025.10', '북경어언대학교와 국제교육 교류 협력 업무협약', 128),
             ('2026.04', '2026학년도 회원교 10개 대학으로 확대', 134), ('2026.07', '제2회 한국대학 박람회 개최 (294명 참석)', 137)]
    pmap = {p['id']: p for p in POSTS}
    items = ''.join(f'<div class="tl-item"><div class="ph{" contain" if c else ""}"><img src="{PI}{f}.webp" alt="" loading="lazy"></div><div class="txt"><div class="y">{y}</div><h4>{t}</h4><p>{d}</p></div></div>' for f, y, t, d, c in hist)
    items += ''.join(f'<div class="tl-item"><div class="ph"><img src="{pmap[i]["thumb"]}" alt="" loading="lazy"></div><div class="txt"><div class="y">{y}</div><h4>{t}</h4><p><a class="btn-sm" href="post-{i}.html">관련 소식 보기</a></p></div></div>' for y, t, i in later if pmap.get(i) and pmap[i]['thumb'])
    b.page('history.html', '연혁', '국제교육후견인협회의 연혁입니다.', 'about', *A, '국제교육후견인협회의 연혁을 소개합니다.', AT,
           f'<section class="page-body"><div class="wrap"><div class="tl">{items}</div></div></section>')

    progs = [('guard_3', '안심 귀가 점검 및 야간 면담', '학생들의 일상적인 안전과 복지를 확인하고, 개인적인 상담을 통해 학생들이 겪을 수 있는 문제를 미리 파악하고 해결하는 데 도움을 줍니다.'),
             ('guard_0', '한국어 교육 및 문화 강좌 지원', '한국 문화를 깊이 있게 이해할 수 있는 기회를 제공합니다. 학생들이 한국 사회에 더 쉽게 적응하고 문화적 차이를 극복하는 데 중요한 역할을 합니다.'),
             ('guard_4', '온라인 한국어 수업', '시간과 장소에 구애받지 않고 한국어를 배울 수 있습니다. 맞춤형 학습 자료와 상호작용적 학습 방식으로 더 빠르고 효율적으로 배우도록 돕습니다.'),
             ('guard_5', '유학생 운동회 개최', '학생들이 서로 교류하고 친목을 다질 수 있는 활기찬 행사입니다. 스포츠와 레크리에이션으로 팀워크와 건강한 생활 습관을 기릅니다.'),
             ('guard_6', '경복궁 한복 체험', '한복을 입고 경복궁을 탐방하며 한국의 역사와 전통문화를 더 깊이 이해할 수 있는 기회를 제공합니다.'),
             ('guard_7', '생일 파티', '유학생들의 생일을 기념하는 특별한 파티로, 한국에서도 가족처럼 따뜻한 분위기를 경험하고 유대감을 강화합니다.')]
    b.page('guardian.html', '교육 후견인 사업', '미성년 외국인 유학생의 생활과 학업을 교육후견인이 가까이에서 살핍니다.', 'biz', *B,
           '국제교육후견인협회의 교육 후견인 사업을 소개합니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{PI}guard_1.webp" alt="유학생 응원 행사" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">한국 생활에 <span>빠르게 적응</span>하고<br>안전하게 생활할 수 있도록</p>
      <p>유학생들이 한국에서의 생활에 빠르게 적응하고 안전하게 생활할 수 있도록 다방면에서 지원합니다. 맞춤형 한국어 교육과 문화 강좌를 지원함으로써 학생들의 언어 능력 향상과 문화적 이해를 깊게 하며, 다채로운 문화 체험을 통해 한국 생활을 보다 즐겁게 만듭니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">지원 <span>프로그램</span></h2>
  <div class="prog-grid">{''.join(f'<div class="card prog"><div class="th"><img src="{PI}{f}.webp" alt="{t}" loading="lazy"></div><div class="info"><h4>{t}</h4><p>{d}</p></div></div>' for f, t, d in progs)}</div>
  {related(None, ['문화체험', '체험', '케이팝', '퍼스널컬러', 'K-웨이브'])}
</div></section>''')

    b.page('research.html', '학술 연구 사업', '한국 유학의 질적, 양적 성장을 선도하는 학술 연구를 진행합니다.', 'biz', *B,
           '국제교육후견인협회의 학술 연구 사업을 소개합니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{PI}res_2.webp" alt="학술연구 포럼 단체 사진" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">한국 유학의 <span>질적, 양적 성장</span>을 선도합니다</p>
      <p>국제교육후견인협회는 한국 유학의 질적, 양적 성장을 선도하는 깊이 있는 학술 연구를 진행합니다. 이 연구는 유학생과 국제 교육 분야에 실질적인 변화를 가져오는 혁신적인 아이디어를 제공하며, 학계와 정책 결정자들에게 새로운 시각을 제시하고 있습니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">학술 포럼 <span>개최</span></h2>
  {gallery('res', 8, '학술 포럼 현장')}
  {related(None, ['포럼', '연구'])}
</div></section>''')

    b.page('exchange.html', '국제교육교류사업', '국내외 학교 및 교육기관 간 교류 활동을 주관합니다.', 'biz', *B,
           '국제교육후견인협회의 국제 교육 교류 사업을 소개합니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{PI}exch_4.webp" alt="입시설명회 현장" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">교육 국제화 활성화와 <span>글로벌 인재 육성</span></p>
      <p>국내·외 학교 및 교육기관 간 교류 활동을 주관하여, 교육 국제화 활성화 및 글로벌 인재 육성을 지원하고 있습니다. 대학과 고등학교를 잇는 한국대학 박람회와 외국인 전형 입시설명회도 매년 열고 있습니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">국제 교육 <span>교류 사업</span></h2>
  {gallery('exch', 8, '국제 교육 교류 활동')}
  {related(None, ['업무협약', 'MOU', '박람회', '입시설명회', '입학설명회', '방문'])}
</div></section>''')

    unis = ['경희대학교', '명지대학교', '서강대학교', '서울여자대학교', '성균관대학교', '수원대학교', '숭실대학교', '이화여자대학교', '한국외국어대학교', '한양대학교']
    b.page('members.html', '협력기관', '국제교육후견인협회와 함께하는 회원 대학과 협력기관입니다.', 'members', '협력기관', 'members.html',
           '국제교육후견인협회와 함께해주시는 기관들입니다.', b.MENU[5][2], f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <h2 class="h3">2026학년도 <span>회원 대학교</span></h2>
  <div class="member-grid">{''.join(f'<div class="member">{u}</div>' for u in unis)}</div>
  <div class="block">
    <h2 class="h3">함께해주시는 <span>기관과 학교</span></h2>
    <div class="logo-grid">{''.join(f'<div class="card"><img src="{I}{f}.webp" alt="{n}" loading="lazy"></div>' for f, n in b.PARTNERS)}<div class="card" style="font-weight:700;color:var(--blue);text-align:center">충청북도<br>K-가디언</div></div>
  </div>
</div></section>
<section class="page-body soft" id="sponsors"><div class="wrap">
  <h2 class="h3">협력 기관 <span>전체 목록</span></h2>
  <div class="cards two">
    <div class="card figure-card"><img src="{PI}partner_0.webp" alt="해외 협력 기관 목록" loading="lazy"></div>
    <div class="card figure-card"><img src="{PI}partner_1.webp" alt="국내 협력 기관 목록" loading="lazy"></div>
  </div>
  <div class="block cards">
    <div class="card"><h4>함께하실 기관을 찾습니다</h4><p>학교, 교육기관, 지자체, 기업 등 유학생 지원에 뜻을 함께하실 곳의 연락을 기다립니다.</p><a class="btn-line" href="join.html#inquiry">협력 문의하기 ›</a></div>
  </div>
</div></section>''')


if __name__ == '__main__':
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT + '/img/pages'); os.makedirs(OUT + '/img/posts')
    for f in os.listdir('img'):
        if f.endswith('.webp'): shutil.copy('img/' + f, f'{OUT}/img/{f}')
    for d in ('pages', 'posts'):
        for f in os.listdir('img/' + d): shutil.copy(f'img/{d}/{f}', f'{OUT}/img/{d}/{f}')
    open(OUT + '/style.css', 'w', encoding='utf-8').write(open('theme.css', encoding='utf-8').read() + EXTRA_CSS)
    open(OUT + '/script.js', 'w', encoding='utf-8').write(b.JS + JS_EXTRA)
    b.build_pages()          # 조직도·오시는길·회원가입·후원·개인정보 등 공통 페이지
    build_pages()            # 기존 사이트 내용·사진으로 바뀐 페이지
    build_news()
    build_index()
    # og 이미지: 외부 서버 대신 자체 파일
    for f in os.listdir(OUT):
        if f.endswith('.html'):
            p = os.path.join(OUT, f); s = open(p, encoding='utf-8').read()
            s = s.replace('https://cdn.iega.m-z.kr/assets/images/slice-1891.png', 'img/og.jpg')
            open(p, 'w', encoding='utf-8').write(s)
    print(len([f for f in os.listdir(OUT) if f.endswith('.html')]), 'pages')
