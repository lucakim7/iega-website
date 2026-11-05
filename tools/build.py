# -*- coding: utf-8 -*-
"""IEGA 사이트 생성기: 공통 헤더/푸터/스타일로 모든 페이지를 만든다."""
import os, re, shutil

SRC = 'index.html'
OUT = 'site'
src = open(SRC, encoding='utf-8').read()

base_css = re.search(r'<style>\n(.*?)</style>', src, re.S).group(1)
home_main = re.search(r'</nav>\n(.*?)<footer>', src, re.S).group(1)

LINKMAP = {
    'pages/협회개요': 'about.html', 'pages/연혁': 'history.html', 'pages/인사말': 'greeting.html',
    'pages/조직도': 'organization.html', 'pages/오시는길': 'location.html',
    'pages/학술연구사업': 'research.html', 'pages/교육후견인사업': 'guardian.html',
    'pages/국제교육교류사업': 'exchange.html',
    'pages/회원가입문의': 'join.html#inquiry', 'pages/회원가입': 'join.html',
    'pages/후원문의': 'support.html#inquiry', 'pages/연간기부금모금액내역': 'support.html#report',
    'pages/활용실적내역': 'support.html#report', 'pages/협력기관': 'members.html',
    'pages/후원단체': 'members.html',
    'category/협회활동/언론보도': 'news.html#press', 'category/협회활동/공지사항': 'news.html#notice',
}
def localize(html):
    for k, v in LINKMAP.items():
        html = html.replace(f'https://iega.or.kr/{k}"', f'{v}"')
    return html

home_main = localize(home_main)
# 메인의 회원교 섹션 아래에 '전체 보기' 링크 추가
home_main = home_main.replace(
    '<div class="partner-chip">해외 협력<b>북경어언대학교</b></div>\n  </div>',
    '<div class="partner-chip">해외 협력<b>북경어언대학교</b></div>\n  </div>\n  <div class="center" style="margin-top:36px"><a href="members.html" class="text-link">회원교·협력기관 자세히 보기 →</a></div>')

