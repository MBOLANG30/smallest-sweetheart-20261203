import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
G=os.getenv
I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f))
n=c['name'];h=c['history'];m=c['message']
M=dict(happy='yay',sad='hug',tired='nap',anxious='calm',angry='vent',excited='hype',lonely='alone',bored='game')[c['mood']]
w={x.lower() for x in W(m)if len(x)>2}
B=[];L=''
for t in h:
 if t[:6]=='user: 'and any(len(x)>2 and x.lower() in w for x in W(t[6:])):B+=N(t[6:])
 if t[:11]=='companion: ':L=t[11:]
r=f'Oh {n}, {M}! '+('noted '+' and '.join(B)+'.'if B else'all ears.')
if L and[x.lower() for x in W(r)]==[x.lower() for x in W(L)]:r+=' again'
open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':N(m)[:10]})+'\n')
