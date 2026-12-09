# -*- coding: utf-8 -*-
"""补玻璃-落笔：按一张逐字笔清单，往 `axis\\玻璃.jsonl` 一笔一笔落。

玻璃（`.dsh-switchman\\axis\\玻璃.jsonl`）是天正本改动账，只追加。
**唯一合法写入口是 `轴模块.记一笔(...)`**，这个脚本绝不自己拼 jsonl 行写文件。

清单每行一笔，字段：
    {"天","段","批号","类型","原行","新行","谁"}
  类型只认 补 / 改 / 空 / 删（白名单之外一律不收）；
  改、删 必须有原行（要动的那一行，逐字）；
  补、改、空 必须有新行（要摆上去的那一行，逐字）；
  缺字段、类型不认识 → 整张清单不收，退 3，一个字节都不写。

用法（工作区根目录）：
  python .dsh-switchman\\run\\补玻璃-落笔.py --清单 <jsonl路径>
      干跑：只打印「将写 N 笔（按天/按类型）＋前几笔预览」，一个字节不写，退 0。
  python .dsh-switchman\\run\\补玻璃-落笔.py --清单 <jsonl路径> --天 2026-11-19
      只落某一天（那天在清单里一笔都没有 → 退 3）。
  python .dsh-switchman\\run\\补玻璃-落笔.py --清单 <jsonl路径> --写
      真写。顺序钉死：
        ① 先把 axis\\玻璃.jsonl 复制到
           .dsh-switchman\\backups\\玻璃落笔-<YYYYMMDD-HHMMSS-毫秒>\\玻璃.jsonl
           （备份先做，做不成退 3，玻璃一个字节不动；同名目录已存在就加序号）
        ② 再逐笔调 轴模块.记一笔（原话留空，谁照清单）
        ③ 打完报告：写前/写后 sha256、字节、笔数，并按天计数
      写失败 → 退 1（已经写进去的笔不撤，报告里说清成几笔败几笔）。

幂等闸（2026-11-24 加）：干跑和 --写 都先读现有玻璃；清单里「天+段+类型+原行+新行」
已经一模一样的笔，一律算「已有」跳过、不重复追加。所以同一张清单连跑两次，
第二次一笔都不写、也不建备份目录。

退出码：0 正常（干跑或有写全成）；1 有笔写失败；2 跑不起来；3 清单不合规/不写。
"""
import hashlib
import importlib.util
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

WS = Path(__file__).resolve().parents[2]
SW = WS / ".dsh-switchman"
玻璃 = SW / "axis" / "玻璃.jsonl"
备份根 = SW / "backups"
轴模块路 = SW / "v3" / "run" / "模块" / "写轴" / "内部" / "轴模块.py"

类型白名单 = ("补", "改", "空", "删")
该有原行 = ("改", "删")
该有新行 = ("补", "改", "空")
必填键 = ("天", "段", "批号", "类型", "原行", "新行", "谁")
默认谁 = "补玻璃（回档重放对盘上）"
天样子 = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def 指纹(路):
    """(sha256, 字节数)；文件不在给 ("", -1)。"""
    if not 路.is_file():
        return "", -1
    b = 路.read_bytes()
    return hashlib.sha256(b).hexdigest(), len(b)


def 数笔数(路):
    """玻璃里有几笔（非空行数；坏行也算一笔，够当「前后对没对得上」的粗尺）。"""
    if not 路.is_file():
        return 0
    return sum(1 for x in 路.read_text(encoding="utf-8-sig").splitlines() if x.strip())


def 笔键(笔):
    """判断「这一笔是不是已经在玻璃里」的键：天+段+类型+原行+新行（逐字）。"""
    return (str(笔.get("天") or "").strip(), str(笔.get("段") or "").strip(),
            str(笔.get("类型") or "").strip(),
            str(笔.get("原行") or ""), str(笔.get("新行") or ""))


def 现有键们(路):
    """读现有玻璃的笔键集合（坏行/非对象跳过，不影响判重）。"""
    键们 = set()
    if not 路.is_file():
        return 键们
    for 行 in 路.read_text(encoding="utf-8-sig").splitlines():
        行 = 行.strip()
        if not 行:
            continue
        try:
            数 = json.loads(行)
        except ValueError:
            continue
        if isinstance(数, dict):
            键们.add(笔键(数))
    return 键们


def 分已新(笔们):
    """幂等闸：已经记过的挑出来。返回 (要写的, 已有的)。"""
    有 = 现有键们(玻璃)
    新, 已 = [], []
    for b in 笔们:
        (已 if 笔键(b) in 有 else 新).append(b)
    return 新, 已


def 报跳过(已们):
    if not 已们:
        return
    print("已有，跳过 %d 笔" % len(已们))
    报统计(已们)


