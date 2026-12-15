---
name: cangjie
description: "内容转化与精炼：将已有文本、音视频、转录稿或论文整理为笔记、会议纪要、产品文档（PRD/BP/TRD）或选型综述报告；编写文字分镜、润色去 AI 味、创建 Excalidraw 图表。仅忠实转录文档或修复 Markdown 格式→lizhu；论文检索、下载、论文综述章节或同行评审→liuxiang；实际生图或生成视频→wudaozi；决策方法→kueiku；飞书文档操作→lark；产品 UI 设计→maliang。"
version: "0.3.6"
source: local-skill
triggers:
  # 模式 1：内容总结（不含工具名——转录/ASR 属实现细节，经 description 路由即可）
  - 总结
  - 内容总结
  - 会议纪要
  - 生成纪要
  - 报告总结
  - 学习笔记
  - 播客总结
  - 视频总结
  - 论文总结
  - 转录稿
  - PRD
  - 产品需求文档
  - 商业计划书
  - 技术需求文档
  - TRD
  - 架构设计
  - 竞品分析报告
  - 市场调研
  - 论文阅读笔记
  - 产品选型综述报告
  - 文献综述报告
  # 模式 2：视频脚本生成
  - 视频脚本
  - 分镜
  - 分镜头
  - 短片脚本
  - video script
  - video prompt
  - text-to-video prompt
  - AI视频脚本
  - 文生视频提示词
  # 模式 3：去 AI 痕迹
  - 去AI痕迹
  - 去AI味
  - 去除AI写作痕迹
  - 去除AI味
  - humanize
  # 模式 4：Excalidraw 图表（带限定词，避免与 wudaozi 的图片视频生成、maliang 的 UI 设计冲突）
  - excalidraw
  - 画图(excalidraw)
  - 流程图(excalidraw)
  - 架构图(excalidraw)
  - 示意图(excalidraw)
  - 图解(excalidraw)
  - 绘图(excalidraw)
  - diagram
  - visualize
requires:
  python: ">=3.8"
  pip: [faster-whisper, qwen-asr, librosa, numpy, torch]
license: MIT
metadata:
  version: "0.3.6"
  author: "Kirky-X"
  repo: "https://github.com/Kirky-X/cangjie"
  tags: "总结, 会议纪要, 论文总结, PRD, BP, TRD"
---

# 内容转化与精炼技能 · 仓颉 (Cangjie)

## 先区分最终交付物

- “把带 DOI 的论文整理成笔记”“基于现有材料做产品选型综述”归本技能。只提炼所给材料；正文已可读时，不重复转换、检索或下载。
- “原样提取 PDF／只修复 Markdown 排版”归 `lizhu`。“撰写论文的文献综述章节／同行评审／找文献”归 `liuxiang`。只说“做个文献综述”或“整理 PDF”且语境不足时，先问交付物，不自选模板、不联网。
- 先转录再总结时仅接收必要的正文或产物路径、页码和识别疑点；先检索再总结时区分题录、摘要和全文，注明覆盖范围。只见摘要就不声称读过全文；不得拿用户材料或凭证自行上传补查。

## 模式选择

| 模式 | 功能 | 触发信号 | 详情 |
| ---- | ---- | -------- | ---- |
| **模式 1：内容总结**（默认） | 将文本/音频/视频/转录稿/论文整理为结构化笔记或产品文档 | 总结 / 会议纪要 / 论文总结 / PRD / BP / TRD | [modes/summarization.md](modes/summarization.md) |
| **模式 2：视频脚本** | 将文章/想法转化为逐镜头分镜脚本，用于文生视频模型 | 视频脚本 / 分镜 / video prompt / text-to-video prompt | [modes/video-script.md](modes/video-script.md) |
| **模式 3：去 AI 痕迹** | 去除文本的 AI 写作痕迹 | 去AI痕迹 / 去AI味 / humanize | [modes/humanization.md](modes/humanization.md) |
| **模式 4：画图** | 创建 `.excalidraw` JSON 可视化图表，用图形论证 | excalidraw / 画图(excalidraw) / 流程图(excalidraw) / 架构图(excalidraw) / diagram / visualize | [modes/diagram.md](modes/diagram.md) |

**模式路由**：扫描上方触发信号。当用户想要*整理/总结*内容为结构化文档时，走模式 1；想*写分镜或文生视频提示词*时，走模式 2，实际生成视频归 `wudaozi`；想*润色/去 AI 味*已有文本时，走模式 3；想*将概念可视化为图表*时，走模式 4。意图不明确时，列出候选模式让用户选择——不要猜测。

**路由完成后，加载对应模式文件获取完整工作流。**

## 共享资源

| 资源 | 路径 |
| ---- | ---- |
| 模板注册表 | `references/registry.yaml` |
| 模板分类体系 | `references/taxonomy.yaml` |
| 模板族定义 | `references/families/*.yaml` |
| 模板选择指南 | `references/guides/template-selection.md` |
| 模板编写指南 | `references/guides/template-authoring.md` |
| 输出骨架 | `references/guides/output-skeletons.md` |
| 详略策略 | `references/guides/detail-policy.md` |
| 示例集 | `references/guides/examples.md` |
| API 文档查询（chub 用法） | `references/guides/api-docs.md` |
| 影视化提示词规范 | `references/guides/video-prompt-guidelines.md` |
| 分镜脚本质量评分层（模式 2 定稿用） | `references/guides/script-quality-rubric.md` |
| AI 味模式清单（模式 3 用） | `references/guides/ai-tells-checklist.md` |
| Excalidraw 调色板 | `references/excalidraw/color-palette.md` |
| Excalidraw 元素模板 | `references/excalidraw/element-templates.md` |
| Excalidraw JSON 结构 | `references/excalidraw/json-schema.md` |

**目录语义**：`templates/` 产物模板 ≡ 官方 assets 语义；`scripts/` 确定性任务；`references/` 按需上下文。

## CLI 工具

```bash
# 一键流水线：视频 → 提取音频 → 转录 → 输出
python3 scripts/cangjie.py pipeline input.mp4 --engine faster-whisper

# 单步执行（音频文件默认保留，--cleanup 显式清理）
python3 scripts/cangjie.py extract-audio input.mp4
python3 scripts/cangjie.py transcribe-diarize input.wav output.txt --num-speakers 3 --language zh
python3 scripts/cangjie.py transcribe-qwen input.wav output.txt
```

| 工具 | 安装方式 | 用途 |
| ---- | -------- | ---- |
| `ffmpeg` | `apt install ffmpeg` | 从视频提取音频 |
| `faster-whisper` | `pip install faster-whisper librosa torch` | ASR 语音转录 |
| `qwen-asr` | `pip install qwen-asr torch` | ASR 替代方案 |
| `chub` | `pip install chub` | 获取最新第三方 API 文档 |

GPU 检查：`python -c "import torch; print('CUDA:', torch.cuda.is_available())"`
