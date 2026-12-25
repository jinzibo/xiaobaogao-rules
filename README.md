# xiaobaogao 屏蔽规则集（mihomo / Clash Meta）

从 [bufanche/xiaobaogao](https://github.com/bufanche/xiaobaogao) 官方 `catalog.json` 转换而来，拦截安卓预装组件的上报/统计/广告域名。

## 文件

| 文件 | 分级 | 说明 |
|---|---|---|
| `xiaobaogao-A.txt` | A 级 | 一般不影响使用（统计/日志/广告类），建议拦截 |
| `xiaobaogao-B.txt` | B 级 | 可能影响推送、云服务、输入法云联想等，按需 |
| `xiaobaogao-all.txt` | A+B | 全量 |

格式：mihomo `rule-providers` 的 `behavior: domain` / `format: text`，每行 `+.域名`。

## 更新

```bash
python3 build_rules.py   # 拉取最新 catalog.json 重新生成
git add -A && git commit -m "update rules" && git push
```

## 软路由引用（jsDelivr CDN，备选 gh-proxy）

```yaml
rule-providers:
  xiaobaogao-A:
    type: http
    behavior: domain
    format: text
    interval: 86400
    url: "https://cdn.jsdelivr.net/gh/jinzibo/xiaobaogao-rules@main/xiaobaogao-A.txt"
  xiaobaogao-B:
    type: http
    behavior: domain
    format: text
    interval: 86400
    url: "https://cdn.jsdelivr.net/gh/jinzibo/xiaobaogao-rules@main/xiaobaogao-B.txt"

rules:
  - RULE-SET,xiaobaogao-A,广告拦截
  - RULE-SET,xiaobaogao-B,广告拦截
```

jsDelivr 不通时可换中转：
- `https://gh-proxy.com/raw.githubusercontent.com/jinzibo/xiaobaogao-rules/main/xiaobaogao-A.txt`
- `https://fastly.jsdelivr.net/gh/jinzibo/xiaobaogao-rules@main/xiaobaogao-A.txt`

> 项目官方名单是带 Ed25519 签名的结构化 JSON，mihomo 不能直接读取，必须经 `build_rules.py` 转成纯域名列表。
