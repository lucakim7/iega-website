# -*- coding: utf-8 -*-
"""기존 홈페이지(iega.or.kr, 티스토리) 내용 백업 묶음 만들기."""
import os, re, json, csv, shutil, html as H, datetime

DATE = '20261105'
OUT = f'backup/IEGA_기존홈페이지_백업_{DATE}'
CATS = {'협회활동/공지사항': '공지사항', '협회활동/언론보도': '언론보도', '협회활동/협회활동': '협회활동',
        '협회활동/관련소식': '관련소식', '협회활동/자료실': '자료실'}

P = json.load(open('data/posts.json', encoding='utf-8'))
PAGES = json.load(open('data/pages_text.json', encoding='utf-8'))
P.sort(key=lambda p: (p['pub'], p['id']), reverse=True)

CSS = """body{font-family:'Malgun Gothic','Apple SD Gothic Neo',sans-serif;max-width:860px;margin:0 auto;padding:32px 20px;color:#222;line-height:1.8;word-break:keep-all}
h1{font-size:26px;line-height:1.4}a{color:#1C4F7F}img{max-width:100%;border-radius:8px;margin:12px 0}
.meta{color:#777;font-size:14px;margin-bottom:24px}.meta span{margin-right:14px}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border-bottom:1px solid #e5e5e5;padding:8px 6px;text-align:left;vertical-align:top}
th{background:#f4f6f9}.cat{display:inline-block;background:#EAF3FC;color:#1C4F7F;border-radius:10px;padding:1px 8px;font-size:12px}
.note{background:#FFF8E5;border-radius:8px;padding:10px 14px;font-size:14px}nav a{margin-right:12px}"""

def safe(s, n=40):
    s = re.sub(r'[\\/:*?"<>|\n\r\t]', ' ', s).strip()
    return re.sub(r'\s+', ' ', s)[:n].strip()

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    for d in ['글', '첨부파일', '소개페이지', '사진/글', '사진/소개페이지', '사진/공통', 'data']:
        os.makedirs(f'{OUT}/{d}')
    # 사진
    for f in os.listdir('img/posts'): shutil.copy(f'img/posts/{f}', f'{OUT}/사진/글/{f}')
    for f in os.listdir('img/pages'): shutil.copy(f'img/pages/{f}', f'{OUT}/사진/소개페이지/{f}')
    for f in os.listdir('img'):
        if f.endswith('.webp'): shutil.copy(f'img/{f}', f'{OUT}/사진/공통/{f}')
    for f in os.listdir('backup/pdf'): shutil.copy(f'backup/pdf/{f}', f'{OUT}/첨부파일/{f}')
    # 원본 데이터
    shutil.copy('data/posts.json', f'{OUT}/data/posts.json')
    shutil.copy('data/pages_text.json', f'{OUT}/data/pages_text.json')

    rows, files_all = [], []
    for p in P:
        cat = CATS.get(p['cat'], p['cat'])
        date = p['pub'][:10]
        fname = f"{date}_{p['id']}_{safe(p['title'])}.html"
        body = re.sub(r'<img data-i="(\d+)">', lambda m: f'<img src="../사진/글/a{p["id"]}_{m.group(1)}.webp" alt="">', p['body'])
        files_html = ''
        if p['files']:
            names = [re.sub(r'\s+[\d.]+MB$', '', re.sub(r'\s+', ' ', x['name']).strip()) for x in p['files']]
            files_all += [(p['id'], p['title'], n) for n in names]
            files_html = '<div class="note"><b>첨부파일 (PDF 원본 포함)</b><br>' + '<br>'.join(f'<a href="../첨부파일/{H.escape(n)}">📄 {H.escape(n)}</a>' for n in names) + '</div>'
        html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(p['title'])}</title><style>{CSS}</style></head><body>