def 校验一笔(i, 数):
    """返回 (笔, None) 或 (None, 错因)。i 是清单里的行号（从 1 起）。"""
    if not isinstance(数, dict):
        return None, "第 %d 行不是 JSON 对象" % i
    缺 = [k for k in 必填键 if k not in 数]
    if 缺:
        return None, "第 %d 行缺字段：%s" % (i, "、".join(缺))
    天 = str(数.get("天") or "").strip()
    段 = str(数.get("段") or "").strip()
    类型 = str(数.get("类型") or "").strip()
    原行 = str(数.get("原行") or "")
    新行 = str(数.get("新行") or "")
    谁 = str(数.get("谁") or "").strip() or 默认谁
    批号 = str(数.get("批号") or "").strip()
    if not 天样子.match(天):
        return None, "第 %d 行的天不像日期：%r" % (i, 天)
    if not 段:
        return None, "第 %d 行的段是空的" % i
    if 类型 not in 类型白名单:
        return None, "第 %d 行的类型「%s」不在白名单（%s）里" % (
            i, 类型 or "（空）", "/".join(类型白名单))
    if 类型 in 该有原行 and not 原行.strip():
        return None, "第 %d 行是「%s」，却没给原行（要动的那一行）" % (i, 类型)
    if 类型 in 该有新行 and not 新行.strip():
        return None, "第 %d 行是「%s」，却没给新行（要摆上去的那一行）" % (i, 类型)
    return {"天": 天, "段": 段, "批号": 批号, "类型": 类型,
            "原行": 原行, "新行": 新行, "谁": 谁, "_行号": i}, None


def 读清单(路):
    """返回 (笔们, 错们)。任何一行不合规就整张不收（错们非空）。"""
    if not 路.is_file():
        return [], ["找不到清单：%s" % 路]
    笔们 = []
    错们 = []
    for i, 行 in enumerate(路.read_text(encoding="utf-8-sig").splitlines(), 1):
        行 = 行.strip()
        if not 行:
            continue
        try:
            数 = json.loads(行)
        except ValueError as e:
            错们.append("第 %d 行不是合法 JSON（%s）" % (i, e))
            continue
        笔, 错 = 校验一笔(i, 数)
        if 错:
            错们.append(错)
        else:
            笔们.append(笔)
    if not 笔们 and not 错们:
        错们.append("清单里一行笔都没有：%s" % 路)
    return 笔们, 错们


def 载轴模块():
    """按包路径导入；导不进来再按文件路径装（两种都试，绝不再开写路）。"""
    sys.path.insert(0, str(SW / "v3"))
    sys.path.insert(0, str(SW / "v3" / "run"))
    try:
        from 模块.写轴.内部 import 轴模块  # noqa: E402
        return 轴模块
    except Exception:
        pass
    if not 轴模块路.is_file():
        raise RuntimeError("找不到 %s" % 轴模块路)
    spec = importlib.util.spec_from_file_location("_落笔_轴模块", str(轴模块路))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def 按天码(笔们):
    """{天: [笔...]}，天按出现先后排。"""
    桶 = {}
    for b in 笔们:
        桶.setdefault(b["天"], []).append(b)
    return 桶


def 按类型(笔们):
    桶 = {}
    for b in 笔们:
        桶[b["类型"]] = 桶.get(b["类型"], 0) + 1
    return 桶


def 摘要(文, 长=48):
    文 = str(文 or "").replace("\n", " ")
    return 文 if len(文) <= 长 else 文[:长] + "…"


def 报统计(笔们):
    天桶 = 按天码(笔们)
    类桶 = 按类型(笔们)
    print("按天：" + "、".join("%s %d 笔" % (t, len(v)) for t, v in 天桶.items()))
    print("按类型：" + "、".join("%s %d" % (k, 类桶[k]) for k in 类型白名单 if k in 类桶))


def 干跑(笔们, 已们):
    print("清单 %d 笔：将写 %d 笔（干跑，一个字节不写；已有 %d 笔会跳过）"
          % (len(笔们) + len(已们), len(笔们), len(已们)))
    报统计(笔们)
    报跳过(已们)
    if not 笔们:
        print("清单里的笔玻璃里全都有，没有要写的。")
        return 0
    print("前几笔预览：")
    for 序, b in enumerate(笔们[:3], 1):
        # 带日期的段本身就从天写起，别再重复印一遍天
        时间 = b["段"] if b["段"].startswith(b["天"]) else b["天"] + " " + b["段"]
        if b["类型"] in ("改", "删"):
            print("  %d. %s %s：原「%s」→ 新「%s」"
                  % (序, 时间, b["类型"],
                     摘要(b["原行"]), 摘要(b["新行"]) or "（删掉）"))
        else:
            print("  %d. %s %s：新「%s」"
                  % (序, 时间, b["类型"], 摘要(b["新行"])))
    print("要真写加 --写。")
    return 0


