#!/usr/bin/env python3
# 从小报告(xiaobaogao)官方 catalog.json 转换为 mihomo/Clash 纯域名规则集
# 源项目: https://github.com/bufanche/xiaobaogao
# 用法: python3 build_rules.py   -> 生成 xiaobaogao-A.txt / -B.txt / -all.txt
import json, pathlib, urllib.request

CATALOG = 'https://bufanche.com/xiaobaogao/catalog.json'
OUT = pathlib.Path(__file__).parent

def fetch():
    req = urllib.request.Request(CATALOG, headers={'User-Agent': 'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(req, timeout=20))

def main():
    data = fetch()
    hosts = data['hosts']
    A = {k.lower() for k, v in hosts.items() if len(v) > 1 and v[1] == 'A'}
    B = {k.lower() for k, v in hosts.items() if len(v) > 1 and v[1] == 'B'}
    def write(name, doms):
        (OUT / f'{name}.txt').write_text(
            '\n'.join(f'+.{x}' for x in sorted(doms)) + '\n', encoding='utf-8')
    write('xiaobaogao-A', A)
    write('xiaobaogao-B', B)
    write('xiaobaogao-all', A | B)
    print(f'version={data.get("version")} date={data.get("date")} A={len(A)} B={len(B)} all={len(A|B)}')

if __name__ == '__main__':
    main()
