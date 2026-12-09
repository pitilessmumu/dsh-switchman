import io
p=r".dsh-switchman\axis-work\segments\2026-11-17.md"
raw=io.open(p,"rb").read()
print("字节",len(raw),"CRLF",raw.count(b"\r\n"),"LF",raw.count(b"\n"))
t=raw.decode("utf-8")
lines=t.splitlines()
print("行数",len(lines))
for i,l in enumerate(lines):
    print(i, repr(l[:60]))
