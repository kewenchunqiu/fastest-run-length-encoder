import sys
s=sys.stdin.read().strip()
out=[];a=out.append;prev='';n=0
for c in s:
 if c==prev:n+=1
 else:
  if prev:a(prev);a(str(n))
  prev=c;n=1
if prev:a(prev);a(str(n))
sys.stdout.write(''.join(out))