EXTRA_CSS = r"""
  /* ═════ 공통 추가: 드롭다운 메뉴 ═════ */
  .nav-links > li { position: relative; }
  .nav-links .sub {
    position: absolute; top: calc(100% + 22px); left: 50%; transform: translate(-50%, 6px);
    min-width: 168px; list-style: none; background: var(--white); border-radius: 4px;
    box-shadow: 0 12px 32px rgba(13,34,64,0.18); padding: 8px 0;
    opacity: 0; visibility: hidden; transition: opacity .2s, transform .2s, visibility .2s;
  }
  .nav-links .sub::before { content: ''; position: absolute; top: -24px; left: 0; right: 0; height: 24px; }
  .nav-links > li:hover .sub, .nav-links > li:focus-within .sub { opacity: 1; visibility: visible; transform: translate(-50%, 0); }
  .nav-links .sub a { display: block; padding: 10px 20px; font-size: 14px; color: var(--navy); white-space: nowrap; }
  .nav-links .sub a::after { display: none; }
  .nav-links .sub a:hover { background: var(--cream); color: var(--navy); }
  .nav-links > li > a.active { color: var(--gold-light); }
  .nav-links > li > a.active::after { width: 100%; }

  /* ═════ 하위 페이지 ═════ */
  .page-hero {
    background: var(--navy); position: relative; overflow: hidden;
    padding: 150px var(--pad) 70px;
  }
  .page-hero .hero-bg-grid, .page-hero .hero-bg-glow { pointer-events: none; }
  .page-hero-inner { position: relative; z-index: 1; }
  .crumb { font-size: 13px; color: rgba(255,255,255,0.5); margin-bottom: 18px; }
  .crumb a { color: rgba(255,255,255,0.5); text-decoration: none; }
  .crumb a:hover { color: var(--gold-light); }
  .crumb span { margin: 0 8px; }
  .page-hero h1 {
    font-family: 'Noto Serif KR', serif; font-size: clamp(30px, 4.2vw, 50px);
    font-weight: 600; color: var(--white); line-height: 1.3;
  }
  .page-hero p { margin-top: 16px; font-size: 17px; color: rgba(255,255,255,0.65); font-weight: 300; max-width: 640px; line-height: 1.8; }

  .subtabs {
    background: var(--white); border-bottom: 1px solid var(--gray-light);
    padding: 0 var(--pad); display: flex; gap: 6px; overflow-x: auto; scrollbar-width: none;
    position: sticky; top: 70px; z-index: 50;
  }
  .subtabs::-webkit-scrollbar { display: none; }
  .subtabs a {
    flex-shrink: 0; padding: 20px 18px; font-size: 15px; color: var(--gray-dark);
    text-decoration: none; border-bottom: 2px solid transparent; transition: color .2s, border-color .2s;
  }
  .subtabs a:hover { color: var(--navy); }
  .subtabs a.on { color: var(--navy); font-weight: 700; border-bottom-color: var(--gold); }

  .page-body { padding: 96px var(--pad); }
  .page-body.cream { background: var(--cream); }
  .narrow { max-width: 960px; }
  .narrow.mid { margin-left: auto; margin-right: auto; }
  .lead { font-family: 'Noto Serif KR', serif; font-size: 23px; font-weight: 600; color: var(--navy); line-height: 1.65; margin-bottom: 28px; }
  .prose p { font-size: 16px; color: var(--gray-dark); line-height: 1.95; font-weight: 300; margin-bottom: 18px; }
  .prose p strong { color: var(--navy); font-weight: 500; }
  .h3 { font-family: 'Noto Serif KR', serif; font-size: 24px; font-weight: 600; color: var(--navy); margin-bottom: 24px; }
  .block + .block { margin-top: 80px; }

  .cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
  .cards.two { grid-template-columns: repeat(2, 1fr); }
  .cards.four { grid-template-columns: repeat(4, 1fr); }
  .card {
    background: var(--white); border: 1px solid var(--gray-light); border-radius: 4px; padding: 32px 28px;
    border-top: 2px solid var(--gold);
  }
  .cream .card { border-color: var(--gray-light); border-top-color: var(--gold); }
  .card .num { font-family: 'Playfair Display', serif; font-size: 30px; color: var(--gold); line-height: 1; margin-bottom: 14px; display: block; }
  .card h4 { font-size: 18px; color: var(--navy); font-weight: 500; margin-bottom: 10px; line-height: 1.5; }
  .card p { font-size: 15px; color: var(--gray-dark); line-height: 1.8; font-weight: 300; }
  .card ul { list-style: none; margin-top: 4px; }
  .card li { font-size: 15px; color: var(--gray-dark); line-height: 1.7; padding: 6px 0 6px 16px; position: relative; font-weight: 300; }
  .card li::before { content: ''; position: absolute; left: 0; top: 15px; width: 6px; height: 6px; border-radius: 50%; background: var(--gold); }

  .info-table { width: 100%; border-collapse: collapse; border-top: 2px solid var(--navy); }
  .info-table th, .info-table td { padding: 18px 20px; border-bottom: 1px solid var(--gray-light); font-size: 15px; text-align: left; vertical-align: top; }
  .info-table th { width: 180px; background: var(--cream); color: var(--navy); font-weight: 500; }
  .info-table td { color: var(--gray-dark); }

  .signature { margin-top: 40px; text-align: right; color: var(--gray-dark); font-size: 15px; }
  .signature strong { display: block; font-family: 'Noto Serif KR', serif; font-size: 24px; color: var(--navy); margin-top: 6px; }

  .year-group + .year-group { margin-top: 56px; }
  .year-label { font-family: 'Playfair Display', serif; font-size: 40px; color: var(--gold); line-height: 1; margin-bottom: 20px; }
  .year-list { list-style: none; border-top: 1px solid var(--gray-light); }
  .year-list li { display: grid; grid-template-columns: 90px 1fr; gap: 24px; padding: 20px 0; border-bottom: 1px solid var(--gray-light); }
  .year-list .m { font-weight: 700; color: var(--navy); font-size: 15px; }
  .year-list b { display: block; font-size: 16px; color: var(--navy); font-weight: 500; margin-bottom: 4px; }
  .year-list span { font-size: 15px; color: var(--gray-dark); font-weight: 300; line-height: 1.7; }

  .org { display: flex; flex-direction: column; align-items: center; gap: 0; }
  .org-node {
    background: var(--white); border: 1px solid var(--gray-light); border-radius: 4px; padding: 16px 28px;
    font-size: 16px; color: var(--navy); font-weight: 500; text-align: center; min-width: 180px;
  }
  .org-node.top { background: var(--navy); color: var(--white); border-color: var(--navy); }
  .org-node.top small { display: block; color: var(--gold-light); font-size: 13px; font-weight: 400; margin-top: 2px; }
  .org-node.gold { background: var(--gold); border-color: var(--gold); }
  .org-line { width: 1px; height: 28px; background: var(--gold); }
  .org-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; width: 100%; max-width: 720px; position: relative; padding-top: 28px; }
  .org-row::before { content: ''; position: absolute; top: 0; left: 16.66%; right: 16.66%; height: 1px; background: var(--gold); }
  .org-row .org-node { position: relative; min-width: 0; }
  .org-row .org-node::before { content: ''; position: absolute; top: -28px; left: 50%; width: 1px; height: 28px; background: var(--gold); }

  .map-wrap { border: 1px solid var(--gray-light); border-radius: 4px; overflow: hidden; height: 420px; background: var(--cream); }
  .map-wrap iframe { width: 100%; height: 100%; border: 0; display: block; }
  .map-btns { display: flex; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
  .btn-sm {
    display: inline-block; padding: 11px 20px; border: 1px solid var(--navy); border-radius: 4px; font-size: 14px;
    color: var(--navy); text-decoration: none; transition: all .2s; font-weight: 500;
  }
  .btn-sm:hover { background: var(--navy); color: var(--white); }
  .btn-sm.gold { background: var(--gold); border-color: var(--gold); }
  .btn-sm.gold:hover { background: var(--navy); border-color: var(--navy); color: var(--white); }

  .chips { display: flex; flex-wrap: wrap; gap: 8px; }
  .chips span { font-size: 14px; color: var(--navy); background: var(--cream); border: 1px solid var(--gray-light); padding: 7px 14px; border-radius: 20px; }

  .highlight {
    display: grid; grid-template-columns: auto 1fr; gap: 40px; align-items: center;
    background: var(--navy); border-radius: 4px; padding: 44px 48px; color: var(--white);
  }
  .highlight .big { font-family: 'Playfair Display', serif; font-size: 72px; color: var(--gold); line-height: 1; }
  .highlight .big small { font-family: 'Noto Sans KR', sans-serif; font-size: 20px; color: var(--white); margin-left: 4px; }
  .highlight h4 { font-family: 'Noto Serif KR', serif; font-size: 21px; font-weight: 600; margin-bottom: 10px; line-height: 1.5; }
  .highlight p { font-size: 15px; color: rgba(255,255,255,0.68); line-height: 1.8; font-weight: 300; }
  .highlight a { color: var(--gold-light); font-size: 14px; display: inline-block; margin-top: 12px; text-decoration: none; }

  .post-list { list-style: none; border-top: 2px solid var(--navy); }
  .post-list li a {
    display: grid; grid-template-columns: 110px 1fr auto; gap: 24px; align-items: center;
    padding: 22px 8px; border-bottom: 1px solid var(--gray-light); text-decoration: none; transition: background .2s;
  }
  .post-list li a:hover { background: var(--cream); }
  .post-list .d { font-size: 14px; color: var(--gray-mid); }
  .post-list .t { font-size: 16px; color: var(--navy); font-weight: 500; line-height: 1.55; }
  .post-list .t small { display: block; font-size: 14px; color: var(--gray-dark); font-weight: 300; margin-top: 4px; }
  .post-list .go { color: var(--gold); font-size: 14px; }
  .more-row { margin-top: 28px; text-align: center; }

  .steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; counter-reset: s; }
  .step { padding: 28px; border: 1px solid var(--gray-light); margin-left: -1px; background: var(--white); }
  .step::before { counter-increment: s; content: 'STEP 0' counter(s); display: block; font-size: 12px; letter-spacing: 2px; color: var(--gold); font-weight: 700; margin-bottom: 12px; }
  .step h4 { font-size: 17px; color: var(--navy); font-weight: 500; margin-bottom: 8px; }
  .step p { font-size: 14px; color: var(--gray-dark); line-height: 1.75; font-weight: 300; }

  .pending {
    border: 1px dashed var(--gray-mid); border-radius: 4px; padding: 36px 28px; text-align: center; background: var(--white);
  }
  .pending b { display: block; font-size: 17px; color: var(--navy); font-weight: 500; margin-bottom: 8px; }
  .pending span { font-size: 15px; color: var(--gray-dark); font-weight: 300; }

  /* 문의 폼 */
  .form-wrap { display: grid; grid-template-columns: 1fr 1.4fr; gap: 64px; align-items: start; }
  .form { background: var(--white); border: 1px solid var(--gray-light); border-radius: 4px; padding: 40px; }
  .field { margin-bottom: 20px; }
  .field label, .field .lbl { display: block; font-size: 14px; color: var(--navy); font-weight: 500; margin-bottom: 8px; }
  .field label em, .field .lbl em { color: #B4442C; font-style: normal; margin-left: 2px; }
  .field input[type=text], .field input[type=tel], .field input[type=email], .field input[type=number], .field textarea {
    width: 100%; padding: 13px 14px; border: 1px solid #D6D1C7; border-radius: 4px; font-size: 15px;
    font-family: inherit; color: var(--text); background: var(--white); transition: border-color .2s;
  }
  .field textarea { min-height: 130px; resize: vertical; }
  .field input:focus, .field textarea:focus { outline: none; border-color: var(--gold); box-shadow: 0 0 0 3px rgba(201,162,39,0.15); }
  .radios { display: flex; flex-wrap: wrap; gap: 8px; }
  .radios label { margin: 0; cursor: pointer; }
  .radios input { position: absolute; opacity: 0; pointer-events: none; }
  .radios span {
    display: inline-block; padding: 10px 16px; border: 1px solid #D6D1C7; border-radius: 4px; font-size: 14px;
    color: var(--gray-dark); font-weight: 400; transition: all .15s;
  }
  .radios input:checked + span { background: var(--navy); border-color: var(--navy); color: var(--white); }
  .radios input:focus-visible + span { box-shadow: 0 0 0 3px rgba(201,162,39,0.35); }
  .consent { background: var(--cream); border-radius: 4px; padding: 18px; font-size: 13px; color: var(--gray-dark); line-height: 1.75; margin-bottom: 14px; }
  .consent b { color: var(--navy); }
  .check { display: flex; gap: 10px; align-items: flex-start; font-size: 14px; color: var(--navy); margin-bottom: 24px; cursor: pointer; }
  .check input { margin-top: 3px; width: 18px; height: 18px; accent-color: var(--navy); flex-shrink: 0; }
  .submit {
    width: 100%; background: var(--gold); color: var(--navy); border: 0; border-radius: 4px; padding: 17px;
    font-size: 16px; font-weight: 700; font-family: inherit; cursor: pointer; transition: background .2s;
  }
  .submit:hover { background: var(--gold-light); }
  .hidden { display: none; }

  /* 하위 페이지 하단 문의 띠 */
  .cta-strip {
    background: var(--navy-mid); padding: 56px var(--pad);
    display: flex; justify-content: space-between; align-items: center; gap: 32px; flex-wrap: wrap;
  }
  .cta-strip h3 { font-family: 'Noto Serif KR', serif; font-size: 26px; color: var(--white); font-weight: 600; margin-bottom: 6px; }
  .cta-strip p { font-size: 15px; color: rgba(255,255,255,0.6); font-weight: 300; }
  .cta-strip .btns { display: flex; gap: 12px; flex-wrap: wrap; }
  .btn-outline-w {
    border: 1px solid rgba(255,255,255,0.35); color: var(--white); padding: 14px 24px; border-radius: 4px;
    font-size: 15px; text-decoration: none; transition: all .2s;
  }
  .btn-outline-w:hover { border-color: var(--gold); color: var(--gold-light); }

  @media (max-width: 1100px) {
    .cards.four { grid-template-columns: repeat(2, 1fr); }
  }
  @media (max-width: 900px) {
    .nav-links .sub {
      position: static; transform: none; opacity: 1; visibility: visible; box-shadow: none;
      background: transparent; padding: 0 0 8px 14px; min-width: 0;
    }
    .nav-links .sub::before { display: none; }
    .nav-links > li:hover .sub, .nav-links > li:focus-within .sub { transform: none; }
    .nav-links .sub a { color: rgba(255,255,255,0.6); padding: 9px 4px; font-size: 14px; border-bottom: 0; }
    .nav-links .sub a:hover { background: transparent; color: var(--gold-light); }
    .nav-links { max-height: calc(100vh - 70px); overflow-y: auto; }
    .cards, .cards.two { grid-template-columns: 1fr; }
    .form-wrap { grid-template-columns: 1fr; gap: 36px; }
    .steps { grid-template-columns: 1fr; }
    .step { margin-left: 0; margin-top: -1px; }
    .highlight { grid-template-columns: 1fr; gap: 16px; padding: 36px 28px; }
  }
  @media (max-width: 600px) {
    .page-hero { padding: 116px var(--pad) 48px; }
    .page-hero p { font-size: 16px; }
    .subtabs { top: 64px; padding: 0 8px; }
    .subtabs a { padding: 16px 12px; font-size: 14px; }
    .page-body { padding: 64px var(--pad); }
    .lead { font-size: 20px; }
    .cards.four { grid-template-columns: 1fr; }
    .info-table th, .info-table td { display: block; width: 100%; padding: 12px 14px; }
    .info-table th { border-bottom: 0; padding-bottom: 6px; }
    .year-list li { grid-template-columns: 1fr; gap: 4px; }
    .org-row { grid-template-columns: 1fr; padding-top: 0; }
    .org-row::before, .org-row .org-node::before { display: none; }
    .org-row .org-node { margin-top: 10px; }
    .map-wrap { height: 300px; }
    .post-list li a { grid-template-columns: 1fr; gap: 6px; padding: 18px 4px; }
    .post-list .go { display: none; }
    .form { padding: 26px 20px; }
    .highlight .big { font-size: 56px; }
    .cta-strip h3 { font-size: 22px; }
  }
"""

