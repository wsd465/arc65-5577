# ARC 65 · 双口快充充电器

BB-0423 / 2730  ·  Blender 4.5.3 LTS  ·  Cycles  ·  1920 × 1080  ·  24 fps

[60 秒成片](https://github.com/wsd465/arc65-5577/releases/download/v1.0/Arc65_60s_1080p24.mp4)　·　[720p 审片](https://github.com/wsd465/arc65-5577/releases/download/v1.0/Arc65_60s_review.mp4)　·　[首镜 10 秒](./Arc65_SH010_10s.mp4)　·　[全部下载文件](https://github.com/wsd465/arc65-5577/releases/tag/v1.0)

![六个镜头的首、中、尾帧](./Arc65_Contact.jpg)

## 恢复完整工程

从本仓库的 **Code → Download ZIP** 下载索引与恢复工具，解压后在 restore.py 所在文件夹运行以下命令。使用 Python 3.11 或更高版本，只用标准库。

```text
python restore.py ./Arc65
```

程序从 GitHub Release 下载约 9.17 GB 数据，校验各分卷的 SHA-256，合并 19 份 ZIP，再把它们还原到 Arc65/BB-0423。建议预留 32 GB 空间，包含下载缓存、归档与实际工程。网络中断后可重复运行。恢复完成并核验后，可移走 Arc65/downloads 缓存。

如已自行下载全部 .zip.001、.002 等分卷并放入同一目录，可运行 `python restore.py ./Arc65 --parts-dir ./parts`。单独复核文件可运行 `python restore.py --check ./Arc65/BB-0423`。仓库源码压缩包仅含预览、说明、校验清单与恢复工具，完整媒体位于 Release。

## 打开工程

01_project 中有六个可编辑场景。05_edit/Arc65_60s.blend 链接六份场景，05_edit/Arc65_PNG_Master.blend 读取交付的 1,440 帧 RGB 16 位 PNG。两个剪辑工程均配有音乐和音效分轨。请保留还原后的目录结构。

[操作说明](./delivery_notes.md) · [分镜表](./shotlist.csv) · [工程清单](./manifest.json) · [媒体检测](./media.json) · [权属说明](./rights_and_licenses.md) · [分卷校验](./Release.sha256)

成片 SHA-256 为 `8669430c9c7916c20d9bff9dfad59a02b2390b055699fe6db843febd2224313a`。恢复索引 SHA-256 为 `cb4f2936114275d49a4bfff69d5024afe600476d36a3e76054f874d3f3cfff5e`。
