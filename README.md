# Industrial Assets

[Industrial Skills](https://github.com/xiaolengWangWang/xiaoleng-industrial-skills) 的工业图片、设备素材和历史归档。可以在 GitHub 按原文件名浏览、预览和下载。

- [背景图](assets/backgrounds) · [设备图](assets/devices) · [人物立绘](assets/characters) · [待复核图片](assets/quarantine)
- [历史版本原图与原始 ZIP](history)

当前有 62 张独立设备图（对应 65 个设备 ID）、12 张人物立绘和 4 张背景图。设备图均为 1024×1024 透明 PNG。旧版图片可在[历史目录](history/v10.5.2/xiaoleng-industrial-assets/)查阅。

![工业背景原图](assets/backgrounds/cover_bg_industrial_16x9.jpg)

相同字节的图片保留一份。[原始路径清单](manifest.json) 记录各版本曾使用的文件名与 SHA-256，[存储位置清单](locations.json) 将 SHA-256 对应到实际文件。图片尺寸、编码和画质均保留。点击图片可打开原件，或从 GitHub 的 **Code → Download ZIP** 下载整仓。

脚本仓库通过 `python -m runtime.asset_store` 按固定提交恢复全部原始路径，含历史版本和别名。发布新素材时，先验证素材提交，再同步脚本仓库的提交引用与两份清单。

容量按 Git 跟踪文件的展开字节数计算。80 MB 预警，90 MB 检查重复内容，达到 99 MB 时检查失败。版权范围见 [LICENSE](LICENSE)。
