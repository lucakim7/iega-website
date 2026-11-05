# -*- coding: utf-8 -*-
"""IEGA 사이트 v2 — iega.or.kr 디자인을 따른 버전. 결과물: site2/"""
import os, shutil

OUT = 'site2'
I = 'img/'

ICON = {
 'building': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6"/><path d="M3 21h18"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'book': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/><path d="M8 7h7M8 11h5"/></svg>',
 'hands': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="7" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/></svg>',
 'globe': '<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
}

MENU = [
    ('협회소개', 'about', [('협회개요', 'about.html'), ('연혁', 'history.html'), ('인사말', 'greeting.html'),
                         ('조직도', 'organization.html'), ('오시는길', 'location.html')]),
    ('사업영역', 'biz', [('학술 연구 사업', 'research.html'), ('교육 후견인 사업', 'guardian.html'),
                       ('국제교육교류사업', 'exchange.html')]),
    ('협회활동', 'news', [('공지사항', 'news.html#notice'), ('언론보도', 'news.html#press')]),
    ('회원가입', 'join', [('회원가입', 'join.html'), ('회원가입 문의', 'join.html#inquiry')]),
    ('후원', 'support', [('후원문의', 'support.html#inquiry'), ('연간 기부금모금액 내역', 'support.html#report'),
                        ('활용실적 내역', 'support.html#report')]),
    ('협력기관', 'members', [('협력 기관', 'members.html'), ('후원 단체', 'members.html#sponsors')]),
]

def header(active=None):
    items = []
    for label, key, subs in MENU:
        cls = ' class="active"' if key == active else ''
        sub = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in subs)
        items.append(f'<li><a href="{subs[0][1]}"{cls}>{label}</a><ul class="sub">{sub}</ul></li>')
    items.append('<li><a href="join.html" class="btn-join">회원가입 <span aria-hidden="true">›</span></a></li>')
    return f'''<header class="site-header">
  <div class="wrap">
    <a href="index.html" class="logo" aria-label="사단법인 국제교육후견인협회 홈"><img src="{I}logo.webp" alt="사단법인 국제교육후견인협회 IEGA" width="244" height="52"></a>
    <button class="menu-btn" type="button" aria-label="메뉴 열기" aria-expanded="false"><span></span></button>
    <ul class="gnb">{''.join(items)}</ul>
  </div>
</header>
<aside class="quick" aria-label="빠른 메뉴">
  <div class="quick-box">
    <a href="about.html">{ICON['building']}협회소개</a>
    <a href="location.html">{ICON['pin']}오시는길</a>
    <a href="tel:02-6338-1730">{ICON['phone']}전화문의</a>
    <a href="mailto:iega.koreaedu@gmail.com">{ICON['mail']}메일문의</a>
  </div>
  <button class="quick-top" type="button" data-top>⌃ TOP</button>
</aside>'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <a href="index.html" class="footer-logo"><img src="{I}logo.webp" alt="사단법인 국제교육후견인협회" width="263" height="56"></a>
        <div class="footer-info">
          협회명 : (사)국제교육후견인협회 | 이사장 : 이지희 | 고유번호 : 879-82-00528<br>
          주소 : 서울특별시 강서구 양천로 357, 7층 | 전화번호 : 02-6338-1730<br>
          <span class="muted">이메일 : iega.koreaedu@gmail.com</span>
          <div class="acct">우리은행 1005-004-624265 사단법인 국제교육후견인협회 · 저희 협회에서 사용하는 유일한 계좌입니다.</div>
        </div>
      </div>
      <nav class="footer-links" aria-label="사이트 메뉴">
        <div><b>협회소개</b><a href="about.html">협회개요</a><a href="history.html">연혁</a><a href="greeting.html">인사말</a><a href="organization.html">조직도</a><a href="location.html">오시는길</a></div>
        <div><b>사업영역</b><a href="research.html">학술 연구 사업</a><a href="guardian.html">교육 후견인 사업</a><a href="exchange.html">국제교육교류사업</a></div>
        <div><b>협회활동</b><a href="news.html#notice">공지사항</a><a href="news.html#press">언론보도</a><a href="members.html">협력기관</a></div>
        <div><b>참여</b><a href="join.html">회원가입</a><a href="join.html#inquiry">회원가입 문의</a><a href="support.html#inquiry">후원문의</a><a href="support.html#report">기부금 공개</a></div>
      </nav>
    </div>
    <div class="footer-bottom">
      <span>© 2026 (사)국제교육후견인협회 IEGA. All rights reserved.</span>
      <nav><a href="privacy.html"><b>개인정보처리방침</b></a><a href="https://www.nts.go.kr/" target="_blank" rel="noopener">국세청</a><a href="https://www.acrc.go.kr/" target="_blank" rel="noopener">국민권익위원회</a></nav>
    </div>
  </div>
</footer>'''

def head(title, desc, home=False):
    full = '국제교육후견인협회' if home else f'{title} | 국제교육후견인협회'
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="국제교육후견인협회">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://cdn.iega.m-z.kr/assets/images/slice-1891.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
'''

TAIL = FOOTER + '\n<script src="script.js"></script>\n</body>\n</html>\n'

def write(fname, html):
    open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(html)

ON = ' class="on"'

def page(fname, title, desc, active, section, section_href, sub, tabs, body):
    tabs_html = ''
    if tabs:
        tabs_html = '<nav class="subtabs" aria-label="하위 메뉴">' + ''.join(
            f'<a href="{h}"{ON if h == fname else ""}>{t}</a>' for t, h in tabs) + '</nav>'
    write(fname, head(title, desc) + header(active) + f'''
<main>
<section class="page-hero">
  <div class="circle c4"></div><div class="circle c3"></div>
  <div class="wrap">
    <div class="crumb"><a href="index.html">홈</a><span>›</span><a href="{section_href}">{section}</a><span>›</span>{title}</div>
    <h1>{title}</h1>
    {f"<p>{sub}</p>" if sub else ""}
  </div>
