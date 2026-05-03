# Math Paper Reader

一个 Claude Code 项目：把数学/科研类 PDF 转换为结构化 Markdown，并由"资深数学家视角"产出深度解读。

## 一次性安装

```powershell
pip install -r requirements.txt
```

## 目录结构

| 路径 | 用途 |
|---|---|
| `data/inbox/` | **输入**：把待处理的 PDF 放这里 |
| `data/markdown/` | **中间产物**：转换后的 Markdown + 提取的图片 |
| `data/summaries/` | **最终产物**：生成的论文解读 |
| `scripts/pdf_to_md.py` | PDF → Markdown 转换脚本（pymupdf4llm） |
| `.claude/skills/` | Claude Code 调用的两个 skill |

## 典型工作流

1. 把 PDF 拷贝到 `data/inbox/foo.pdf`
2. 在本目录启动：`claude`
3. 对 Claude 说，例如：
   - "把 data/inbox/foo.pdf 转换并总结" → 自动跑两个 skill
   - "只转换 data/inbox/foo.pdf" → 只跑 `pdf-to-markdown`
   - "总结 data/markdown/foo.md" → 只跑 `math-summary`

## 两个 Skill

- **`pdf-to-markdown`** — 调用 `scripts/pdf_to_md.py` 把 PDF 解析为 Markdown，图片提取到同名子目录
- **`math-summary`** — 读取 Markdown，按"主题 / 数学建模 / 推导 / 算法 / 实验 / 未来方向"六段式输出，写入 `data/summaries/`

详细触发条件和模板见 `.claude/skills/<name>/SKILL.md`。

## 关于公式

- **文本型公式**：直接以文本形式落到 Markdown（有时会有空格错乱）
- **图片型公式**：保留为嵌入图片（不做 OCR），存于 `data/markdown/<paper>_images/`
- 重公式论文：可让 Claude 用 vision 直接读 `_images/` 下的关键公式图

## 阅读 summary 推荐用 Typora

`data/summaries/*.summary.md` 中包含大量 LaTeX 公式（行内 `$...$` 与 display `$$...$$` 都有）。**用 Typora 打开**才能正确渲染。

> ⚠️ 终端 / Claude Code 对话框直接看会显示 LaTeX 源码（如 `$y^*(x)$`、`\nabla_y L`）—— 这不是 bug，是终端 Markdown 渲染器不支持 LaTeX。请打开 Typora 阅读 summary 文件以获得最佳体验。

## 后续可扩展

- 第 6 段"未来研究方向"目前留空（`math-summary` skill 中已占位），后续会补充发散思维模板
- 如需更强的公式/版面识别，可把 `pdf_to_md.py` 替换为 `marker-pdf`（需 PyTorch + 模型，~2GB）
