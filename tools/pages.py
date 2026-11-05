# -*- coding: utf-8 -*-
"""하위 페이지 내용. build.py가 불러서 사용한다."""
import os

ACCOUNT_CARD = '''<div class="account-card">
      <small>후원 계좌</small>
      <div class="account-bank">우리은행</div>
      <div class="account-num">1005-004-624265</div>
      <div class="account-holder">예금주 · 사단법인 국제교육후견인협회</div>
      <button class="copy-btn" type="button" data-copy="1005004624265">계좌번호 복사</button>
      <p class="account-warn">⚠ 협회에서 사용하는 유일한 계좌입니다. 다른 계좌로 입금을 요청받으시면 협회로 꼭 확인해 주세요.</p>
    </div>'''


def build(page, ABOUT, BIZ, SUP, consent, head, nav_html, FOOTER):
    A = ('협회소개', 'about.html')
    B = ('사업영역', 'research.html')

    # ───────── 협회개요 ─────────
    page('about.html', '협회개요', '국제교육후견인협회의 설립 목적과 기본 정보를 소개합니다.', 'about', *A,
         '협회개요', '재한 미성년 외국인 유학생을 위한 교육 안전망을 만듭니다.', ABOUT, '''
<section class="page-body">
  <div class="about-grid">
    <div class="about-text">
      <div class="eyebrow">설립 목적</div>
      <p class="lead">언어와 문화의 벽 앞에 선 어린 유학생들이<br>건강한 사회 구성원으로 자랄 수 있도록</p>
      <div class="prose">
        <p>국제 교류가 활발해지고 유학 연령이 낮아지면서, 교육적으로 보호가 필요한 <strong>미성년 외국인 유학생</strong>이 늘고 있습니다. 한국의 학령인구가 줄어드는 가운데 이들의 존재는 점점 중요해지고 있지만, 사회적 관심과 지원은 아직 충분하지 않습니다.</p>
        <p>(사)국제교육후견인협회는 이러한 현실에 공감한 교육 전문가들이 모여 설립한 비영리 단체입니다. 협회는 <strong>교육자·학부모·사회·교육후견인</strong>이 함께하는 교육 안전망을 만들어, 중등과정 외국인 유학생들의 한국 생활 적응과 학업을 돕습니다.</p>
        <p>교육후견인은 생활 적응부터 학업까지 학생의 삶 전반을 살피는 든든한 보호자입니다.</p>
      </div>
    </div>
    <div class="about-quote-card">
      <p class="about-quote">한 명의 아이를 키우기 위해서는<br><span>한 마을의 노력</span>이 필요합니다</p>
      <p class="about-quote-cite">국제교육후견인협회가 추구하는 교육 안전망</p>
    </div>
  </div>
</section>
<section class="page-body cream">
  <div class="eyebrow">핵심 가치</div>
  <h2 class="h3">협회가 하는 일</h2>
  <div class="cards">
    <div class="card"><span class="num">01</span><h4>교육 안전망 구축</h4><p>학교와 학부모, 지역사회를 잇는 중간 다리가 되어 유학생을 함께 돌보는 체계를 만듭니다.</p></div>
    <div class="card"><span class="num">02</span><h4>생활·학업 밀착 지원</h4><p>교육후견인이 생활 적응, 정서적 안정, 학업 전반을 가까이에서 살핍니다.</p></div>
    <div class="card"><span class="num">03</span><h4>글로벌 인재 육성</h4><p>연구와 국제 교류를 통해 유학생이 세계를 무대로 성장할 수 있는 길을 넓힙니다.</p></div>
  </div>
</section>
<section class="page-body">
  <div class="narrow">
    <div class="eyebrow">기본 정보</div>
    <h2 class="h3">협회 개요</h2>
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
  </div>
</section>''')

    # ───────── 인사말 ─────────
    page('greeting.html', '인사말', '국제교육후견인협회 이지희 이사장의 인사말입니다.', 'about', *A,
         '인사말', None, ABOUT, '''
<section class="page-body">
  <div class="greeting-box">
    <div class="greeting-name">
      <small>(사)국제교육후견인협회 이사장</small>
      <strong>이지희</strong>
    </div>
    <div class="greeting-body">
      <p>안녕하십니까.<br>국제교육후견인협회 홈페이지를 찾아주신 여러분을 진심으로 환영합니다.</p>
      <p>한국에서 공부하는 미성년 외국인 유학생들은 성장 과정에서 다양한 도움과 보호를 필요로 합니다. 낯선 언어와 문화 속에서 학교생활과 일상을 홀로 감당하기에는 아직 어린 나이이기 때문입니다.</p>
      <p>저는 20년 넘게 외국인 유학생을 지원해 오면서, 언어와 문화 차이로 어려움을 겪는 외국인 가정과 학교·사회 사이를 이어 줄 존재가 꼭 필요하다는 것을 깨달았습니다. 국제교육후견인협회는 교육 전문가들이 학교와 학부모, 사회 사이의 소통을 돕고, 학생을 함께 지키는 교육 안전망을 만들기 위해 출발했습니다.</p>
      <p>우리 협회의 목표는 한국의 교육 사각지대에 놓인 미성년 외국인 유학생들이 사회의 보호 속에서 행복한 유학 생활을 하고, 나아가 세계를 무대로 활약하는 인재로 성장하도록 돕는 것입니다.</p>
      <p>앞으로도 학생 한 명 한 명의 곁에서 든든한 후견인이 되겠습니다. 많은 관심과 응원 부탁드립니다.</p>
      <div class="signature">(사)국제교육후견인협회 이사장<strong>이지희</strong></div>
    </div>
  </div>
</section>''')

    # ───────── 연혁 ─────────
    page('history.html', '연혁', '국제교육후견인협회의 주요 연혁입니다.', 'about', *A,
         '연혁', '설립 이후 연구, 돌봄, 교류의 영역을 꾸준히 넓혀 왔습니다.', ABOUT, '''
<section class="page-body">
  <div class="narrow mid">
    <div class="year-group">
      <div class="year-label">2026</div>
      <ul class="year-list">
        <li><div class="m">07월</div><div><b>제2회 한국대학 박람회 개최</b><span>서울글로벌센터 · 74개 고등학교, 19개국 학생 등 294명 참석</span></div></li>
        <li><div class="m">06월</div><div><b>2026학년도 상반기 문화체험 프로그램 진행</b><span>롯데타워 체험, 퍼스널컬러 진단 등</span></div></li>
        <li><div class="m">05월</div><div><b>대만 교육부·대학 관계자 협회 방문</b><span>미성년 유학생 정서 지원 및 교육후견 운영 체계 공유</span></div></li>
        <li><div class="m">04월</div><div><b>회원교 10개 대학으로 확대</b><span>고등학교부터 대학까지 이어지는 통합 지원 체계 마련</span></div></li>
        <li><div class="m">04월</div><div><b>북경어언대학교와 4년 전액 장학 프로그램 체결</b><span></span></div></li>
      </ul>
    </div>
    <div class="year-group">
      <div class="year-label">2024</div>
      <ul class="year-list">
        <li><div class="m">04월</div><div><b>한·중 기초교육 세미나 참가</b><span>중국 장자강 외국어학교 주최, 국내 외국어고 관계자 참석</span></div></li>
        <li><div class="m">03월</div><div><b>유학생 재능기부 프로그램 진행</b><span>전문가 멘토링과 실습 기회 제공</span></div></li>
        <li><div class="m">01월</div><div><b>사단법인 최종 승인 (교육부)</b><span>체계적인 유학생 지원 활동의 기반 마련</span></div></li>
      </ul>
    </div>
    <div class="year-group">
      <div class="year-label">2023</div>
      <ul class="year-list">
        <li><div class="m">12월</div><div><b>제1회 학술연구 포럼 주최</b><span>중등교육과정 국제화 및 교육경쟁력 강화</span></div></li>
        <li><div class="m">09월</div><div><b>국제교육후견인협회 설립 추진</b><span>중등과정 외국인 유학생 지원을 위한 프로그램 기획</span></div></li>
      </ul>
    </div>
  </div>
</section>''')

    # ───────── 조직도 ─────────
    page('organization.html', '조직도', '국제교육후견인협회의 조직 구성입니다.', 'about', *A,
         '조직도', None, ABOUT, '''
<section class="page-body cream">
  <div class="org">
    <div class="org-node">총회</div>
    <div class="org-line"></div>
    <div class="org-node">이사회</div>
    <div class="org-line"></div>
    <div class="org-node top">이사장<small>이지희</small></div>
    <div class="org-line"></div>
    <div class="org-node gold">사무국</div>
    <div class="org-row">
      <div class="org-node">학술 연구 사업</div>
      <div class="org-node">교육 후견인 사업</div>
      <div class="org-node">국제교육교류사업</div>
    </div>
  </div>
</section>''')

    # ───────── 오시는 길 ─────────
    page('location.html', '오시는 길', '국제교육후견인협회 찾아오시는 길입니다.', 'about', *A,
         '오시는 길', '서울특별시 강서구 양천로 357, 7층', ABOUT, '''
<section class="page-body">
  <div class="map-wrap">
    <iframe title="국제교육후견인협회 위치 지도" loading="lazy" src="https://maps.google.com/maps?q=%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C%20%EA%B0%95%EC%84%9C%EA%B5%AC%20%EC%96%91%EC%B2%9C%EB%A1%9C%20357&z=17&output=embed"></iframe>
  </div>
  <div class="map-btns">
    <a class="btn-sm gold" href="https://map.naver.com/p/search/서울특별시%20강서구%20양천로%20357" target="_blank" rel="noopener">네이버 지도로 보기 ↗</a>
    <a class="btn-sm" href="https://map.kakao.com/?q=서울특별시%20강서구%20양천로%20357" target="_blank" rel="noopener">카카오맵으로 보기 ↗</a>
  </div>
  <div class="block">
    <div class="cards">
      <div class="card"><h4>주소</h4><p>서울특별시 강서구 양천로 357, 7층<br>(사)국제교육후견인협회</p></div>
      <div class="card"><h4>지하철</h4><p>9호선 <b>양천향교역 4번 출구</b>에서<br>약 250m (도보 3분)</p></div>
      <div class="card"><h4>버스</h4><p>양천향교역 8번 출구 · 양천초등학교 방면 정류장<br>672, 6642, 6018, 강서06</p></div>
    </div>
  </div>
  <div class="block" id="contact">
    <div class="contact-grid">
      <a class="contact-card" href="tel:02-6338-1730"><small>전화</small><strong>02-6338-1730</strong><span>눌러서 바로 전화하기</span></a>
      <a class="contact-card" href="mailto:iega.koreaedu@gmail.com"><small>이메일</small><strong>iega.koreaedu@gmail.com</strong><span>눌러서 메일 보내기</span></a>
      <a class="contact-card" href="join.html#inquiry"><small>온라인 문의</small><strong>문의 남기기</strong><span>회원가입·협력 문의 →</span></a>
    </div>
  </div>
</section>''', cta=False)

    # ───────── 학술 연구 사업 ─────────
    page('research.html', '학술 연구 사업', '중등교육 국제화와 유학생 지원을 위한 학술 연구와 포럼을 진행합니다.', 'biz', *B,
         '학술 연구 사업', '깊이 있는 연구로 한국 국제교육의 질적·양적 성장을 이끕니다.', BIZ, '''
<section class="page-body">
  <div class="narrow">
    <div class="eyebrow">사업 소개</div>
    <p class="lead">현장에 필요한 변화를 연구로 먼저 준비합니다</p>
    <div class="prose">
      <p>국제교육후견인협회는 한국 국제교육의 <strong>질적·양적 성장</strong>을 위해 깊이 있는 학술 연구를 진행합니다. 외국인 유학생과 교육 현장이 실제로 겪는 문제를 살피고, 의미 있는 변화를 만들어 낼 수 있는 새로운 아이디어를 제시하는 것이 목표입니다.</p>
      <p>학술 포럼과 연구 프로젝트를 통해 연구자와 정책 담당자 모두에게 새로운 시각을 제공하고, 더 나은 유학 제도와 지원 정책의 기반을 마련합니다.</p>
    </div>
  </div>
</section>
<section class="page-body cream">
  <div class="eyebrow">주요 활동</div>
  <h2 class="h3">연구 분야</h2>
  <div class="cards">
    <div class="card"><span class="num">01</span><h4>학술 포럼</h4><p>국제교육 전문가들이 모여 유학 제도 개선과 세계 교육 흐름을 논의하는 포럼을 엽니다.</p></div>
    <div class="card"><span class="num">02</span><h4>연구 프로젝트</h4><p>중등교육 국제화, 유학생 적응과 정서 지원 등 현장에 필요한 주제를 연구합니다.</p></div>
    <div class="card"><span class="num">03</span><h4>정책 제언</h4><p>연구 결과를 바탕으로 미성년 유학생 보호와 지원을 위한 정책 방향을 제안합니다.</p></div>
  </div>
  <div class="block">
    <div class="highlight">
      <div class="big">1<small>회</small></div>
      <div>
        <h4>중등교육과정 국제화 및 교육경쟁력 강화를 위한 학술연구 포럼</h4>
        <p>2023년 12월, 협회가 처음으로 주최한 포럼입니다. 전문가들이 유학 제도의 개선 방향과 세계 교육의 흐름에 대해 의견을 나누었습니다.</p>
      </div>
    </div>
  </div>
</section>''')

    # ───────── 교육 후견인 사업 ─────────
    page('guardian.html', '교육 후견인 사업', '미성년 외국인 유학생의 생활과 학업을 교육후견인이 가까이에서 살핍니다.', 'biz', *B,
         '교육 후견인 사업', '낯선 나라에서 지내는 어린 유학생 곁에 든든한 보호자가 함께합니다.', BIZ, '''
<section class="page-body">
  <div class="narrow">
    <div class="eyebrow">사업 소개</div>
    <p class="lead">생활 적응부터 학업까지,<br>학생의 하루 전체를 살핍니다</p>
    <div class="prose">
      <p>부모와 떨어져 한국에서 공부하는 미성년 유학생에게는 일상을 함께 챙겨 줄 어른이 필요합니다. 교육후견인은 학생의 <strong>안전, 정서, 학업</strong>을 두루 살피며 학교와 학부모 사이에서 소통을 돕습니다.</p>
      <p>또한 충청북도 <strong>K-가디언 사업</strong> 등 지역과 연계한 사업을 통해 더 많은 학생이 안정적으로 생활할 수 있도록 지원합니다.</p>
    </div>
  </div>
</section>
<section class="page-body cream">
  <div class="eyebrow">지원 프로그램</div>
  <h2 class="h3">이렇게 함께합니다</h2>
  <div class="cards four">
    <div class="card"><h4>안심 귀가 점검</h4><p>학생들이 안전하게 귀가했는지 확인합니다.</p></div>
    <div class="card"><h4>야간 면담</h4><p>고민과 생활 상황을 정기적으로 듣고 살핍니다.</p></div>
    <div class="card"><h4>한국어 교육</h4><p>학교생활과 일상에 필요한 한국어를 익힙니다.</p></div>
    <div class="card"><h4>온라인 수업</h4><p>장소에 구애받지 않고 학습을 이어갑니다.</p></div>
    <div class="card"><h4>문화 강좌·체험</h4><p>한국 문화를 직접 경험하며 이해를 넓힙니다.</p></div>
    <div class="card"><h4>한복 체험</h4><p>전통 문화를 몸으로 느끼는 시간을 갖습니다.</p></div>
    <div class="card"><h4>운동회</h4><p>친구들과 어울리며 소속감을 키웁니다.</p></div>
    <div class="card"><h4>생일 파티</h4><p>가족과 떨어진 학생의 특별한 날을 함께 축하합니다.</p></div>
  </div>
  <div class="block">
    <div class="highlight">
      <div class="big">2026</div>
      <div>
        <h4>상반기 문화체험 프로그램</h4>
        <p>여러 나라에서 온 미성년 유학생들이 롯데타워 체험과 퍼스널컬러 진단 등 한국 문화 프로그램에 참여하며 정서적 안정과 공동체 소속감을 키웠습니다.</p>
        <a href="https://iega.or.kr/136" target="_blank" rel="noopener">기사 보기 ↗</a>
      </div>
    </div>
  </div>
</section>''')

    # ───────── 국제교육교류사업 ─────────
    page('exchange.html', '국제교육교류사업', '국내외 학교와 기관을 잇는 국제교육 교류를 진행합니다.', 'biz', *B,
         '국제교육교류사업', '국내외 학교와 기관을 이어 교육의 국제화와 글로벌 인재 성장을 돕습니다.', BIZ, '''
<section class="page-body">
  <div class="narrow">
    <div class="eyebrow">사업 소개</div>
    <p class="lead">학교와 학교, 나라와 나라를 잇습니다</p>
    <div class="prose">
      <p>국제교육후견인협회는 국내외 학교 및 교육기관 간의 교류를 기획하고 연결합니다. 이를 통해 <strong>교육의 국제화</strong>를 활성화하고 유학생들이 글로벌 인재로 성장할 수 있는 기회를 넓힙니다.</p>
      <p>특히 대학별 외국인 전형 정보를 얻기 어려운 고등학교 현장과 대학을 연결하는 박람회·설명회를 열어, 유학생의 진학을 실질적으로 돕고 있습니다.</p>
    </div>
  </div>
</section>
<section class="page-body cream">
  <div class="highlight">
    <div class="big">294<small>명</small></div>
    <div>
      <h4>제2회 한국대학 박람회 (2026년 7월)</h4>
      <p>서울글로벌센터에서 국내에 체류하는 미성년 외국인 학생을 위해 열렸으며, 74개 고등학교와 19개국에서 온 학생 등 294명이 참석했습니다.</p>
      <a href="https://iega.or.kr/137" target="_blank" rel="noopener">기사 보기 ↗</a>
    </div>
  </div>
  <div class="block">
    <div class="eyebrow">주요 교류</div>
    <h2 class="h3">교류 활동</h2>
    <div class="cards two">
      <div class="card"><h4>대만 교육부·대학 관계자 방문</h4><p>2026년 5월, 대만 교육부와 주요 대학 관계자들이 협회를 찾아 미성년 유학생 정서 지원 체계에 대해 논의했습니다.</p></div>
      <div class="card"><h4>북경어언대학교 장학 프로그램</h4><p>북경어언대학교와 4년 전액 장학 프로그램을 체결했습니다.</p></div>
      <div class="card"><h4>외국인 전형 입시설명회</h4><p>주요 대학이 참여하는 외국인 전형 입시설명회를 열어 학생과 학부모에게 진학 정보를 제공합니다.</p></div>
      <div class="card"><h4>한·중 기초교육 세미나</h4><p>2024년 4월, 중국 장자강 외국어학교가 주최한 세미나에 참가해 양국 교육 관계자들과 교류했습니다.</p></div>
    </div>
  </div>
</section>''')

    # ───────── 협회활동(소식) ─────────
    def post(d, t, url, desc=''):
        small = f'<small>{desc}</small>' if desc else ''
        return f'<li><a href="{url}" target="_blank" rel="noopener"><span class="d">{d}</span><span class="t">{t}{small}</span><span class="go">원문 보기 ↗</span></a></li>'
    page('news.html', '협회활동', '국제교육후견인협회의 공지사항과 언론보도입니다.', 'news', '협회활동', 'news.html',
         '협회활동', '협회의 공지사항과 언론에 소개된 활동을 전해 드립니다.',
         [('공지사항', 'news.html#notice'), ('언론보도', 'news.html#press')], f'''
<section class="page-body" id="notice">
  <div class="eyebrow">Notice</div>
  <h2 class="h3">공지사항</h2>
  <ul class="post-list">
    {post('공지', '[입시설명회] 주요대학 참여 외국인 전형 입시설명회 안내 / 신청', 'https://iega.or.kr/116')}
    {post('공지', '주요대학 참여 외국인 전형 입시설명회 개최', 'https://iega.or.kr/notice/122')}
  </ul>
</section>
<section class="page-body cream" id="press">
  <div class="eyebrow">Press</div>
  <h2 class="h3">언론보도</h2>
  <ul class="post-list" style="background:var(--white)">
    {post('2026.07.09', '미성년 외국인 유학생 대상 ‘제2회 한국대학 박람회’ 성황리 개최', 'https://iega.or.kr/137', '74개 고등학교, 19개국 학생 등 294명 참석')}
    {post('2026.06.05', '2026학년도 상반기 문화체험 프로그램 성료', 'https://iega.or.kr/136', '롯데타워 체험, 퍼스널컬러 진단 등 한국 문화 프로그램')}
    {post('2026.05.22', '대만 교육부·대학 관계자 협회 방문… 미성년 외국인 유학생 정서 지원 시스템 주목', 'https://iega.or.kr/135')}
    {post('2026.04.17', '2026학년도 회원교 10개 대학으로 확대', 'https://iega.or.kr/134')}
    {post('2026.04', '북경어언대학교와 4년 전액 장학 프로그램 체결', 'https://iega.or.kr/133')}
  </ul>
  <div class="more-row"><a class="btn-sm" href="https://iega.or.kr/category" target="_blank" rel="noopener">지난 소식 더 보기 ↗</a></div>
</section>''')

    # ───────── 회원교·협력기관 ─────────
    unis = ['경희대학교', '명지대학교', '서강대학교', '서울여자대학교', '성균관대학교',
            '수원대학교', '숭실대학교', '이화여자대학교', '한국외국어대학교', '한양대학교']
    page('members.html', '회원교·협력기관', '국제교육후견인협회와 함께하는 회원 대학과 협력기관입니다.', 'members', '참여', 'join.html',
         '회원교 · 협력기관', '고등학교에서 대학까지, 유학생의 성장을 함께 지원하는 곳들입니다.', SUP, f'''
<section class="page-body cream">
  <div class="eyebrow">2026학년도 정회원교</div>
  <h2 class="h3">회원 대학교 10곳</h2>
  <p class="section-sub" style="margin-bottom:36px">2026학년도부터 10개 대학이 정회원교로 참여해, 미성년 외국인 유학생의 고등학교 생활부터 대학 진학까지 이어지는 통합 지원을 함께합니다.</p>
  <div class="member-grid">
    {''.join(f'<div class="member">{u}</div>' for u in unis)}
  </div>
</section>
<section class="page-body">
  <div class="eyebrow">협력기관</div>
  <h2 class="h3">함께하는 기관</h2>
  <div class="cards">
    <div class="card"><h4>충청북도</h4><p>K-가디언 사업을 통해 지역 내 외국인 유학생의 정서적 안정을 함께 지원합니다.</p></div>
    <div class="card"><h4>북경어언대학교</h4><p>4년 전액 장학 프로그램을 통해 학생들의 국제 진학 기회를 넓힙니다.</p></div>
    <div class="card"><h4>함께하실 기관을 찾습니다</h4><p>학교, 교육기관, 지자체, 기업 등 유학생 지원에 뜻을 함께하실 곳의 연락을 기다립니다.</p><p style="margin-top:14px"><a class="text-link" href="join.html#inquiry">협력 문의하기 →</a></p></div>
  </div>
</section>''')

    # ───────── 회원가입 ─────────
    page('join.html', '회원가입 안내', '국제교육후견인협회 회원 유형과 혜택, 가입 문의 방법을 안내합니다.', None, '참여', 'join.html',
         '회원가입 안내', '유학생을 위한 교육 안전망에 회원으로 함께해 주세요.', SUP[:1] + [('회원가입 안내', 'join.html')] + SUP[2:], f'''
<section class="page-body">
  <div class="eyebrow">회원 유형</div>
  <h2 class="h3">누구나 함께할 수 있습니다</h2>
  <div class="cards two">
    <div class="card">
      <h4>개인 회원</h4>
      <ul><li>교육 분야 종사자</li><li>유학생 관련 업무 전문가</li><li>교육과 유학생 지원에 관심 있는 시민</li></ul>
      <h4 style="margin-top:22px">혜택</h4>
      <ul><li>협회 행사 및 활동 초대</li><li>연구 세미나 참여</li><li>정기 간행물 제공</li></ul>
    </div>
    <div class="card">
      <h4>단체 회원</h4>
      <ul><li>중등·고등 교육기관</li><li>교육 관련 단체</li><li>정부 부처 및 지방자치단체</li><li>후원 기업</li></ul>
      <h4 style="margin-top:22px">혜택</h4>
      <ul><li>협회 행사 및 활동 초대</li><li>협회와 프로그램 공동 개최 기회</li><li>연구 세미나 참여</li><li>정기 간행물 제공</li></ul>
    </div>
  </div>
  <div class="block">
    <div class="eyebrow">가입 절차</div>
    <h2 class="h3">이렇게 진행됩니다</h2>
    <div class="steps">
      <div class="step"><h4>가입 문의</h4><p>아래 문의 양식을 남기시거나 전화·이메일로 연락 주세요.</p></div>
      <div class="step"><h4>상담 및 안내</h4><p>협회 담당자가 연락드려 회원 유형과 절차를 안내해 드립니다.</p></div>
      <div class="step"><h4>가입 완료</h4><p>가입이 완료되면 협회 소식과 행사 안내를 보내 드립니다.</p></div>
    </div>
  </div>
</section>
<section class="page-body cream" id="inquiry">
  <div class="form-wrap">
    <div>
      <div class="eyebrow">가입 문의</div>
      <h2 class="h3">회원가입·협력 문의</h2>
      <div class="prose"><p>정보를 남겨 주시면 담당자가 확인 후 연락드립니다. 전화나 이메일로도 편하게 문의하실 수 있습니다.</p></div>
      <div class="contact-grid" style="grid-template-columns:1fr; gap:12px; margin-top:24px">
        <a class="contact-card" href="tel:02-6338-1730"><small>전화</small><strong>02-6338-1730</strong></a>
        <a class="contact-card" href="mailto:iega.koreaedu@gmail.com"><small>이메일</small><strong>iega.koreaedu@gmail.com</strong></a>
      </div>
    </div>
    <form class="form" name="join-inquiry" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="join-inquiry">
      <p class="hidden"><label>비워 두세요 <input name="bot-field"></label></p>
      <div class="field"><span class="lbl">회원 유형<em>*</em></span>
        <div class="radios">
          <label><input type="radio" name="member_type" value="개인 회원" checked><span>개인 회원</span></label>
          <label><input type="radio" name="member_type" value="단체 회원"><span>단체 회원</span></label>
          <label><input type="radio" name="member_type" value="협력 제안"><span>협력 제안</span></label>
        </div>
      </div>
      <div class="field hidden" id="org-field"><label for="j-org">기관·단체명</label><input type="text" id="j-org" name="organization"></div>
      <div class="field"><label for="j-name">이름<em>*</em></label><input type="text" id="j-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="j-tel">연락처<em>*</em></label><input type="tel" id="j-tel" name="phone" required placeholder="010-0000-0000" autocomplete="tel"></div>
      <div class="field"><label for="j-mail">이메일</label><input type="email" id="j-mail" name="email" autocomplete="email"></div>
      <div class="field"><label for="j-msg">문의 내용</label><textarea id="j-msg" name="message"></textarea></div>
      {consent('회원가입 및 협력 문의 응대')}
      <button class="submit" type="submit">문의 보내기</button>
    </form>
  </div>
</section>''', cta=False)

    # ───────── 후원 ─────────
    page('support.html', '후원 안내', '국제교육후견인협회 후원 방법과 기부금 공개 내역을 안내합니다.', 'support', '참여', 'join.html',
         '후원 안내', '여러분의 후원이 어린 유학생들의 든든한 울타리가 됩니다.', SUP, f'''
<section class="support">
  <div class="support-grid">
    <div>
      <div class="eyebrow">후원 방법</div>
      <h2 class="section-title white">계좌 이체로<br>바로 후원하실 수 있습니다</h2>
      <p class="section-sub white" style="margin-bottom:28px">보내주신 후원금은 미성년 외국인 유학생의 생활 지원과 교육 프로그램에 쓰이며, 모금액과 활용 실적을 투명하게 공개합니다. 후원 후 아래 양식으로 알려 주시면 확인 후 연락드립니다.</p>
      <div class="support-links">
        <a href="#inquiry">후원 문의 남기기 <span>→</span></a>
        <a href="#report">기부금 공개 내역 보기 <span>→</span></a>
      </div>
    </div>
    {ACCOUNT_CARD}
  </div>
</section>
<section class="page-body cream" id="inquiry">
  <div class="form-wrap">
    <div>
      <div class="eyebrow">후원 문의</div>
      <h2 class="h3">후원 문의하기</h2>
      <div class="prose"><p>후원을 원하시는 금액과 연락처를 남겨 주시면 담당자가 후원 방법을 안내해 드립니다.</p><p>정기 후원이나 기업·단체 후원도 편하게 문의해 주세요.</p></div>
    </div>
    <form class="form" name="donation-inquiry" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="donation-inquiry">
      <p class="hidden"><label>비워 두세요 <input name="bot-field"></label></p>
      <div class="field"><label for="d-name">후원자 이름<em>*</em></label><input type="text" id="d-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="d-tel">연락처<em>*</em></label><input type="tel" id="d-tel" name="phone" required placeholder="010-0000-0000" autocomplete="tel"></div>
      <div class="field"><span class="lbl">후원 금액<em>*</em></span>
        <div class="radios">
          <label><input type="radio" name="amount" value="1,000원"><span>1,000원</span></label>
          <label><input type="radio" name="amount" value="3,000원"><span>3,000원</span></label>
          <label><input type="radio" name="amount" value="5,000원"><span>5,000원</span></label>
          <label><input type="radio" name="amount" value="10,000원" checked><span>10,000원</span></label>
          <label><input type="radio" name="amount" value="직접 입력"><span>직접 입력</span></label>
        </div>
      </div>
      <div class="field hidden" id="amount-custom"><label for="d-amt">희망 금액 (원)</label><input type="number" id="d-amt" name="amount_custom" min="1000" step="1000" inputmode="numeric"></div>
      <div class="field"><label for="d-msg">남기실 말씀</label><textarea id="d-msg" name="message" placeholder="정기 후원, 기부금 영수증 발급 등 궁금한 점을 적어 주세요."></textarea></div>
      {consent('후원 문의 응대 및 후원 안내')}
      <button class="submit" type="submit">후원 문의 보내기</button>
    </form>
  </div>
</section>
<section class="page-body" id="report">
  <div class="eyebrow">투명한 공개</div>
  <h2 class="h3">기부금 공개</h2>
  <div class="cards two">
    <div class="pending"><b>연간 기부금 모금액 내역</b><span>2024년 기부금 모금액 내역을 준비 중입니다.</span></div>
    <div class="pending"><b>기부금 활용실적 내역</b><span>2024년 활용실적 내역을 준비 중입니다.</span></div>
  </div>
</section>''')

    # ───────── 개인정보처리방침 ─────────
    page('privacy.html', '개인정보처리방침', '국제교육후견인협회 개인정보처리방침입니다.', None, '홈', 'index.html',
         '개인정보처리방침', None, None, '''
<section class="page-body">
  <div class="narrow prose">
    <p>(사)국제교육후견인협회(이하 “협회”)는 「개인정보 보호법」에 따라 이용자의 개인정보를 보호하고, 관련 고충을 신속하게 처리하기 위하여 다음과 같이 개인정보처리방침을 둡니다.</p>
    <h2 class="h3" style="margin-top:40px">1. 수집하는 개인정보 항목과 목적</h2>
    <p>협회는 홈페이지의 회원가입 문의, 협력 문의, 후원 문의를 처리하기 위해 이름, 연락처, 이메일, 기관·단체명(선택), 후원 희망 금액(후원 문의 시), 문의 내용을 수집합니다. 수집한 정보는 문의 응대와 안내 외의 목적으로 사용하지 않습니다.</p>
    <h2 class="h3" style="margin-top:40px">2. 보유 및 이용 기간</h2>
    <p>수집한 개인정보는 문의 처리가 끝난 후 1년간 보관한 뒤 지체 없이 파기합니다. 다만 관계 법령에 따라 보존할 필요가 있는 경우에는 해당 법령에서 정한 기간 동안 보관합니다.</p>
    <h2 class="h3" style="margin-top:40px">3. 제3자 제공</h2>
    <p>협회는 이용자의 동의 없이 개인정보를 제3자에게 제공하지 않습니다. 다만 법령에 특별한 규정이 있는 경우는 예외로 합니다.</p>
    <h2 class="h3" style="margin-top:40px">4. 처리 위탁</h2>
    <p>홈페이지 문의 양식은 웹사이트 호스팅 서비스(Netlify)를 통해 접수·보관됩니다.</p>
    <h2 class="h3" style="margin-top:40px">5. 파기 절차와 방법</h2>
    <p>보유 기간이 지난 개인정보는 전자 파일의 경우 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.</p>
    <h2 class="h3" style="margin-top:40px">6. 이용자의 권리</h2>
    <p>이용자는 언제든지 자신의 개인정보 열람, 정정, 삭제, 처리 정지를 요청할 수 있으며, 협회는 지체 없이 조치합니다.</p>
    <h2 class="h3" style="margin-top:40px">7. 개인정보 보호 담당</h2>
    <p>개인정보 관련 문의는 아래로 연락해 주시기 바랍니다.<br>(사)국제교육후견인협회 사무국 · 전화 02-6338-1730 · 이메일 iega.koreaedu@gmail.com</p>
    <h2 class="h3" style="margin-top:40px">8. 시행일</h2>
    <p>이 개인정보처리방침은 2026년 10월 1일부터 적용됩니다.</p>
  </div>
</section>''', cta=False)

    # ───────── 문의 완료 / 404 ─────────
    def simple(fname, title, heading, msg):
        html = head(title, msg) + nav_html() + f'''
<header class="page-hero" style="min-height:100vh;display:flex;align-items:center">
  <div class="hero-bg-grid"></div><div class="hero-bg-glow"></div>
  <div class="page-hero-inner">
    <div class="eyebrow">IEGA</div>
    <h1>{heading}</h1>
    <p>{msg}</p>
    <div class="hero-buttons" style="margin-top:36px"><a class="btn-primary" href="index.html">홈으로 가기</a><a class="btn-text" href="tel:02-6338-1730">02-6338-1730 →</a></div>
  </div>
</header>
<script src="script.js"></script>
</body>
</html>
'''
        open(os.path.join('site', fname), 'w', encoding='utf-8').write(html)
    simple('thanks.html', '문의 접수 완료', '문의가 접수되었습니다', '소중한 관심에 감사드립니다. 담당자가 확인한 뒤 남겨 주신 연락처로 연락드리겠습니다.')
    simple('404.html', '페이지를 찾을 수 없습니다', '페이지를 찾을 수 없습니다', '주소가 바뀌었거나 삭제된 페이지입니다. 홈에서 원하시는 메뉴를 찾아 주세요.')
