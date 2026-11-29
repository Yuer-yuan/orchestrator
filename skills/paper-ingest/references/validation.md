# 真实样例与验证 · 2026-10-09 至 2026-10-10

## IEEE HTML：实际安装采集扩展后保留图文

2026-10-10，用户已在 Edge 加载本地 Paper Capture 扩展。测试实际工具栏界面，并修正为 1.0.1 后重新加载；使用相同机构访问权限的 [ALTOCUMULUS 正文页](https://ieeexplore.ieee.org/document/9923893)。

产物：[Markdown](../../examples/altocumulus-ieee-extension/paper.md)、[离线 HTML](../../examples/altocumulus-ieee-extension/paper.html)、[报告](../../examples/altocumulus-ieee-extension/report.json)、[完整 capture](../../examples/altocumulus-ieee-extension.capture.json)。

- 实际下载的 capture 为 986,228 字节，HTML 372,428 个 UTF-16 字符；长度匹配，没有工具输出截断。自动补入标题和摘要，保留全部 11 个正文大节。
- 本机转换生成 75,706 个 Markdown 字符、147 处公式源码；20 个采集图片资源中 2 个为公式界面图标，最终保留 18 张本地图片：14 张图、3 张表格原图、1 张算法图。缺失图片为 0，不含远程图片引用。
- 在真实 Edge 中打开离线 HTML，18 张图片全部加载，摘要和 11 节标题完整，正文 CSS 为单栏。人工查看 Table III 图像，4 条指令与描述可读。
- 表格原本是图像，因此这条 HTML 路线保留图片，没有声称生成 CSV；需要结构化表格可用下面已验证的 PDF 路线。References 是独立面板，本次没有采集，报告明确记录。
- 下载会先等待 Edge 的普通“保存”确认。旧版提前报告成功的问题已修正：实际测试中，下载尚为 `.crdownload` 时显示“尚未完成”；点击保存后正式 JSON 才出现。当前尚未配对本机 bridge，不把“采集并在本机转换”工具栏按钮计为已验证。

本次另修正校验器：图注中出现转义方括号（如 `E[Nq]`）时，仍须检查图片路径。原先漏计的 Figure 7 现在正确计入 18 张图片。

## IEEE HTML：从用户 Edge 直接取得全文

来源：[ALTOCUMULUS · IEEE Xplore](https://ieeexplore.ieee.org/document/9923893)。使用用户已打开、已有机构访问权限的 Edge 标签页。PDF stamp 页只有 iframe；用户返回 document 页后可直接采集 HTML 全文。

正文容器是实际 DOM 观察到的 `#article`：366,656 个字符，6 块完整读取；含 11 个大节、32 个二 / 三级标题，文本 67,120 字符。单次大字符串会被工具截断，因此分块检查完整性是必需的。摘要另外从可见桌面摘要区域取得，组合 capture 共 375,232 字符。

产物：[浏览器来源 Markdown](../../examples/altocumulus-ieee-browser/paper.md)、[报告](../../examples/altocumulus-ieee-browser/report.json)、[完整 capture](../../examples/altocumulus-ieee-article.capture.json)。

- 本机 HTML 转换，73,116 个 Markdown 字符；摘要与 Introduction 到 Conclusions / Acknowledgment 完整。
- 147 处 MathJax TeX 源码，包括 2 个展示公式；移除重复渲染字形与“View Source”控件。Markdown 保留 LaTeX，离线 HTML 显示源码。
- 页面中的 14 个 figure、3 个 table 和 1 个 algorithm 均为图像。正文 capture 没有图片字节，全部 18 个省略并记录。尝试本机公开图像获取时，已尝试的前 14 个资源返回 403；未复制 cookie / 令牌，也没有持续重试。
- References 是独立面板，本次没有采集；报告明确记录，不宣称参考文献齐全。

这验证了“浏览器已有全文 → 本机 capture → 本机 Markdown → 核验”的路线，不依赖服务器访问 IEEE。

## IEEE 同一论文：PDF GPU 路线

另以作者公开的 [原始 PDF](https://www.eecg.utoronto.ca/~mcj/papers/2022.altocumulus.micro.pdf) 验证统一入口。这个结果与上面的浏览器来源分开保存，不冒充 IEEE 网页采集。

产物：[PDF 来源 Markdown](../../examples/altocumulus-ieee/paper.md)、[报告](../../examples/altocumulus-ieee/report.json)。

| 项目 | 结果 |
| --- | --- |
| 页数 | 18 |
| GPU | RTX 4090 / cuda:0 |
| Docling 转换 | 59.63 秒 |
| 峰值 CUDA allocated | 1,468 MiB |
| 图片 / 表格 / 公式 | 14 / 3 / 2 |
| Markdown | 90,333 字符 |
| 结构核验 | 通过，14 个本地图片引用，无远程图片 |

服务器作业：`/home/guokc/mypro/gnn-mount-sda1/docling-paper/runs/20261009T153324Z-371b1591/`，输入与产物留在 HDD。模型和运行环境没有复制到 Mac。

三张表的原图与 CSV / HTML 逐表对照：Table I 的合并行、8 个方案与字段映射保留；Table II / III 的 4 条消息 / 指令与描述保留。两条公式 TEX 与原图对照一致。局限是下标、参数名下划线被扁平化（例如 `Q_D`、`reg_addr`）及 Table III 的 `reg- isters` 行尾断词；保留原图供准确引用，未把结构核验称为无损识别。

## arXiv HTML：本机完整图文

来源：[SkVM](https://arxiv.org/html/2604.03088v2)。正文既实际从原 Edge 标签页读取 / 保存过，也验证了本机下载的完整 HTML 与公开图像打包。

产物：[Markdown](../../examples/skvm/paper.md)、[离线 HTML](../../examples/skvm/paper.html)、[报告](../../examples/skvm/report.json)。

- Markdown 71,899 字符；18 个图像资源（4 PNG、12 外部 SVG、2 inline SVG），1 张 5×4 表格，12 处公式，1 个脚注；无缺失图片。
- 实际在 Edge 验证离线 HTML：16 个外部 img 全部加载，原生 table 与 2 个 inline SVG 保留。
- 两处 SVG Case Study 文本分别实际截图复核：XHTML 命名空间正确、字体独立、最后一行可见；原先空白 / 裁切的问题已修正。

## 自动验证

```sh
python3 -m unittest discover -s paper-ingest/tests -p 'test_*.py'
node --test paper-ingest/tests/test_browser_helpers.mjs paper-ingest/tests/test_extension_download.mjs
```

从 `paper-reading` 目录执行。11 项 Python 测试通过：MathML / MathJax、表格跨度与数字、脚注不重复、SVG / foreignObject、离线处理、限制本地文件范围、拒绝残缺 capture、输出不覆盖、PDF 路线参数、含方括号图注的图片核验、bridge 的实际 HTTP 收发与错误响应。

4 项 JavaScript 测试通过：长文章 / Unicode 在工具截断条件下完整分块、拒绝缺块、检测页面变化 / 超大块、区分连接与登录错误并清理失败的新页面。

新增 5 项扩展下载状态测试通过：开始下载仍为待完成、只接受本次下载的完成事件、中断原因与监听器清理、监听注册前已完成的竞态、状态查询失败不能误报已保存。

Browser 持久修复另有 5 项生产方法回归测试与真实旧标签页测试，见 [../../browser-runtime-fix/VALIDATION.md](../../browser-runtime-fix/VALIDATION.md)。

扩展资源做 manifest / JavaScript 语法检查；保存采集文件的真实工具栏流程和浏览器图片采集已验证。bridge 的本机 HTTP 路线有实际往返验证，扩展界面的发送模式尚未配对。