JS = r"""// 모바일 메뉴 열고 닫기
const nav = document.querySelector('nav');
const toggle = document.querySelector('.nav-toggle');
if (toggle) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
    toggle.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
  });
  document.querySelectorAll('.nav-links a').forEach(a =>
    a.addEventListener('click', () => { nav.classList.remove('open'); toggle.setAttribute('aria-expanded', false); })
  );
}

// 계좌번호 복사
document.querySelectorAll('[data-copy]').forEach(btn => {
  btn.addEventListener('click', async () => {
    const label = btn.textContent;
    try { await navigator.clipboard.writeText(btn.dataset.copy); btn.textContent = '복사되었습니다 ✓'; }
    catch (e) { btn.textContent = '1005-004-624265'; }
    setTimeout(() => { btn.textContent = label; }, 2000);
  });
});

// 후원 금액 '직접 입력' 선택 시 입력칸 표시
document.querySelectorAll('input[name="amount"]').forEach(r => {
  r.addEventListener('change', () => {
    const custom = document.getElementById('amount-custom');
    if (!custom) return;
    const show = document.querySelector('input[name="amount"]:checked').value === '직접 입력';
    custom.classList.toggle('hidden', !show);
    custom.querySelector('input').required = show;
  });
});

// 회원 유형 '단체' 선택 시 기관명 칸 표시
document.querySelectorAll('input[name="member_type"]').forEach(r => {
  r.addEventListener('change', () => {
    const org = document.getElementById('org-field');
    if (!org) return;
    const show = document.querySelector('input[name="member_type"]:checked').value === '단체 회원';
    org.classList.toggle('hidden', !show);
  });
});
"""