</section>
{tabs_html}
{body}
</main>
''' + TAIL)

CTA = '''<section class="page-body"><div class="wrap"><div class="cta-band">
  <div><h3>궁금한 점이 있으신가요?</h3><p>회원가입, 후원, 협력에 관한 문의는 언제든 편하게 연락 주세요.</p></div>
  <div class="btns"><a href="tel:02-6338-1730">02-6338-1730</a><a href="mailto:iega.koreaedu@gmail.com" class="ghost">메일 문의</a></div>
</div></div></section>'''

PARTNERS = [('p0', '교육부'), ('p1', '명덕외국어고등학교'), ('p2', '서울외국어고등학교'), ('p3', '한영외국어고등학교'),
            ('p4', '김포외국어고등학교'), ('p6', '안양예술고등학교'), ('p7', '안양외국어고등학교'),
            ('p8', '대일외국어고등학교'), ('p9', '인천외국어고등학교')]

def consent(purpose):
    return f'''<div class="consent"><b>개인정보 수집·이용 안내</b><br>
  · 수집 항목: 이름, 연락처, 이메일, 문의 내용<br>· 이용 목적: {purpose}<br>· 보유 기간: 문의 처리 완료 후 1년간 보관 후 파기<br>
  동의를 거부하실 수 있으나, 이 경우 온라인 문의 접수가 어렵습니다. 전화(02-6338-1730)로도 문의하실 수 있습니다. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>을 확인해 주세요.</div>
<label class="check"><input type="checkbox" name="privacy_agree" value="동의" required> 개인정보 수집·이용에 동의합니다. (필수)</label>'''

ACCOUNT = '''<div class="card account-card">
  <small>후원 계좌</small>
  <div class="account-bank">우리은행</div>
  <div class="account-num">1005-004-624265</div>
  <div class="account-holder">예금주 · 사단법인 국제교육후견인협회</div>
  <button class="copy-btn" type="button" data-copy="1005004624265">계좌번호 복사</button>
  <p class="account-warn">저희 협회에서 사용하는 유일한 계좌입니다. 다른 계좌로 입금을 요청받으시면 협회로 꼭 확인해 주세요.</p>
