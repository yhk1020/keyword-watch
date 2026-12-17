# keyword_watch

网页关键字监控：盯着指定网页，关键字一出现就写入 `hits.log` 并响铃提示。

## 用法

1. 编辑 `urls.txt`，每行一条：`网址|关键字1,关键字2`（`#` 开头为注释）
2. 运行：`python keyword_watch.py urls.txt 300`（第二个参数是检查间隔秒数，默认 300）

## 示例

```
https://example.com/product|补货,有货
https://example.com/status|maintenance
```

## 特性

- 纯标准库，无需安装依赖（Windows）
- 命中即记录时间戳日志 `hits.log`
- 单页抓取失败不影响其它页面监控

## 适用场景

- 盯商品页等补货 / 降价关键词
- 盯官网公告、服务状态页
- 盯任何公开页面的指定变化

仅建议监控公开页面并遵守目标站点条款。
