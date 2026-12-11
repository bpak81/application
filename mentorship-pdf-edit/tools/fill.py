import sys,json
tpl,out,js=sys.argv[1:]
t=open(tpl).read()
for k,v in json.loads(open(js).read()).items(): t=t.replace('%'+k+'%',v)
open(out,'w').write(t)
