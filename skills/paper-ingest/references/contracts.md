# 可组合的接口

这些命令从 `paper-ingest/` 执行，或使用脚本的绝对路径。成功退出 0，stdout 为一条 JSON；失败退出 1，stderr 为错误。PDF 子进程进度也在 stderr。写入新文件 / 新输出目录，重复执行须选新目标，不覆盖已有阅读成果。

| 阶段 | 命令 | 结果 |
| --- | --- | --- |
| 公开源下载 | `python3 scripts/fetch_source.py URL --output source.pdf` | 文件、`.source.json`、类型与 URL 元信息 |
| 本地 HTML 打包 | `python3 scripts/capture_html.py source.html --output source.capture.json --base-url URL` | 可重用 capture；默认不访问网络 |
| 补充可用图片 | `python3 scripts/enrich_capture.py source.capture.json --output enriched.capture.json --fetch-images` | 在 Mac 获取公开图片；403 等记录后跳过 |
| HTML 转换 | `python3 scripts/html_to_md.py source.capture.json --output new-reading` | 本地 Markdown / HTML / 图像 / 表格 / 报告 |
| PDF 转换 | `python3 ../docling-converter/remote_convert.py source.pdf --output new-reading` | 在服务器 GPU 转换并取回产物；此底层工具 stdout 是人类进度 |
| 结果核验 | `python3 scripts/verify_bundle.py new-reading` | 非空正文与本地图片引用核验；不测识别准确率 |
| 组合入口 | `python3 scripts/paper_ingest.py SOURCE --output new-reading` | 按格式组合上述阶段、核验、保存 `ingest.json` |

统一入口的 `SOURCE` 可为本地 PDF、HTML、capture JSON 或公开 HTTP(S) URL；`--kind auto/pdf/html/capture` 可确认输入类型。`--host`、`--server-root`、`--device`、`--ocr` 配置 PDF；`--skip-images` 只跳过公开 URL HTML 的图片下载，已经采集的图片仍保留。局部页或公式关闭可调用底层 PDF 工具的 `--pages 3:5` / `--no-formulas`。

## capture JSON v1

```json
{
  "format": "paper-ingest-capture-v1",
  "url": "https://example.org/paper",
  "baseUrl": "https://example.org/paper",
  "title": "Article title",
  "capturedAt": "2026-10-09T00:00:00Z",
  "html": "<article>...</article>",
  "assets": [{"url": "figure.svg", "dataUrl": "data:image/svg+xml;base64,..."}],
  "warnings": []
}
```

`url` 是来源，`baseUrl` 用于解析相对链接。`assets[].url` 匹配 HTML 图像 URL，字节使用 image data URL；不保存 cookie、浏览器资料或登录令牌。DOM 分块采集还含 `htmlCharacters`（JavaScript UTF-16 code unit 数）、`selector`、`headings` 和 `textCharacters`。HTML 转换核验长度并拒绝尾部的 `[Truncated]`。

转换仅使用已提供 / 本地的图片，不访问网络。外部图片要在采集阶段取得。`enrich_capture` 默认也不访问网络，只有 `--fetch-images` 才下载；已有 capture 资产会复用。保存的普通 HTML 可读取同目录内的图片，不能用 `../` 越过其目录。

## 产物

共同入口：`paper.md`、单栏 `paper.html`、`report.json`，组合入口另含 `ingest.json`。

HTML：`source.html` 原始采集内容；`assets/` 去重图像，保留 SVG 矢量；原生 table 导出 CSV / HTML。跨行跨列在 Markdown 中使用 HTML table，CSV 的跨度覆盖位置留空。缺失图片不生成占位符。

PDF：`document.json`、`assets.json`、`images/*.png`、`tables/*.csv/*.html/*.cells.json/*.png`、`formulas/*.tex/*.png`。表格原图、单元格跨度和公式原图供复核；PDF CSV 展开合并单元格，与原生 HTML CSV 的留空约定不同。

HTML 的原生 MathML 保留，TeX annotation / `alttext` 写成 `$...$` 或 `$$...$$`。MathJax v2 的 inert `math/tex` 源码恢复到 Markdown，并去掉重复渲染字形与“View Source”按钮；离线 HTML 不依赖外部数学渲染器，显示 TeX 源码。

## Python 函数

`fetch_source.fetch_source(url, output)`、`capture_html.collect_html(...)` / `save_capture(...)`、`enrich_capture.enrich_capture(...)`、`html_to_md.convert_html(...)`、`verify_bundle.verify_bundle(path)`、`paper_ingest.ingest(source, output)`。CLI 是各函数的薄包装，便于逐步复用。

网络采集有大小与时间预算：源文件最多 64 MiB；连接 / 读超时默认 15 秒，总下载预算 45 秒，单次阻塞读可能再占用一个读超时。图像最多 200 个、每个 16 MiB、合计 32 MiB，4 个 worker，整体采集预算 30 秒加正在进行的一次读超时。HTML / capture / 输出目录均有独立大小检查。GPU 转换不套用短网络预算，SSH 连接超时为 15 秒；失败作业保留在 HDD。
