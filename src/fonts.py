import re,urllib.request
t=open('src/g.css',encoding='utf-8').read(); out=[]
for sub,b in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',t,re.S):
    if sub not in('latin','arabic'): continue
    fam=re.search(r"family: '([^']+)'",b)[1].split()[0].lower(); w=re.search(r'weight: ([\d ]+)',b)[1].split()[0]
    u=re.search(r'url\((.*?)\)',b)[1]; n=f'{fam}-{sub}-{w}.woff2'
    urllib.request.urlretrieve(u,'dist/assets/f/'+n); out.append(b.replace(u,'f/'+n))
open('src/fonts.css','w',encoding='utf-8').write('\n'.join(out)); print(len(out))
