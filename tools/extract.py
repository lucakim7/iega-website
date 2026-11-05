import json,glob,re,base64,os,sys
D='/root/.claude/projects/-home-claude/2381e16e-38e5-5d1a-87cb-29abfbce9ce8/tool-results/'
os.makedirs('/home/claude/img/posts',exist_ok=True); os.makedirs('/home/claude/files',exist_ok=True)
n=0;errs=[]
for f in sorted(glob.glob(D+'mcp-remote-devices-Claude_Browser__javascript_tool-*.txt')):
    txt=''.join(d.get('text','') for d in json.load(open(f)))
    try: txt=json.loads(txt.split('\n\n(captured')[0])
    except Exception: pass
    if not isinstance(txt,str): continue
    for name,mime,b in re.findall(r'@@IMG:(a[a-z0-9]+_\d+)\|data:image/(\w+);base64,([A-Za-z0-9+/=]+)@@END',txt):
        open(f'/home/claude/img/posts/{name}.webp','wb').write(base64.b64decode(b)); n+=1
    for name,b in re.findall(r'@@FILE:([^|]+)\|([A-Za-z0-9+/=]+)@@END',txt):
        open(f'/home/claude/files/{name}','wb').write(base64.b64decode(b))
    errs+=re.findall(r'@@ERR:[^\n@"]*',txt)
print('imgs',len(os.listdir('/home/claude/img/posts')),'files',len(os.listdir('/home/claude/files')))
print(errs)
