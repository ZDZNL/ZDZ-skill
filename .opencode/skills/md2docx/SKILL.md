---
name: md2docx
description: |
  Markdown to Word (.docx) conversion skill for Chinese academic/technical documents.
  Use when user asks to generate a Word document, .docx, report, or paper from markdown source.
  Also trigger on requests for Office/Native format, submission-ready formatting, or when PDF output has formatting issues.
  Ensures: sequential endnote numbering, correct full-width/half-width punctuation, proper citation alignment.
  Do NOT use for PPTX, PDF-only, or image output.
---

# md2docx — Markdown 转 Word 技能

> 把 Markdown 源文件转换成格式规范的中文 Word 文档。

## 执行流程

```
输入 .md →
  [1] 运行 document-review 检查源文件 → 修复问题
       ↓
  [2] 调用 scripts/md2docx.py 转换
       ↓
  [3] 验证输出 .docx 的格式正确性
       ↓
  输出审查报告
```

## 格式标准

| 元素 | 字体 | 字号 | 行距 | 对齐 |
|------|------|------|------|------|
| 文章标题 (#) | 黑体 SimHei | 18pt (二号) | 1.5x | 居中 |
| 一级标题 (##) | 黑体 SimHei | 16pt (三号) | 1.5x | 左对齐 |
| 二级标题 (###) | 黑体 SimHei | 14pt (四号) | 1.5x | 左对齐 |
| 正文 | 宋体 SimSun | 12pt (小四) | 1.5x | 两端对齐，首行缩进2字符 |
| 尾注 | 宋体 SimSun | 9pt (小五) | 1.25x | 两端对齐 |
| 表格表头 | 黑体 SimHei | 9pt | - | 左对齐，加灰色底纹 |
| 表格内容 | 宋体 SimSun | 9pt | - | 左对齐 |
| 页边距 | - | 上下2.54cm, 左3.18cm, 右3.18cm | - | - |

## 调用方式

```bash
python scripts/md2docx.py input.md output.docx
```

## 自动化格式检查

转换前自动执行 document-review 检查：

1. **全角半角** — 中文句号句逗冒号必须是全角，英文/数字标点用半角
2. **尾注编号** — 必须从1开始连续递增，无跳跃/重复
3. **引文对齐** — 尾注缩进一致，参考文献格式统一
4. **中英文混排** — 中文与英文/数字间推荐加半角空格
5. **上标一致性** — 正文中的上标编号与尾注列表一一对应

## 常见错误及处理

| 问题 | 处理方式 |
|------|---------|
| 尾注编号跳跃 | 重排为连续 1, 2, 3... |
| 半角逗号在中文中 | 替换为全角逗号 |
| 表格不对齐 | 自动用 Word 表格替换 |
| 字体缺失 | 降级为宋体/黑体 |