def 备份目录新():
    """新备份目录；同一毫秒撞名就往后加序号（连跑两次不会覆盖前一份备份）。"""
    基 = datetime.now().strftime("%Y%m%d-%H%M%S-%f")[:-3]
    for n in range(1, 1000):
        名 = "玻璃落笔-" + 基 + ("" if n == 1 else "-" + str(n))
        目录 = 备份根 / 名
        if not 目录.exists():
            return 目录
    raise RuntimeError("备份目录连撞 999 次，不敢再猜")


def 真写(笔们, 已们):
    if not 玻璃.is_file():
        print("跑不起来：找不到 %s" % 玻璃)
        return 2
    if not 笔们:
        print("已有，跳过 %d 笔；没有要写的，一笔不写、不建备份。" % len(已们))
        报统计(已们)
        return 0
    try:
        模 = 载轴模块()
    except Exception as e:  # noqa: BLE001
        print("跑不起来：轴模块载不进来（%s），不写。" % e)
        return 2

    # ① 备份先做；做不成就退 3，玻璃一个字节不动
    try:
        备份目录 = 备份目录新()
        备份目录.mkdir(parents=True)
        备份路 = 备份目录 / "玻璃.jsonl"
        shutil.copy2(str(玻璃), str(备份路))
        if 指纹(备份路) != 指纹(玻璃):
            raise RuntimeError("备份跟原件的 sha256/字节对不上")
    except Exception as e:  # noqa: BLE001
        print("退 3：备份没做成，玻璃一个字节没动（%s）" % e)
        return 3
    print("先备份：%s" % 备份路)

    前纹, 前字 = 指纹(玻璃)
    前笔 = 数笔数(玻璃)
    print("写前玻璃：sha256 %s，%d 字节，%d 笔" % (前纹, 前字, 前笔))
    if 已们:
        print("已有，跳过 %d 笔" % len(已们))
        报统计(已们)

    # ② 逐笔走唯一写入口
    成们 = []
    败 = 0
    for b in 笔们:
        try:
            模.记一笔(str(WS), b["天"], b["段"], b["批号"], b["类型"],
                      b["原行"], b["新行"], "", b["谁"])
            成们.append(b)
        except Exception as e:  # noqa: BLE001
            败 += 1
            print("  写失败（第 %d 行 %s %s）：%s"
                  % (b["_行号"], b["天"], b["段"], e))

    # ③ 报告
    后纹, 后字 = 指纹(玻璃)
    后笔 = 数笔数(玻璃)
    print("写完：成 %d 笔、败 %d 笔" % (len(成们), 败))
    print("写后玻璃：sha256 %s，%d 字节，%d 笔" % (后纹, 后字, 后笔))
    print("笔数：%d → %d（%s）"
          % (前笔, 后笔, "对得上" if 后笔 == 前笔 + len(成们) else "对不上，要查"))
    报统计(成们)
    print("备份留着：%s" % 备份路)
    return 0 if 败 == 0 else 1


def 主(argv):
    清单路 = ""
    只要 = ""
    要写 = False
    号 = 0
    while 号 < len(argv):
        词 = argv[号]
        if 词 == "--清单":
            if 号 + 1 >= len(argv):
                print("--清单 后面要跟一份 jsonl 路径")
                return 3
            清单路 = argv[号 + 1]
            号 += 2
        elif 词.startswith("--清单="):
            清单路 = 词[len("--清单="):]
            号 += 1
        elif 词 == "--天":
            if 号 + 1 >= len(argv):
                print("--天 后面要跟一天（例：--天 2026-11-19）")
                return 3
            只要 = argv[号 + 1]
            号 += 2
        elif 词.startswith("--天="):
            只要 = 词[len("--天="):]
            号 += 1
        elif 词 == "--写":
            要写 = True
            号 += 1
        elif 词 in ("-h", "--帮助", "--help"):
            print(__doc__)
            return 0
        else:
            print("看不懂这个参数：%s（只认 --清单 / --天 / --写）" % 词)
            return 3

    if not 清单路:
        print("缺 --清单：要一份逐字笔清单（jsonl）。")
        return 3

    笔们, 错们 = 读清单(Path(清单路))
    if 错们:
        print("清单不合规，一笔都不写（退 3）：")
        for 错 in 错们[:20]:
            print("  " + 错)
        if len(错们) > 20:
            print("  ……另有 %d 条" % (len(错们) - 20))
        return 3

    if 只要:
        只要 = 只要.strip()
        笔们 = [b for b in 笔们 if b["天"] == 只要]
        if not 笔们:
            print("清单里没有 %s 这一天的笔（退 3，一笔都不写）。" % 只要)
            return 3

    # 幂等闸：先在现有玻璃里判重，已记过的挑出来（干跑也判，只读不写）
    新, 已 = 分已新(笔们)
    return 真写(新, 已) if 要写 else 干跑(新, 已)


if __name__ == "__main__":
    try:
        码 = 主(sys.argv[1:])
    except KeyboardInterrupt:
        码 = 130
    except Exception as e:  # noqa: BLE001
        print("出错停下：%s：%s" % (e.__class__.__name__, e))
        码 = 2
    sys.exit(码)
