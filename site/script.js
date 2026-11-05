
// 언어별 짧은 문구
const LANG = document.documentElement.lang || 'ko';
const MSG = {
  copied: { ko: '복사되었습니다 ✓', en: 'Copied ✓', ja: 'コピーしました ✓', 'zh-CN': '已复制 ✓', 'zh-TW': '已複製 ✓' },
  photo: { ko: n => n + '번 사진', en: n => 'Photo ' + n, ja: n => '写真 ' + n, 'zh-CN': n => '第' + n + '张', 'zh-TW': n => '第' + n + '張' },
};
const t = (k, ...a) => { const v = (MSG[k] || {})[LANG] ?? MSG[k].ko; return typeof v === 'function' ? v(...a) : v; };
// 언어 메뉴: 바깥을 누르면 닫기
document.addEventListener('click', e => document.querySelectorAll('details.lang[open]').forEach(d => { if (!d.contains(e.target)) d.removeAttribute('open'); }));
// 헤더 그림자 · 모바일 메뉴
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
    b.type = 'button'; b.setAttribute('aria-label', t('photo', i + 1));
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
    try { await navigator.clipboard.writeText(btn.dataset.copy); btn.textContent = t('copied'); }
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
