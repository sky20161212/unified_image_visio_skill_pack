# unified_image_visio Skill 使用说明

这是一个可复制到其他项目中的通用 skill，用于生成“图片和 Visio 可编辑文件样式一致”的技术架构图。

## 你拿到的文件

```text
unified_image_visio_skill_pack/
├── unified_image_visio/
│   └── SKILL.md
├── examples/
│   └── example_prompt.md
├── templates/
│   ├── unified_master_schema_example.json
│   └── delivery_checklist.md
└── README_使用说明.md
```

## 最推荐的使用方式

在任何 AI 绘图 / 文档 / 代码生成环境中，先上传或粘贴：

```text
unified_image_visio/SKILL.md
```

然后在你的任务前加一句：

```text
请严格按照 unified_image_visio skill 执行：先建立统一母版，再从同一母版导出 PNG、SVG、VSDX、draw.io，确保图片与 Visio 可编辑文件样式一致。
```

## 适合哪些任务

适合：

- 论文架构图
- PPT 系统图
- Visio 可编辑流程图
- draw.io 架构图
- 算法管线图
- 硬件系统框图
- 数据流 / 供电流图
- 工程系统总览图

不适合：

- 只要一张艺术风格图片的任务
- 不需要可编辑文件的纯插画任务
- 不需要坐标一致性的普通草图

## 标准调用模板

```text
请使用 unified_image_visio skill。

目标：生成一张技术架构图，并同时交付 PNG、SVG、VSDX、draw.io。

硬性要求：
1. 不要分别生成图片和 Visio。
2. 必须先建立统一矢量母版。
3. PNG、SVG、VSDX、draw.io 必须由同一个母版导出。
4. 图片和 VSDX 导出图的布局、颜色、线宽、圆角、字体层级、箭头和标签位置必须一致。
5. VSDX 中所有模块、文字、箭头、图例必须可编辑。
6. 禁止把整张图片贴进 VSDX 冒充可编辑文件。
7. 必须提供 VSDX 导出检查图。

请先输出母版对象表和排版方案，再生成文件。
```

## 给设计师或工程师使用

如果你把这个 skill 交给设计师或工程师，可以这样说：

```text
请不要用“截图 + 临摹”的方式做 Visio。
请先做一个矢量母版，母版中每个对象都有明确坐标、尺寸、颜色和文字样式。
最终 PNG、SVG、VSDX、draw.io 都从这个母版导出。
交付时附上 VSDX 导出检查图，证明图片和可编辑文件一致。
```

## 给 AI Agent 使用

如果 AI Agent 支持文件读写，可以要求它按这个流程：

1. 读取 `SKILL.md`
2. 建立 `master.json`
3. 根据 `master.json` 生成 SVG
4. 从 SVG 导出 PNG
5. 根据同一坐标生成 VSDX 或 draw.io
6. 从 VSDX / draw.io 导出检查 PNG
7. 对比检查图和母版 PNG
8. 打包交付

## 交付文件建议结构

```text
outputs/
├── paper/
│   ├── architecture_paper.png
│   ├── architecture_paper.svg
│   ├── architecture_paper_editable.vsdx
│   └── architecture_paper_editable.drawio
├── ppt/
│   ├── architecture_ppt.png
│   ├── architecture_ppt.svg
│   ├── architecture_ppt_editable.vsdx
│   └── architecture_ppt_editable.drawio
├── export_check/
│   ├── paper_vsdx_export_check.png
│   └── ppt_vsdx_export_check.png
└── README_生成说明与一致性自检.md
```

## 一句话记忆

> 图片和 Visio 必须同源，不许各画各的。
