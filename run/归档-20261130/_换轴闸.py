import io
p = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\旧\run\mem-to-corpus.py"
t = io.open(p, encoding="utf-8").read()
old = '''    axis_n = axis_write(OUT)
    if axis_n == 0:
        # 轴的格式一旦没认上，库会「照样建成功、只是少一百多段」，然后原子换名——
        # 静默少行比报错更坏（2026-11-07 侦察出来的），所以这里硬停。
        sys.exit("轴一行都没进语料：格式没认上，不换库")
    print("轴并入：%d 行" % axis_n)'''
new = '''    axis_n = axis_write(OUT)
    # 2026-11-13 03:27：轴行不再进语料（见 axis_write 顶上那段），改由 db-build 从轴正本收进 axis_rows。
    # 但「轴一行都没认上」这道硬闸必须留着，只是检查的地方换了：这里数一遍轴正本里认得的行，
    # 数不出来就硬停——绝不允许「库照样建成、只是少一百多条轴行」再被原子换名（2026-11-07 的教训）。
    _轴正本 = Path(config.AXIS_DIR)
    _轴行 = 0
    if _轴正本.is_dir():
        for _p in sorted(_轴正本.glob("*.md")):
            for _ln in _p.read_text(encoding="utf-8", errors="replace").splitlines():
                if RE_AXIS_ROW.match(_ln) and not _gate.check(_ln)[0]:
                    _轴行 += 1
    if _轴行 == 0:
        sys.exit("轴一行都没认上（轴正本 %s）：格式没认上，不换库" % _轴正本)
    print("轴正本认得 %d 行（由建库那一步收进 axis_rows，不再重复进语料）" % _轴行)'''
assert old in t
io.open(p, "w", encoding="utf-8").write(t.replace(old, new, 1))
print("ok")
