# 环境与依赖

本机 HTML 路线使用 Python 标准库（建议 Python 3.10+），不安装 Docling、不下载模型。浏览器采集使用现有 Browser skill 与工具自带 Node；可选采集扩展没有 npm / Python 第三方依赖。仅实际生成的阅读结果、采集文件和小工具源码在 Mac。

PDF 路线复用同工程的 `../docling-converter/remote_convert.py`，本机依赖 Python、SSH 和 scp，SSH alias 为 `vlm-server`。把本 skill 单独复制到另一个工程时，要同时带上该相邻目录或调整调用位置。

服务器固定工作区在 HDD：

```text
/home/guokc/mypro/gnn-mount-sda1/docling-paper
  .venv/       Python 与 GPU 推理环境
  models/      Docling / RapidOCR 权重
  runs/        每次输入 PDF、转换产物、临时文件
  tools/       环境与转换入口
```

已部署 Docling 2.135.0、docling-core 2.101.1、PyTorch 2.6.0+cu124、Transformers 5.19.0；RapidOCR 固定 3.9.2，OCR 为 CPU ONNX Runtime，版面、表格、公式使用 `cuda:0`（RTX 4090）。依赖锁文件、安装和缓存设置见 [../../docling-converter/README.md](../../docling-converter/README.md) 与 `requirements.lock.txt`。

预下载模型约 1.2 GB，服务器环境与缓存去重后约 7.1 GiB；均在 `/dev/sda1` HDD。转换默认离线，不自动补下载模型。本机取回 Markdown / HTML / 图表不取回权重。模型缺失时先检查服务器目录；只有明确需要维护环境时才执行服务器预下载，不在 Mac 安装完整 Docling。

浏览器 / Node 的自动代理与更新维护是独立本机修复，见 [../../browser-runtime-fix/README.md](../../browser-runtime-fix/README.md)。它读取 macOS 代理并启用 Node 环境代理，保留共享 Codex daemon；不要求 `--no-daemon`。