MENU = [
    ('협회소개', 'about', [('협회개요', 'about.html'), ('인사말', 'greeting.html'), ('연혁', 'history.html'),
                         ('조직도', 'organization.html'), ('오시는 길', 'location.html')]),
    ('사업영역', 'biz', [('학술 연구 사업', 'research.html'), ('교육 후견인 사업', 'guardian.html'),
                       ('국제교육교류사업', 'exchange.html')]),
    ('협회활동', 'news', [('공지사항', 'news.html#notice'), ('언론보도', 'news.html#press')]),
    ('회원교', 'members', [('회원교·협력기관', 'members.html')]),
    ('후원', 'support', [('후원 안내', 'support.html'), ('후원 문의', 'support.html#inquiry'),
                        ('기부금 공개', 'support.html#report')]),
]

def nav_html(active=None):
    items = []
    for label, key, subs in MENU:
        cls = ' class="active"' if key == active else ''
        first = subs[0][1]
        if len(subs) > 1:
            sub = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in subs)
            items.append(f'    <li><a href="{first}"{cls}>{label}</a><ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'    <li><a href="{first}"{cls}>{label}</a></li>')
    items.append('    <li><a href="join.html" class="nav-cta">회원가입</a></li>')
    return f'''<nav id="top">
  <a href="index.html" class="nav-logo" aria-label="국제교육후견인협회 홈">
    <div class="nav-logo-badge">IEGA</div>
    <div class="nav-logo-text">
      <span class="nav-logo-en">IEGA</span>
      <span class="nav-logo-kr">국제교육후견인협회</span>
    </div>
  </a>
  <button class="nav-toggle" aria-label="메뉴 열기" aria-expanded="false"><span></span></button>
  <ul class="nav-links">
{chr(10).join(items)}
  </ul>
</nav>'''

FOOTER = '''<footer>
  <div class="footer-top">
    <div>
      <div class="footer-brand-name">(사)국제교육후견인협회</div>
      <div class="footer-info">
        이사장 이지희 · 고유번호 879-82-00528<br>
        서울특별시 강서구 양천로 357, 7층<br>
        전화 <a href="tel:02-6338-1730">02-6338-1730</a> · 이메일 <a href="mailto:iega.koreaedu@gmail.com">iega.koreaedu@gmail.com</a><br>
        후원계좌 우리은행 1005-004-624265 (사단법인 국제교육후견인협회)
      </div>
    </div>
    <div class="footer-cols">
      <div class="footer-col">
        <div class="footer-col-title">협회소개</div>
        <ul>
          <li><a href="about.html">협회개요</a></li>
          <li><a href="greeting.html">인사말</a></li>
          <li><a href="history.html">연혁</a></li>
          <li><a href="organization.html">조직도</a></li>
          <li><a href="location.html">오시는 길</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">사업영역</div>
        <ul>
          <li><a href="research.html">학술 연구 사업</a></li>
          <li><a href="guardian.html">교육 후견인 사업</a></li>
          <li><a href="exchange.html">국제교육교류사업</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">협회활동</div>
        <ul>
          <li><a href="news.html#notice">공지사항</a></li>
          <li><a href="news.html#press">언론보도</a></li>
          <li><a href="members.html">회원교·협력기관</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">참여</div>
        <ul>
          <li><a href="join.html">회원가입 안내</a></li>
          <li><a href="join.html#inquiry">회원가입 문의</a></li>
          <li><a href="support.html#inquiry">후원 문의</a></li>
          <li><a href="support.html#report">기부금 공개</a></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 (사)국제교육후견인협회 IEGA. All rights reserved.</span>
    <div>
      <a href="privacy.html"><b style="color:rgba(255,255,255,0.6)">개인정보처리방침</b></a>
      <a href="https://www.nts.go.kr/" target="_blank" rel="noopener">국세청</a>
      <a href="https://www.acrc.go.kr/" target="_blank" rel="noopener">국민권익위원회</a>
    </div>
  </div>
</footer>'''

CTA = '''<div class="cta-strip">
  <div>
    <h3>궁금한 점이 있으신가요?</h3>
    <p>회원가입, 후원, 협력에 관한 문의는 언제든 편하게 연락 주세요.</p>
  </div>
  <div class="btns">
    <a href="tel:02-6338-1730" class="btn-primary">02-6338-1730</a>
    <a href="mailto:iega.koreaedu@gmail.com" class="btn-outline-w">이메일 문의</a>
  </div>
</div>'''

def head(title, desc):
    full = '(사)국제교육후견인협회 IEGA' if title is None else f'{title} | 국제교육후견인협회'
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="국제교육후견인협회">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://cdn.iega.m-z.kr/assets/images/slice-1891.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230D2240'/%3E%3Ctext x='32' y='42' font-family='Georgia,serif' font-size='26' font-weight='700' fill='%23C9A227' text-anchor='middle'%3EIE%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;600;700&family=Noto+Sans+KR:wght@300;400;500;700&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
'''

def page(fname, title, desc, active, section_name, section_href, hero_title, hero_sub, tabs, body, cta=True):
    tabs_html = ''
    if tabs:
        on = ' class="on"'
        tabs_html = '<div class="subtabs">' + ''.join(
            f'<a href="{h}"{on if h == fname else ""}>{t}</a>' for t, h in tabs) + '</div>\n'
    crumb = f'<a href="index.html">홈</a><span>›</span><a href="{section_href}">{section_name}</a><span>›</span>{title}'
    html = head(title, desc) + nav_html(active) + f'''

<header class="page-hero">
  <div class="hero-bg-grid"></div>
  <div class="hero-bg-glow"></div>
  <div class="page-hero-inner">
    <div class="crumb">{crumb}</div>
    <h1>{hero_title}</h1>
    {f"<p>{hero_sub}</p>" if hero_sub else ""}
  </div>
</header>
{tabs_html}
{body}
{CTA if cta else ""}
{FOOTER}
<script src="script.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)

ABOUT_TABS = MENU[0][2]
BIZ_TABS = MENU[1][2]
SUPPORT_TABS = [('후원 안내', 'support.html'), ('회원가입 안내', 'join.html'), ('회원교·협력기관', 'members.html')]

def consent_block(purpose):
    return f'''<div class="consent">
  <b>개인정보 수집·이용 안내</b><br>
  · 수집 항목: 이름, 연락처, 이메일, 문의 내용<br>
  · 이용 목적: {purpose}<br>
  · 보유 기간: 문의 처리 완료 후 1년간 보관 후 파기<br>
  동의를 거부하실 수 있으나, 이 경우 온라인 문의 접수가 어렵습니다. 전화(02-6338-1730)로도 문의하실 수 있습니다.
  자세한 내용은 <a href="privacy.html">개인정보처리방침</a>을 확인해 주세요.
</div>
<label class="check"><input type="checkbox" name="privacy_agree" value="동의" required> 개인정보 수집·이용에 동의합니다. (필수)</label>'''


if __name__ == '__main__':
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8').write(base_css + EXTRA_CSS)
    open(os.path.join(OUT, 'script.js'), 'w', encoding='utf-8').write(JS)

    # ── 메인 ──
    home = head(None, '(사)국제교육후견인협회는 한국에 유학 중인 미성년 외국인 학생들의 안전한 생활과 학업을 지원하는 비영리 사단법인입니다.') \
        .replace('<meta property="og:image"', '<meta property="og:url" content="https://iega.or.kr">\n<meta property="og:image"')
    home += nav_html() + '\n' + home_main + FOOTER + '\n<script src="script.js"></script>\n</body>\n</html>\n'
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(home)

    import pages  # 하위 페이지 내용
    pages.build(page, ABOUT_TABS, BIZ_TABS, SUPPORT_TABS, consent_block, head, nav_html, FOOTER)
    print('built:', sorted(os.listdir(OUT)))