</div>'''

def build_index():
    slides = ['hero2', 'hero3', 'hero6', 'hero4', 'hero5', 'hero1']
    slide_html = ''.join(f'<div class="slide"><img src="{I}{s}.webp" alt="" loading="{"eager" if k < 3 else "lazy"}"></div>' for k, s in enumerate(slides))
    plogos = ''.join(f'<div class="card plogo"><img src="{I}{f}.webp" alt="{n}" loading="lazy"></div>' for f, n in PARTNERS)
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
          <ul><li><a href="https://iega.or.kr/116" target="_blank" rel="noopener">[입시설명회] 주요대학 참여 외국인 전형 입시설명회 안내 / 신청</a></li></ul>
        </div>
        <div class="board-group">
          <h3 class="board-title">언론보도 <a href="news.html#press">더보기 +</a></h3>
          <ul>
            <li><a href="https://iega.or.kr/137" target="_blank" rel="noopener">국제교육후견인협회, 미성년 외국인 유학생 대상 ‘제2회 한국대학 박람회’ 성황리 개최<small>2026.07.09</small></a></li>
            <li><a href="https://iega.or.kr/136" target="_blank" rel="noopener">국제교육후견인협회, 2026학년도 상반기 문화체험 프로그램 성료<small>2026.06.05</small></a></li>
            <li><a href="https://iega.or.kr/135" target="_blank" rel="noopener">대만 교육부·대학 관계자, 국제교육후견인협회 방문… “미성년 외국인 유학생 정서 지원 시스템 주목”<small>2026.05.22</small></a></li>
            <li><a href="https://iega.or.kr/134" target="_blank" rel="noopener">국제교육후견인협회, 2026학년도 회원교 10개 대학으로 확대<small>2026.04.17</small></a></li>
          </ul>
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
  <div class="wrap">
    <div class="intro">
      <div class="intro-photo"><img src="{I}ci.webp" alt="국제교육후견인협회 행사 사진" loading="lazy"></div>
      <div>
        <div class="quote-mark">“</div>
        <h2>한 명의 아이를 키우기 위해서는<br><span>한 마을의 노력</span>이 필요합니다.</h2>
        <p>(사)국제교육후견인협회는 교육 전문가들이 모여 설립한 비영리 사단법인입니다. 학교·학부모·사회·교육후견인이 함께하는 교육 안전망을 만들어, 미성년 외국인 유학생들이 한국 생활에 적응하고 학업에 집중할 수 있도록 돕습니다.</p>
        <a href="about.html" class="btn-line">협회소개 보기 ›</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="circle c3"></div>
  <div class="wrap">
    <div class="sec-head">
      <h2 class="sec-title">국제교육후견인협회<b>사업영역</b></h2>
      <p class="sec-sub">연구로 기반을 다지고, 현장에서 학생을 돌보며, 해외와 교류합니다.</p>
    </div>
    <div class="biz-grid">
      <a class="card biz" href="research.html"><div class="biz-ico">{ICON['book']}</div><h3>학술 연구 사업</h3><p>중등교육 국제화와 외국인 유학생 지원 체계에 관한 연구와 포럼을 열고, 더 나은 정책의 기반을 마련합니다.</p><span class="more">자세히 보기 ›</span></a>
      <a class="card biz" href="guardian.html"><div class="biz-ico">{ICON['hands']}</div><h3>교육 후견인 사업</h3><p>안심 귀가 점검, 야간 면담, 한국어 교육, 문화 체험 등으로 미성년 유학생의 생활과 학업을 가까이에서 살핍니다.</p><span class="more">자세히 보기 ›</span></a>
      <a class="card biz" href="exchange.html"><div class="biz-ico">{ICON['globe']}</div><h3>국제교육교류사업</h3><p>국내외 학교와 기관을 잇고, 한국대학 박람회와 입시설명회로 유학생의 진학과 교류를 돕습니다.</p><span class="more">자세히 보기 ›</span></a>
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
    write('index.html', head(None, '(사)국제교육후견인협회는 한국에 유학 중인 미성년 외국인 학생들의 안전한 생활과 학업을 지원하는 비영리 사단법인입니다.', home=True)
          + header() + body + TAIL)


def build_pages():
    A, B = ('협회소개', 'about.html'), ('사업영역', 'research.html')
    AT, BT = MENU[0][2], MENU[1][2]
    JT = [('회원가입', 'join.html'), ('후원', 'support.html'), ('협력기관', 'members.html')]

    page('about.html', '협회개요', '국제교육후견인협회의 설립 목적과 기본 정보를 소개합니다.', 'about', *A,
         '재한 미성년 외국인 유학생을 위한 교육 안전망을 만듭니다.', AT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="big-quote"><div class="quote-mark">“</div><p>"<span>한 명의 아이</span>를 키우기 위해서는<br><span>한 마을의 노력</span>이 필요합니다."</p></div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{I}hero6.webp" alt="협회 학술연구 포럼 단체 사진" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">설립 목적</p>
      <p class="lead">언어와 문화의 벽 앞에 선 어린 유학생들이 <span>건강한 사회 구성원</span>으로 자랄 수 있도록</p>
      <p>국제 교류가 활발해지고 유학 연령이 낮아지면서, 교육적으로 보호가 필요한 <strong>미성년 외국인 유학생</strong>이 늘고 있습니다. 한국의 학령인구가 줄어드는 가운데 이들의 존재는 점점 중요해지고 있지만, 사회적 관심과 지원은 아직 충분하지 않습니다.</p>
      <p>(사)국제교육후견인협회는 이러한 현실에 공감한 교육 전문가들이 모여 설립한 비영리 단체입니다. <strong>교육자·학부모·사회·교육후견인</strong>이 함께하는 교육 안전망을 만들어, 중등과정 외국인 유학생들의 한국 생활 적응과 학업을 돕습니다.</p>
    </div>
  </div>
  <div class="block">
    <h2 class="h3">협회가 <span>하는 일</span></h2>
    <div class="cards">
      <div class="card"><span class="num">01</span><h4>교육 안전망 구축</h4><p>학교와 학부모, 지역사회를 잇는 다리가 되어 유학생을 함께 돌보는 체계를 만듭니다.</p></div>
      <div class="card"><span class="num">02</span><h4>생활·학업 밀착 지원</h4><p>교육후견인이 생활 적응, 정서적 안정, 학업 전반을 가까이에서 살핍니다.</p></div>
      <div class="card"><span class="num">03</span><h4>글로벌 인재 육성</h4><p>연구와 국제 교류로 유학생이 세계를 무대로 성장할 수 있는 길을 넓힙니다.</p></div>
    </div>
  </div>
</div></section>
<section class="page-body"><div class="wrap">
  <h2 class="h3">협회 <span>개요</span></h2>
  <table class="info-table">
    <tr><th>법인명</th><td>(사)국제교육후견인협회</td></tr>
    <tr><th>영문명</th><td>International Educational Guardian Association (IEGA)</td></tr>
    <tr><th>이사장</th><td>이지희</td></tr>
    <tr><th>법인 형태</th><td>비영리 사단법인</td></tr>
    <tr><th>고유번호</th><td>879-82-00528</td></tr>
    <tr><th>설립</th><td>2023년 9월 설립 추진 · 2024년 1월 최종 승인 (교육부)</td></tr>
    <tr><th>소재지</th><td>서울특별시 강서구 양천로 357, 7층</td></tr>
    <tr><th>연락처</th><td>02-6338-1730 · iega.koreaedu@gmail.com</td></tr>
  </table>
</div></section>''' + CTA)

    page('greeting.html', '인사말', '국제교육후견인협회 이지희 이사장의 인사말입니다.', 'about', *A, None, AT, '''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="greet">
    <div class="card greet-card"><div class="avatar">이</div><small>(사)국제교육후견인협회 이사장</small><strong>이지희</strong></div>
    <div class="prose">
      <p class="lead">한국에서 공부하는 미성년 외국인 유학생들은<br><span>다양한 도움과 보호</span>를 필요로 합니다.</p>
      <p>안녕하십니까. 국제교육후견인협회 홈페이지를 찾아주신 여러분을 진심으로 환영합니다.</p>
      <p>낯선 언어와 문화 속에서 학교생활과 일상을 홀로 감당하기에, 우리 유학생들은 아직 어린 나이입니다.</p>
      <p>저는 20년 넘게 외국인 유학생을 지원해 오면서, 언어와 문화 차이로 어려움을 겪는 외국인 가정과 학교·사회 사이를 이어 줄 존재가 꼭 필요하다는 것을 깨달았습니다. 국제교육후견인협회는 교육 전문가들이 학교와 학부모, 사회 사이의 소통을 돕고 학생을 함께 지키는 교육 안전망을 만들기 위해 출발했습니다.</p>
      <p>우리 협회의 목표는 교육 사각지대에 놓인 미성년 외국인 유학생들이 사회의 보호 속에서 행복한 유학 생활을 하고, 세계를 무대로 활약하는 인재로 성장하도록 돕는 것입니다. 많은 관심과 응원 부탁드립니다.</p>
      <div class="signature">(사)국제교육후견인협회 이사장<strong>이지희</strong></div>
    </div>
  </div>
</div></section>''')

    def yl(m, b, s=''):
        return f'<li><div class="m">{m}</div><div><b>{b}</b><span>{s}</span></div></li>'
    page('history.html', '연혁', '국제교육후견인협회의 주요 연혁입니다.', 'about', *A,
         '설립 이후 연구, 돌봄, 교류의 영역을 꾸준히 넓혀 왔습니다.', AT, f'''
<section class="page-body"><div class="wrap" style="max-width:960px">
  <div class="year-group"><div class="year-label">2026</div><ul class="year-list">
    {yl('07월', '제2회 한국대학 박람회 개최', '서울글로벌센터 · 74개 고등학교, 19개국 학생 등 294명 참석')}
    {yl('06월', '2026학년도 상반기 문화체험 프로그램 진행', '롯데타워 체험, 퍼스널컬러 진단 등')}
    {yl('05월', '대만 교육부·대학 관계자 협회 방문', '미성년 유학생 정서 지원 및 교육후견 운영 체계 공유')}
    {yl('04월', '회원교 10개 대학으로 확대', '고등학교부터 대학까지 이어지는 통합 지원 체계 마련')}
    {yl('04월', '북경어언대학교와 4년 전액 장학 프로그램 체결')}
  </ul></div>
  <div class="year-group"><div class="year-label">2024</div><ul class="year-list">
    {yl('04월', '한·중 기초교육 세미나 참가', '중국 장자강 외국어학교 주최, 국내 외국어고 관계자 참석')}
    {yl('03월', '유학생 재능기부 프로그램 진행', '전문가 멘토링과 실습 기회 제공')}
    {yl('01월', '사단법인 최종 승인 (교육부)', '체계적인 유학생 지원 활동의 기반 마련')}
  </ul></div>
  <div class="year-group"><div class="year-label">2023</div><ul class="year-list">
    {yl('12월', '제1회 학술연구 포럼 주최', '중등교육과정 국제화 및 교육경쟁력 강화')}
    {yl('09월', '국제교육후견인협회 설립 추진', '중등과정 외국인 유학생 지원을 위한 프로그램 기획')}
  </ul></div>
</div></section>''')

    page('organization.html', '조직도', '국제교육후견인협회의 조직 구성입니다.', 'about', *A, None, AT, '''
<section class="page-body"><div class="wrap">
  <div class="org">
    <div class="org-node">총회</div><div class="org-line"></div>
    <div class="org-node">이사회</div><div class="org-line"></div>
    <div class="org-node top">이사장<small>이지희</small></div><div class="org-line"></div>
    <div class="org-node mid">사무국</div>
    <div class="org-row"><div class="org-node">학술 연구 사업</div><div class="org-node">교육 후견인 사업</div><div class="org-node">국제교육교류사업</div></div>
  </div>
</div></section>''')

    page('location.html', '오시는길', '국제교육후견인협회 찾아오시는 길입니다.', 'about', *A,
         '서울특별시 강서구 양천로 357, 7층', AT, f'''
<section class="page-body"><div class="wrap">
  <div class="card map-card">
    <div class="map-art" aria-hidden="true">
      <svg viewBox="0 0 400 300" width="100%" height="100%">
        <rect width="400" height="300" fill="#EAF3FC"/>
        <path d="M0 190 L400 150" stroke="#fff" stroke-width="26"/>
        <path d="M120 0 L160 300" stroke="#fff" stroke-width="18"/>
        <path d="M0 190 L400 150" stroke="#D3E2F1" stroke-width="2" stroke-dasharray="8 8"/>
        <circle cx="150" cy="178" r="11" fill="#B7A57A"/><text x="150" y="182" font-size="10" fill="#fff" text-anchor="middle" font-weight="700">9</text>
        <text x="150" y="214" font-size="13" fill="#1C4F7F" text-anchor="middle" font-weight="700">양천향교역</text>
        <text x="175" y="160" font-size="11" fill="#6F6F6F">4번 출구</text>
        <path d="M168 170 Q220 140 262 120" stroke="#1C4F7F" stroke-width="2.5" fill="none" stroke-dasharray="6 6"/>
        <path d="M270 70a22 22 0 0 1 22 22c0 18-22 40-22 40s-22-22-22-40a22 22 0 0 1 22-22z" fill="#1C4F7F"/>
        <circle cx="270" cy="92" r="8" fill="#fff"/>
        <text x="270" y="152" font-size="13" fill="#232323" text-anchor="middle" font-weight="700">국제교육후견인협회</text>
        <text x="270" y="168" font-size="11" fill="#6F6F6F" text-anchor="middle">양천로 357, 7층</text>
      </svg>
    </div>
    <div>
      <h2 class="h3" style="margin-bottom:14px">찾아오시는 <span>길</span></h2>
      <table class="info-table">
        <tr><th>주소</th><td>서울특별시 강서구 양천로 357, 7층</td></tr>
        <tr><th>지하철</th><td>9호선 양천향교역 4번 출구에서 약 250m (도보 3분)</td></tr>
        <tr><th>버스</th><td>양천향교역 8번 출구 · 양천초등학교 방면<br>672, 6642, 6018, 강서06</td></tr>
      </table>
      <div class="map-btns">
        <a class="btn-sm fill" href="https://map.naver.com/p/search/서울특별시%20강서구%20양천로%20357" target="_blank" rel="noopener">네이버 지도 ↗</a>
        <a class="btn-sm" href="https://map.kakao.com/?q=서울특별시%20강서구%20양천로%20357" target="_blank" rel="noopener">카카오맵 ↗</a>
      </div>
    </div>
  </div>
  <div class="block contact-grid">
    <a class="card contact-card" href="tel:02-6338-1730"><small>전화</small><strong>02-6338-1730</strong><span>평일 문의</span></a>
    <a class="card contact-card" href="mailto:iega.koreaedu@gmail.com"><small>이메일</small><strong>iega.koreaedu@gmail.com</strong><span>메일 보내기</span></a>
    <a class="card contact-card" href="join.html#inquiry"><small>온라인 문의</small><strong>문의 남기기</strong><span>회원가입·협력 문의 ›</span></a>
  </div>
</div></section>''')

    page('research.html', '학술 연구 사업', '중등교육 국제화와 유학생 지원을 위한 학술 연구와 포럼을 진행합니다.', 'biz', *B,
         '깊이 있는 연구로 한국 국제교육의 질적·양적 성장을 이끕니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{I}hero3.webp" alt="미성년 유학생 관리 사례 발표 포럼" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">현장에 필요한 변화를 <span>연구로 먼저</span> 준비합니다</p>
      <p>협회는 한국 국제교육의 <strong>질적·양적 성장</strong>을 위해 깊이 있는 학술 연구를 진행합니다. 외국인 유학생과 교육 현장이 실제로 겪는 문제를 살피고, 의미 있는 변화를 만들 새로운 아이디어를 제시합니다.</p>
      <p>학술 포럼과 연구 프로젝트로 연구자와 정책 담당자 모두에게 새로운 시각을 제공합니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">연구 <span>분야</span></h2>
  <div class="cards">
    <div class="card"><span class="num">01</span><h4>학술 포럼</h4><p>국제교육 전문가들이 모여 유학 제도 개선과 세계 교육 흐름을 논의합니다.</p></div>
    <div class="card"><span class="num">02</span><h4>연구 프로젝트</h4><p>중등교육 국제화, 유학생 적응과 정서 지원 등 현장에 필요한 주제를 연구합니다.</p></div>
    <div class="card"><span class="num">03</span><h4>정책 제언</h4><p>연구 결과를 바탕으로 미성년 유학생 보호와 지원을 위한 정책 방향을 제안합니다.</p></div>
  </div>
  <div class="block highlight"><div class="big">1<small>회</small></div><div><h4>중등교육과정 국제화 및 교육경쟁력 강화를 위한 학술연구 포럼</h4><p>2023년 12월, 협회가 처음으로 주최한 포럼입니다. 전문가들이 유학 제도의 개선 방향과 세계 교육의 흐름에 대해 의견을 나누었습니다.</p></div></div>
</div></section>''')

    progs = [('안심 귀가 점검', '학생들이 안전하게 귀가했는지 확인합니다.'), ('야간 면담', '고민과 생활 상황을 정기적으로 듣고 살핍니다.'),
             ('한국어 교육', '학교생활과 일상에 필요한 한국어를 익힙니다.'), ('온라인 수업', '장소에 구애받지 않고 학습을 이어갑니다.'),
             ('문화 강좌·체험', '한국 문화를 직접 경험하며 이해를 넓힙니다.'), ('한복 체험', '전통 문화를 몸으로 느끼는 시간을 갖습니다.'),
             ('운동회', '친구들과 어울리며 소속감을 키웁니다.'), ('생일 파티', '가족과 떨어진 학생의 특별한 날을 함께 축하합니다.')]
    page('guardian.html', '교육 후견인 사업', '미성년 외국인 유학생의 생활과 학업을 교육후견인이 가까이에서 살핍니다.', 'biz', *B,
         '낯선 나라에서 지내는 어린 유학생 곁에 든든한 보호자가 함께합니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{I}hero5.webp" alt="유학생들의 단체 사진" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">생활 적응부터 학업까지,<br><span>학생의 하루 전체</span>를 살핍니다</p>
      <p>부모와 떨어져 한국에서 공부하는 미성년 유학생에게는 일상을 함께 챙겨 줄 어른이 필요합니다. 교육후견인은 학생의 <strong>안전, 정서, 학업</strong>을 두루 살피며 학교와 학부모 사이의 소통을 돕습니다.</p>
      <p>충청북도 <strong>K-가디언 사업</strong> 등 지역과 연계한 사업으로 더 많은 학생이 안정적으로 생활하도록 지원합니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <h2 class="h3">지원 <span>프로그램</span></h2>
  <div class="cards four">{''.join(f'<div class="card"><h4>{t}</h4><p>{d}</p></div>' for t, d in progs)}</div>
  <div class="block highlight"><div class="big">2026</div><div><h4>상반기 문화체험 프로그램</h4><p>여러 나라에서 온 미성년 유학생들이 롯데타워 체험과 퍼스널컬러 진단 등에 참여하며 정서적 안정과 공동체 소속감을 키웠습니다.</p><a href="https://iega.or.kr/136" target="_blank" rel="noopener">기사 보기 ↗</a></div></div>
</div></section>''')

    page('exchange.html', '국제교육교류사업', '국내외 학교와 기관을 잇는 국제교육 교류를 진행합니다.', 'biz', *B,
         '국내외 학교와 기관을 이어 교육의 국제화와 글로벌 인재 성장을 돕습니다.', BT, f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="intro">
    <div class="intro-photo"><img src="{I}hero4.webp" alt="유학생 교류 행사 단체 사진" loading="lazy"></div>
    <div class="prose">
      <p class="eyebrow">사업 소개</p>
      <p class="lead">학교와 학교, <span>나라와 나라</span>를 잇습니다</p>
      <p>협회는 국내외 학교 및 교육기관 간의 교류를 기획하고 연결합니다. 이를 통해 <strong>교육의 국제화</strong>를 활성화하고 유학생들이 글로벌 인재로 성장할 기회를 넓힙니다.</p>
      <p>대학별 외국인 전형 정보를 얻기 어려운 고등학교 현장과 대학을 연결하는 박람회·설명회도 열고 있습니다.</p>
    </div>
  </div>
</div></section>
<section class="page-body soft"><div class="wrap">
  <div class="highlight"><div class="big">294<small>명</small></div><div><h4>제2회 한국대학 박람회 (2026년 7월)</h4><p>서울글로벌센터에서 국내에 체류하는 미성년 외국인 학생을 위해 열렸으며, 74개 고등학교와 19개국에서 온 학생 등 294명이 참석했습니다.</p><a href="https://iega.or.kr/137" target="_blank" rel="noopener">기사 보기 ↗</a></div></div>
  <div class="block">
    <h2 class="h3">주요 <span>교류 활동</span></h2>
    <div class="cards two">
      <div class="card"><h4>대만 교육부·대학 관계자 방문</h4><p>2026년 5월, 대만 교육부와 주요 대학 관계자들이 협회를 찾아 미성년 유학생 정서 지원 체계를 논의했습니다.</p></div>
      <div class="card"><h4>북경어언대학교 장학 프로그램</h4><p>북경어언대학교와 4년 전액 장학 프로그램을 체결했습니다.</p></div>
      <div class="card"><h4>외국인 전형 입시설명회</h4><p>주요 대학이 참여하는 외국인 전형 입시설명회로 학생과 학부모에게 진학 정보를 제공합니다.</p></div>
      <div class="card"><h4>한·중 기초교육 세미나</h4><p>2024년 4월, 중국 장자강 외국어학교가 주최한 세미나에 참가해 양국 교육 관계자들과 교류했습니다.</p></div>
    </div>
  </div>
</div></section>''')

    def post(d, t, url, s=''):
        sm = f'<small>{s}</small>' if s else ''
        return f'<li><a href="{url}" target="_blank" rel="noopener"><span class="d">{d}</span><span class="t">{t}{sm}</span><span class="go">원문 보기 ↗</span></a></li>'
    page('news.html', '협회활동', '국제교육후견인협회의 공지사항과 언론보도입니다.', 'news', '협회활동', 'news.html',
         '협회의 공지사항과 언론에 소개된 활동을 전해 드립니다.', MENU[2][2], f'''
<section class="page-body" id="notice"><div class="wrap">
  <h2 class="h3">공지<span>사항</span></h2>
  <ul class="post-list">
    {post('공지', '[입시설명회] 주요대학 참여 외국인 전형 입시설명회 안내 / 신청', 'https://iega.or.kr/116')}
    {post('공지', '주요대학 참여 외국인 전형 입시설명회 개최', 'https://iega.or.kr/notice/122')}
  </ul>
</div></section>
<section class="page-body soft" id="press"><div class="wrap">
  <h2 class="h3">언론<span>보도</span></h2>
  <ul class="post-list card" style="padding:0 18px;border-top:0">
    {post('2026.07.09', '미성년 외국인 유학생 대상 ‘제2회 한국대학 박람회’ 성황리 개최', 'https://iega.or.kr/137', '74개 고등학교, 19개국 학생 등 294명 참석')}
    {post('2026.06.05', '2026학년도 상반기 문화체험 프로그램 성료', 'https://iega.or.kr/136', '롯데타워 체험, 퍼스널컬러 진단 등')}
    {post('2026.05.22', '대만 교육부·대학 관계자 협회 방문… 미성년 외국인 유학생 정서 지원 시스템 주목', 'https://iega.or.kr/135')}
    {post('2026.04.17', '2026학년도 회원교 10개 대학으로 확대', 'https://iega.or.kr/134')}
    {post('2026.04', '북경어언대학교와 4년 전액 장학 프로그램 체결', 'https://iega.or.kr/133')}
  </ul>
  <div class="more-row"><a class="btn-sm" href="https://iega.or.kr/category" target="_blank" rel="noopener">지난 소식 더 보기 ↗</a></div>
</div></section>''')

    unis = ['경희대학교', '명지대학교', '서강대학교', '서울여자대학교', '성균관대학교', '수원대학교', '숭실대학교', '이화여자대학교', '한국외국어대학교', '한양대학교']
    page('members.html', '협력기관', '국제교육후견인협회와 함께하는 회원 대학과 협력기관입니다.', 'members', '협력기관', 'members.html',
         '고등학교에서 대학까지, 유학생의 성장을 함께 지원하는 곳들입니다.', MENU[5][2], f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <h2 class="h3">2026학년도 <span>회원 대학교</span></h2>
  <p class="prose" style="color:var(--gray);margin:-10px 0 28px">10개 대학이 정회원교로 참여해, 미성년 외국인 유학생의 고등학교 생활부터 대학 진학까지 이어지는 통합 지원을 함께합니다.</p>
  <div class="member-grid">{''.join(f'<div class="member">{u}</div>' for u in unis)}</div>
</div></section>
<section class="page-body soft" id="sponsors"><div class="wrap">
  <h2 class="h3">함께해주시는 <span>기관과 학교</span></h2>
  <div class="logo-grid">{''.join(f'<div class="card"><img src="{I}{f}.webp" alt="{n}" loading="lazy"></div>' for f, n in PARTNERS)}<div class="card" style="font-weight:700;color:var(--blue);text-align:center">충청북도<br>K-가디언</div></div>
  <div class="block cards">
    <div class="card"><h4>북경어언대학교</h4><p>4년 전액 장학 프로그램으로 학생들의 국제 진학 기회를 넓힙니다.</p></div>
    <div class="card"><h4>충청북도</h4><p>K-가디언 사업으로 지역 외국인 유학생의 정서적 안정을 함께 지원합니다.</p></div>
    <div class="card"><h4>함께하실 기관을 찾습니다</h4><p>학교, 교육기관, 지자체, 기업 등 유학생 지원에 뜻을 함께하실 곳의 연락을 기다립니다.</p><a class="btn-line" href="join.html#inquiry">협력 문의하기 ›</a></div>
  </div>
</div></section>''')

    page('join.html', '회원가입', '국제교육후견인협회 회원 유형과 혜택, 가입 문의 방법을 안내합니다.', 'join', '회원가입', 'join.html',
         '유학생을 위한 교육 안전망에 회원으로 함께해 주세요.', MENU[3][2], f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <h2 class="h3">회원 <span>유형</span></h2>
  <div class="cards two">
    <div class="card"><h4>개인 회원</h4><ul><li>교육 분야 종사자</li><li>유학생 관련 업무 전문가</li><li>교육과 유학생 지원에 관심 있는 시민</li></ul>
      <h4 style="margin-top:20px">혜택</h4><ul><li>협회 행사 및 활동 초대</li><li>연구 세미나 참여</li><li>정기 간행물 제공</li></ul></div>
    <div class="card"><h4>단체 회원</h4><ul><li>중등·고등 교육기관</li><li>교육 관련 단체</li><li>정부 부처 및 지방자치단체</li><li>후원 기업</li></ul>
      <h4 style="margin-top:20px">혜택</h4><ul><li>협회 행사 및 활동 초대</li><li>협회와 프로그램 공동 개최 기회</li><li>연구 세미나 참여</li><li>정기 간행물 제공</li></ul></div>
  </div>
  <div class="block">
    <h2 class="h3">가입 <span>절차</span></h2>
    <div class="steps">
      <div class="step"><h4>가입 문의</h4><p>아래 문의 양식을 남기시거나 전화·이메일로 연락 주세요.</p></div>
      <div class="step"><h4>상담 및 안내</h4><p>담당자가 연락드려 회원 유형과 절차를 안내해 드립니다.</p></div>
      <div class="step"><h4>가입 완료</h4><p>가입이 완료되면 협회 소식과 행사 안내를 보내 드립니다.</p></div>
    </div>
  </div>
</div></section>
<section class="page-body soft" id="inquiry"><div class="wrap">
  <div class="form-wrap">
    <div class="prose">
      <h2 class="h3">회원가입 <span>문의</span></h2>
      <p>국제교육후견인협회의 회원이 되고 싶으신가요? 정보를 남겨 주시면 담당자가 확인 후 연락드립니다.</p>
      <div class="contact-grid" style="grid-template-columns:1fr;gap:12px;margin-top:22px">
        <a class="card contact-card" href="tel:02-6338-1730"><small>전화</small><strong>02-6338-1730</strong></a>
        <a class="card contact-card" href="mailto:iega.koreaedu@gmail.com"><small>이메일</small><strong>iega.koreaedu@gmail.com</strong></a>
      </div>
    </div>
    <form class="card form" name="join-inquiry" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="join-inquiry">
      <p class="hidden"><label>비워 두세요 <input name="bot-field"></label></p>
      <div class="field"><span class="lbl">회원 유형<em>*</em></span><div class="radios">
        <label><input type="radio" name="member_type" value="개인 회원" checked><span>개인 회원</span></label>
        <label><input type="radio" name="member_type" value="단체 회원"><span>단체 회원</span></label>
        <label><input type="radio" name="member_type" value="협력 제안"><span>협력 제안</span></label></div></div>
      <div class="field hidden" id="org-field"><label for="j-org">기관·단체명</label><input type="text" id="j-org" name="organization"></div>
      <div class="field"><label for="j-name">이름<em>*</em></label><input type="text" id="j-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="j-tel">연락처<em>*</em></label><input type="tel" id="j-tel" name="phone" required placeholder="010-0000-0000" autocomplete="tel"></div>
      <div class="field"><label for="j-mail">이메일</label><input type="email" id="j-mail" name="email" autocomplete="email"></div>
      <div class="field"><label for="j-msg">문의 내용</label><textarea id="j-msg" name="message"></textarea></div>
      {consent('회원가입 및 협력 문의 응대')}
      <button class="submit" type="submit">문의 보내기</button>
    </form>
  </div>
</div></section>''')

    page('support.html', '후원', '국제교육후견인협회 후원 방법과 기부금 공개 내역을 안내합니다.', 'support', '후원', 'support.html',
         '여러분의 후원이 어린 유학생들의 든든한 울타리가 됩니다.', MENU[4][2][:2], f'''
<section class="page-body"><div class="circle c1"></div><div class="wrap">
  <div class="support-grid">
    <div class="prose">
      <h2 class="h3">계좌 이체로 <span>바로 후원</span>하실 수 있습니다</h2>
      <p>보내주신 후원금은 미성년 외국인 유학생의 생활 지원과 교육 프로그램에 쓰이며, 모금액과 활용 실적을 투명하게 공개합니다.</p>
      <div class="support-links"><a href="#inquiry">후원 문의 남기기 <span>›</span></a><a href="#report">기부금 공개 내역 보기 <span>›</span></a></div>
    </div>
    {ACCOUNT}
  </div>
</div></section>
<section class="page-body soft" id="inquiry"><div class="wrap">
  <div class="form-wrap">
    <div class="prose"><h2 class="h3">후원<span>문의</span></h2><p>후원을 원하시는 금액과 연락처를 남겨 주시면 담당자가 후원 방법을 안내해 드립니다. 정기 후원이나 기업·단체 후원도 편하게 문의해 주세요.</p></div>
    <form class="card form" name="donation-inquiry" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="donation-inquiry">
      <p class="hidden"><label>비워 두세요 <input name="bot-field"></label></p>
      <div class="field"><label for="d-name">후원자 이름<em>*</em></label><input type="text" id="d-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="d-tel">연락처<em>*</em></label><input type="tel" id="d-tel" name="phone" required placeholder="010-0000-0000" autocomplete="tel"></div>
      <div class="field"><span class="lbl">후원 금액<em>*</em></span><div class="radios">
        <label><input type="radio" name="amount" value="1,000원"><span>1,000원</span></label>
        <label><input type="radio" name="amount" value="3,000원"><span>3,000원</span></label>
        <label><input type="radio" name="amount" value="5,000원"><span>5,000원</span></label>
        <label><input type="radio" name="amount" value="10,000원" checked><span>10,000원</span></label>
        <label><input type="radio" name="amount" value="직접 입력"><span>직접 입력</span></label></div></div>
      <div class="field hidden" id="amount-custom"><label for="d-amt">희망 금액 (원)</label><input type="number" id="d-amt" name="amount_custom" min="1000" step="1000" inputmode="numeric"></div>
      <div class="field"><label for="d-msg">남기실 말씀</label><textarea id="d-msg" name="message" placeholder="정기 후원, 기부금 영수증 발급 등 궁금한 점을 적어 주세요."></textarea></div>
      {consent('후원 문의 응대 및 후원 안내')}
      <button class="submit" type="submit">후원 문의 보내기</button>
    </form>
  </div>
</div></section>
<section class="page-body" id="report"><div class="wrap">
  <h2 class="h3">기부금 <span>공개</span></h2>
  <div class="cards two">
    <div class="pending"><b>연간 기부금모금액 내역</b><span>2024년 기부금모금액 내역을 준비중입니다.</span></div>
    <div class="pending"><b>활용실적 내역</b><span>2024년 활용실적 내역을 준비중입니다.</span></div>
  </div>
</div></section>''')

    sections = [('1. 수집하는 개인정보 항목과 목적', '협회는 홈페이지의 회원가입 문의, 협력 문의, 후원 문의를 처리하기 위해 이름, 연락처, 이메일, 기관·단체명(선택), 후원 희망 금액(후원 문의 시), 문의 내용을 수집합니다. 수집한 정보는 문의 응대와 안내 외의 목적으로 사용하지 않습니다.'),
                ('2. 보유 및 이용 기간', '수집한 개인정보는 문의 처리가 끝난 후 1년간 보관한 뒤 지체 없이 파기합니다. 다만 관계 법령에 따라 보존할 필요가 있는 경우에는 해당 법령에서 정한 기간 동안 보관합니다.'),
                ('3. 제3자 제공', '협회는 이용자의 동의 없이 개인정보를 제3자에게 제공하지 않습니다. 다만 법령에 특별한 규정이 있는 경우는 예외로 합니다.'),
                ('4. 처리 위탁', '홈페이지 문의 양식은 웹사이트 호스팅 서비스(Netlify)를 통해 접수·보관됩니다.'),
                ('5. 파기 절차와 방법', '보유 기간이 지난 개인정보는 전자 파일의 경우 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.'),
                ('6. 이용자의 권리', '이용자는 언제든지 자신의 개인정보 열람, 정정, 삭제, 처리 정지를 요청할 수 있으며, 협회는 지체 없이 조치합니다.'),
                ('7. 개인정보 보호 담당', '(사)국제교육후견인협회 사무국 · 전화 02-6338-1730 · 이메일 iega.koreaedu@gmail.com'),
                ('8. 시행일', '이 개인정보처리방침은 2026년 10월 1일부터 적용됩니다.')]
    page('privacy.html', '개인정보처리방침', '국제교육후견인협회 개인정보처리방침입니다.', None, '홈', 'index.html', None, None, f'''
<section class="page-body"><div class="wrap"><div class="prose" style="max-width:860px;margin:0 auto">
  <p>(사)국제교육후견인협회(이하 “협회”)는 「개인정보 보호법」에 따라 이용자의 개인정보를 보호하고, 관련 고충을 신속하게 처리하기 위하여 다음과 같이 개인정보처리방침을 둡니다.</p>
  {''.join(f'<h2 class="h3" style="margin:40px 0 12px;font-size:21px">{h}</h2><p>{t}</p>' for h, t in sections)}
</div></div></section>''')

    for fname, title, heading, msg in [('thanks.html', '문의 접수 완료', '문의가 <span>접수</span>되었습니다', '소중한 관심에 감사드립니다. 담당자가 확인한 뒤 남겨 주신 연락처로 연락드리겠습니다.'),
                                        ('404.html', '페이지를 찾을 수 없습니다', '페이지를 <span>찾을 수 없습니다</span>', '주소가 바뀌었거나 삭제된 페이지입니다. 홈에서 원하시는 메뉴를 찾아 주세요.')]:
        write(fname, head(title, msg) + header() + f'''
<main><section class="page-hero" style="min-height:70vh;display:flex;align-items:center"><div class="circle c4"></div><div class="circle c3"></div>
  <div class="wrap"><h1 class="sec-title" style="font-weight:700">{heading.replace('<span>', '<b style="display:inline;color:var(--blue)">').replace('</span>', '</b>')}</h1><p>{msg}</p>
  <div class="map-btns" style="justify-content:center;margin-top:30px"><a class="btn-sm fill" href="index.html">홈으로 가기</a><a class="btn-sm" href="tel:02-6338-1730">02-6338-1730</a></div></div>
</section></main>
''' + TAIL)


JS = r"""// 헤더 그림자 · 모바일 메뉴
const hdr = document.querySelector('.site-header');
const onScroll = () => hdr && hdr.classList.toggle('scrolled', window.scrollY > 10);
window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
const mbtn = document.querySelector('.menu-btn');
if (mbtn) {
  mbtn.addEventListener('click', () => {
    const open = hdr.classList.toggle('open');
    mbtn.setAttribute('aria-expanded', open);
    mbtn.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
  });
  document.querySelectorAll('.gnb a').forEach(a => a.addEventListener('click', () => hdr.classList.remove('open')));
}
document.querySelectorAll('[data-top]').forEach(b => b.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' })));

// 메인 사진 슬라이더 (가운데 사진 + 양옆 미리보기)
const slider = document.querySelector('[data-slider]');
if (slider) {
  const slides = [...slider.querySelectorAll('.slide')];
  const dotsBox = document.querySelector('.dots');
  let cur = 0, timer;
  slides.forEach((_, i) => {
    const b = document.createElement('button');
    b.type = 'button'; b.setAttribute('aria-label', (i + 1) + '번 사진');
    b.addEventListener('click', () => { go(i); restart(); });
    dotsBox.appendChild(b);
  });
  const dots = [...dotsBox.children];
  function go(n) {
    cur = (n + slides.length) % slides.length;
    slides.forEach((s, i) => {
      let off = i - cur;
      if (off > slides.length / 2) off -= slides.length;
      if (off < -slides.length / 2) off += slides.length;
      const gap = 24;
      s.style.transform = `translateX(calc(-50% + ${off} * (100% + ${gap}px)))`;
      s.style.opacity = Math.abs(off) > 1 ? 0 : 1;
      s.style.zIndex = off === 0 ? 2 : 1;
    });
    dots.forEach((d, i) => d.classList.toggle('on', i === cur));
  }
  function restart() { clearInterval(timer); timer = setInterval(() => go(cur + 1), 5000); }
  slider.querySelector('.prev').addEventListener('click', () => { go(cur - 1); restart(); });
  slider.querySelector('.next').addEventListener('click', () => { go(cur + 1); restart(); });
  go(0);
  if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) restart();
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

// 양식: 후원 '직접 입력', 회원 '단체' 선택 시 추가 칸
const toggleField = (name, value, id) => document.querySelectorAll(`input[name="${name}"]`).forEach(r => r.addEventListener('change', () => {
  const el = document.getElementById(id); if (!el) return;
  const show = document.querySelector(`input[name="${name}"]:checked`).value === value;
  el.classList.toggle('hidden', !show);
  if (name === 'amount') el.querySelector('input').required = show;
}));
toggleField('amount', '직접 입력', 'amount-custom');
toggleField('member_type', '단체 회원', 'org-field');

// 실제 사이트(Netlify)가 아닌 미리보기에서는 양식을 보내지 않고 완료 화면만 보여줌
const live = /netlify\.app$|iega\.or\.kr$/.test(location.hostname);
if (!live) document.querySelectorAll('form[data-netlify]').forEach(f => f.addEventListener('submit', e => { e.preventDefault(); location.href = 'thanks.html'; }));
"""

if __name__ == '__main__':
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT + '/img')
    for f in os.listdir('img'):
        if f.endswith('.webp'):
            shutil.copy('img/' + f, OUT + '/img/' + f)
    shutil.copy('theme.css', OUT + '/style.css')
    open(OUT + '/script.js', 'w', encoding='utf-8').write(JS)
    build_index()
    build_pages()
    print(sorted(os.listdir(OUT)))
