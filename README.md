# Industrial Assets

这里保存 [Industrial Skills](https://github.com/xiaolengWangWang/xiaoleng-industrial-skills) 的现行原图以及历代归档中的图片和 ZIP。每个文件按原始字节计算 SHA-256，`blobs/<sha256>` 仅保存一份，`manifest.json` 记录各个原始路径。图片尺寸、编码和画质均保留。

脚本仓库固定引用本仓库的提交，并提供 `python -m runtime.asset_store` 来校验和还原素材。在线更新素材时，应先发布并验证素材提交，再同步脚本仓库中的提交引用和路径清单。已有版本可按提交恢复。

CI 按 Git 跟踪文件的展开字节数计算容量。80 MB 预警，90 MB 开始检查重复内容，达到 99 MB 时检查失败。版权范围见 [LICENSE](LICENSE)。
