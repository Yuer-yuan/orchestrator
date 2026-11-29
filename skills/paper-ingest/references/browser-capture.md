# 浏览器采集

先执行 Browser skill 的初始化和浏览器选择，读取所选浏览器完整文档；已有绑定直接复用。以下函数接受该绑定，不自行启动或选择浏览器。

## 一次调用做一件事

```js
var paperOps = await import('/path/to/orchestrator/skills/paper-ingest/scripts/browser_capture.mjs');
var paperChunks = await import('/path/to/orchestrator/skills/paper-ingest/scripts/article_chunks.mjs');
```

| 函数 | 输入 → 输出 |
| --- | --- |
| `findPaperTabs(browser, url)` | 来源 URL → 当前打开且 URL 相同的标签页对象 |
| `claimPaperTab(browser, observedTab)` | 新鲜的标签页对象 → 当前会话的 tab |
| `inspectArticle(tab, {selector})` | 已确认的正文容器 → 长度、URL、标题、章节 |
| `readArticleChunk(tab, metadata, offset, length)` | 元信息与字符偏移 → `{offset, html}`，最多 65,536 字符 |
| `assembleCapture(metadata, chunks)` | 有序且齐全的块 → capture；缺块或长度错误立即失败 |
| `saveCapture(capture, output)` | capture → 新文件与 JSON 收据 |
| `readArticle(tab, {selector})` | 上述读取步骤的组合函数，适合内容较小的页面 |
| `isConnectionFailure(error)` | 错误 → 是否是已知 CDP 连接故障 |
| `openPaperCopy(browser, url)` | 已观察到的 HTTP(S) URL → 同浏览器新 tab；仅用于权限允许的只读恢复 |

分别调用，例如每一行一个工具调用：

```js
var meta = await paperChunks.inspectArticle(tab, {selector:'#article'});
var chunks = [];
chunks.push(await paperChunks.readArticleChunk(tab, meta, 0));
chunks.push(await paperChunks.readArticleChunk(tab, meta, 65536));
// 按 meta.htmlCharacters 继续；每次只输出偏移与长度。
var capture = paperChunks.assembleCapture(meta, chunks);
await paperOps.saveCapture(capture, '/path/to/new.capture.json');
```

`#article` 是此次 IEEE DOM 观察到的正文容器；其他站点先检查 DOM，再选容器。默认按 `article` → `#article` → `main` 读取。内容变化 / URL 改变会拒绝混合采集。单块页面读取超时 5 秒，正文最多 2 MiB；更大的来源可保存 HTML 后离线处理。

不要在工具输出中展开整篇 HTML。IEEE 此次原始正文有 366,656 个字符；单次返回会在 200,000 字符附近截断，6 块才完整。摘要是单独的 DOM 区域，可以追加为 `<section><h2>Abstract</h2>...</section>`；合并后更新 `htmlCharacters`。独立 References 面板没采集就记录，不能称参考文献齐全。

浏览器函数只采正文，`assets:[]` 不表示图片已下载。公开图可用本机 `enrich_capture.py --fetch-images`；403 后停止重试。需要浏览器现有权限的图片可用下面的可选扩展采集。图片未取得时，HTML 转换会省略它并记录；不需要因此转到服务器获取网站内容。

## 可选 Edge / Chrome 扩展

目录：`assets/edge-capture/`，Manifest V3。2026-10-10 已在当前 Edge 加载 **1.0.1**，完成工具栏“保存采集文件”→普通下载确认→统一入口转换→离线预览的真实测试。扩展 ID：`mcfpjfjapdmpoeeanccaeoimjbedmogd`。本机 bridge 的工具栏发送模式尚未配对，不把它计为已验证。

一次性操作：在 Edge 的扩展管理页打开开发人员模式，选择“加载解压缩的扩展”，选该目录；固定工具栏按钮。打开已能读全文的页面，点击“保存采集文件”，下载目录下得到 `paper-captures/*.capture.json`，再执行统一入口。默认自动选正文；必要时在设置填从页面观察到的 CSS 选择器。

已加载的解压缩扩展会保留在浏览器中，正常重启不用重新加载；保留这个源码目录即可。修改代码后，在扩展管理页点击该扩展的“重新加载”。源码在 `paper-reading` 中，不随 Codex 插件缓存更新覆盖。

下载 API 返回 ID 仅表示开始下载。扩展只观察自己这次下载的完成 / 中断事件；8 秒内没有完成会显示“下载尚未完成”，不会误报成功。当前 Edge 会询问“要对 capture.json 执行什么操作？”；在下载菜单点击普通的“保存”后才得到正式 JSON。此流程不修改全局下载偏好，也不处理浏览器安全警告。若关闭了采集面板，以 Edge 下载菜单的完成状态为准。

IEEE 自动模式会合并 `main h1`、桌面摘要与 `#article`，保留公式源码并记录 HTML 长度；独立 References 面板仍未采集，会在报告中说明。手工填写正文选择器时，按指定容器采集。真实 IEEE 结果见 [validation.md](validation.md)：20 个采集图片资源中，2 个公式界面图标被转换器移除，保留 14 张图、3 张表格原图和 1 张算法图。

权限仅 `activeTab`、`scripting`、`downloads`、`storage` 及 `http://127.0.0.1/*`。点击时访问当前页面，不常驻后台、不请求所有网站或 cookie / history 权限。来源与约束依据：[activeTab](https://developer.chrome.com/docs/extensions/develop/concepts/activeTab)、[scripting](https://developer.chrome.com/docs/extensions/reference/api/scripting)、[downloads](https://developer.chrome.com/docs/extensions/reference/api/downloads)。

正文与图片分别执行。图片先读取可访问的同源 SVG / 图像，再尝试已加载且画布未污染的跨源图片；受到跨源或登录限制的图像记录后省略。不导出 cookie。图片采集最多 200 个、4 个 worker、约 30 秒，每图 16 MiB / 总量 40 MiB，capture JSON 不超过 64 MiB。PDF 查看器请保存 PDF，再走 PDF 路线。

本机 UI 排查时，本次观察到 Edge 主程序和 Updater 中的副本共享 `com.microsoft.edgemac`，导致 Computer Use 按 bundle ID 查找时不唯一。使用已确认的主程序路径 `/Applications/Microsoft Edge.app` 可以读取工具栏和扩展管理界面。论文 DOM 仍使用 Browser skill 的 Edge 绑定读取，不以界面工具替代正文采集。

## 点击后自动完成本机转换

可选 bridge 只监听 `127.0.0.1`，只接受已配对的 capture JSON。

```sh
python3 scripts/bridge.py --output-root /path/to/paper-imports
```

启动收据给出 `.state/bridge-pairing.json` 路径。把其中的 `token` 填入扩展设置的“本机连接码”；然后“采集并在本机转换”会自动生成新的作业目录、执行 HTML 转换与校验，显示 `paper.md` 路径。连接码只在本机文件与扩展自己的设置里；不要把它放进论文 URL、终端截图或共享文档。重启 bridge 会生成新连接码，需要重新配对。

该 bridge 不是 Codex daemon，也不是 Edge 的 ChatGPT 扩展后台进程。它无需 GPU，不上传服务器；关闭终端或 Ctrl+C 即停止。未安装本扩展时仍可使用上面的 Browser 小函数，或保存普通 HTML 后调用本地脚本。
