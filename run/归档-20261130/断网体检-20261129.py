# -*- coding: utf-8 -*-
"""断网体检：一次跑完，只报结论和异常项。

查六样：本机地址与网关、系统代理/环境变量、DNS 解析、TCP 443 直连、本地代理端口、
MTU 分片。不发任何表单、不改网络设置。
"""
import os
import re
import socket
import subprocess
import sys
import time

域名 = ["www.baidu.com", "www.google.com", "chatgpt.com", "play.google.com",
        "api.openai.com", "www.aliyun.com"]
本地代理端口 = [7890, 7891, 7897, 1080, 10808, 10809, 8889]


def 行们(命令, 超时=12):
    try:
        r = subprocess.run(命令, capture_output=True, text=True, timeout=超时,
                           errors="replace", shell=isinstance(命令, str))
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:  # noqa: BLE001
        return "（跑不动：%s）" % e


def 本机():
    出 = 行们("ipconfig")
    ips = re.findall(r"IPv4 地址[^\d]*([\d.]+)", 出) or re.findall(r"IPv4 Address[^\d]*([\d.]+)", 出)
    网关 = re.findall(r"默认网关[^\d]*([\d.]+)", 出) or re.findall(r"Default Gateway[^\d]*([\d.]+)", 出)
    dns = re.findall(r"(?:DNS 服务器|DNS Servers)[^\d]*([\d.]+)", 出)
    return ips, 网关, dns


def 代理():
    出 = []
    for k in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY"):
        v = os.environ.get(k) or os.environ.get(k.lower())
        if v:
            出.append("%s=%s" % (k, v))
    注 = 行们('reg query "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Internet Settings" /v ProxyEnable')
    服 = 行们('reg query "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Internet Settings" /v ProxyServer')
    开 = "0x1" in 注
    return 出, 开, (服.strip().splitlines()[-1].strip() if 服.strip() else "")


def 解(名):
    try:
        t = time.time()
        infos = socket.getaddrinfo(名, 443, proto=socket.IPPROTO_TCP)
        ips = sorted({i[4][0] for i in infos})
        return ips, int((time.time() - t) * 1000), ""
    except Exception as e:  # noqa: BLE001
        return [], 0, "%s: %s" % (type(e).__name__, e)


def 连(名, 端口=443, 次数=2):
    结果 = []
    for _ in range(次数):
        try:
            t = time.time()
            s = socket.create_connection((名, 端口), timeout=6)
            s.close()
            结果.append(int((time.time() - t) * 1000))
        except Exception as e:  # noqa: BLE001
            结果.append("%s" % type(e).__name__)
    return 结果


def 口(端口):
    for 地 in ("127.0.0.1",):
        try:
            s = socket.create_connection((地, 端口), timeout=1.2)
            s.close()
            return True
        except Exception:  # noqa: BLE001
            continue
    return False


def ping(目标, 次数=2, 不分片=True):
    cmds = ["ping", "-n", str(次数)]
    if 不分片:
        cmds += ["-f", "-l", "1472"]
    cmds.append(目标)
    出 = 行们(cmds, 超时=15)
    丢 = re.search(r"丢失 = (\d+)", 出) or re.search(r"Lost = (\d+)", 出)
    均 = re.search(r"平均 = (\d+)ms", 出) or re.search(r"Average = (\d+)ms", 出)
    return (丢.group(1) if 丢 else "?"), (均.group(1) if 均 else "?"), ("需要拆分" in 出 or "too large" in 出.lower())


def 主():
    ips, 网关, dns = 本机()
    print("== 本机 ==")
    print("IPv4：%s" % ("、".join(ips) or "没读到"))
    print("网关：%s" % ("、".join(网关) or "没读到"))
    print("DNS ：%s" % ("、".join(dns[:4]) or "没读到"))

    环, 系统代理开, 代理服 = 代理()
    print("\n== 代理 ==")
    print("环境变量：%s" % ("、".join(环) or "无"))
    print("系统代理：%s%s" % ("开着" if 系统代理开 else "关着", ("（%s）" % 代理服) if 代理服 else ""))
    活口 = [p for p in 本地代理端口 if 口(p)]
    print("本地代理端口：%s" % ("、".join(str(p) for p in 活口) or "一个都没开"))

    print("\n== 解析 ==")
    坏 = 0
    for 名 in 域名:
        ips2, 毫秒, 错 = 解(名)
        if 错:
            坏 += 1
            print("  %-16s 解不出（%s）" % (名, 错))
            continue
        可 = "、".join(ips2[:3])
        疑 = any(x.startswith(("0.", "127.")) for x in ips2)
        print("  %-16s %dms  %s%s" % (名, 毫秒, 可, "  ← 像是被拦" if 疑 else ""))
        if 疑:
            坏 += 1

    print("\n== TCP 443 直连（不经代理）==")
    坏连 = 0
    for 名 in 域名:
        得 = 连(名)
        if any(isinstance(x, str) for x in 得):
            坏连 += 1
        print("  %-16s %s" % (名, "、".join("%sms" % x if isinstance(x, int) else x for x in 得)))

    print("\n== 网关与 MTU ==")
    for 目标 in (网关[0] if 网关 else "192.168.1.1", "223.5.5.5", "8.8.8.8"):
        丢, 均, 需拆 = ping(目标)
        print("  %-15s 丢包 %s／平均 %sms%s" % (目标, 丢, 均, "  ← MTU 偏小" if 需拆 else ""))

    print("\n== 结论 ==")
    问题 = []
    if 坏:
        问题.append("%d 个域名解析不出来或被拦" % 坏)
    if 坏连:
        问题.append("%d 个域名 443 直连不通" % 坏连)
    if 系统代理开 and not 活口:
        问题.append("系统代理开着，但本地代理端口一个都没开——这就是『网很奇怪』的典型：流量被指到一个空端口")
    if not 问题:
        print("没查出硬伤：解析正常、443 能连。慢或断多半在链路质量上。")
    else:
        for x in 问题:
            print("· " + x)
    return 0


if __name__ == "__main__":
    sys.exit(主())