<nav><a href="../보기.html">← 전체 목록</a></nav>
<h1>{H.escape(p['title'])}</h1>
<div class="meta"><span class="cat">{cat}</span><span>{date}</span><span>원래 주소: https://iega.or.kr/{p['id']}</span></div>
{files_html}
<article>{body}</article>
</body></html>"""
        open(f'{OUT}/글/{fname}', 'w', encoding='utf-8').write(html)
        text = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', p['body']))).strip()
        rows.append(dict(번호=p['id'], 분류=cat, 날짜=date, 제목=p['title'], 사진수=len(p['imgs']),
                         첨부파일수=len(p['files']), 원래주소=f"https://iega.or.kr/{p['id']}", 백업파일=f'글/{fname}', 본문=text))

    # 목록 (엑셀용, 한글 깨짐 방지 BOM)
    with open(f'{OUT}/목록.csv', 'w', encoding='utf-8-sig', newline='') as fp:
        w = csv.DictWriter(fp, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    # 소개 페이지
    for k, v in PAGES.items():
        open(f'{OUT}/소개페이지/{k}.txt', 'w', encoding='utf-8').write(f'[{k}] 원래 주소: https://iega.or.kr/pages/{k}\n\n{v or "(글 없음 · 이미지만 있는 페이지)"}\n')

    # 첨부파일 목록
    with open(f'{OUT}/첨부파일_목록.txt', 'w', encoding='utf-8') as fp:
        fp.write('기존 홈페이지에 첨부된 PDF 목록 (원본 파일은 "첨부파일" 폴더에 있음)\n\n')
        for i, t, n in files_all: fp.write(f'- [{i}] {t}\n    {n}\n')

    # 보기.html
    trs = ''.join(f"<tr><td>{r['날짜']}</td><td><span class='cat'>{r['분류']}</span></td><td><a href=\"{H.escape(r['백업파일'])}\">{H.escape(r['제목'])}</a></td><td>{r['사진수']}</td></tr>" for r in rows)
    pg = ''.join(f'<li><a href="소개페이지/{k}.txt">{k}</a></li>' for k in PAGES)
    cnt = {}
    for r in rows: cnt[r['분류']] = cnt.get(r['분류'], 0) + 1
    summary = ' · '.join(f'{k} {v}' for k, v in cnt.items())
    open(f'{OUT}/보기.html', 'w', encoding='utf-8').write(f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>IEGA 기존 홈페이지 백업 {DATE}</title><style>{CSS}</style></head><body>
<h1>국제교육후견인협회 기존 홈페이지 백업</h1>
<div class="meta"><span>백업일 2026-11-05</span><span>원본: https://iega.or.kr (티스토리)</span></div>
<p>게시글 {len(rows)}개 ({summary}) · 사진 {sum(r['사진수'] for r in rows)}장 · 소개 페이지 {len(PAGES)}개</p>
<div class="note">사진은 웹용 크기(가로 최대 약 820~1000px)로 저장되어 있어요. 첨부 PDF {len(files_all)}개는 '첨부파일' 폴더에 원본 그대로 들어 있어요.</div>
<h2>소개 페이지</h2><ul>{pg}</ul>
<h2>게시글</h2><table><tr><th>날짜</th><th>분류</th><th>제목</th><th>사진</th></tr>{trs}</table>
</body></html>""")

    open(f'{OUT}/처음_읽어주세요.txt', 'w', encoding='utf-8').write(f"""국제교육후견인협회 기존 홈페이지 백업 ({DATE})
==================================================

원본 사이트: https://iega.or.kr (티스토리 블로그 + 페이지 꾸미기)

[여는 방법]
- '보기.html'을 더블클릭하면 인터넷 창에서 전체 목록과 글을 볼 수 있어요. (인터넷 연결 없이도 열려요)
- '목록.csv'는 엑셀로 열면 글 목록과 본문 전체를 표로 볼 수 있어요.

[폴더 구성]
- 글/            게시글 {len(rows)}개 (날짜_번호_제목.html)
- 첨부파일/        언론보도 원문 PDF {len(files_all)}개
- 사진/글/        게시글 속 사진 (a번호_순서.webp)
- 사진/소개페이지/  협회개요·사업소개·연혁 등 소개 페이지 사진
- 사진/공통/       로고, 메인 사진, 협력기관 로고
- 소개페이지/      협회개요·인사말·연혁 등 소개 글 ({len(PAGES)}개)
- data/           컴퓨터용 원본 데이터 (posts.json, pages_text.json)
- 첨부파일_목록.txt 기존 글에 붙어 있던 PDF {len(files_all)}개 목록

[참고]
- 사진은 웹용 크기(가로 약 820~1000px)로 저장되어 있어요. 원본 크기가 필요하면 따로 요청해 주세요.
""")
    print('posts', len(rows), 'files', len(files_all), 'pages', len(PAGES))

if __name__ == '__main__':
    main()
