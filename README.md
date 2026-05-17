# unified_image_visio

这是一个给 Codex / Claude Code 一类代理使用的 Visio 技能包，目标不是“导出一个能打开的 `.vsdx`”，而是“导出一个后续真的好改的 `.vsdx`”。

这次优化重点放在两个地方：

- 重写技能规则，明确禁止“先出图片，再凑一个假的可编辑 Visio”
- 在渲染器里优先把普通流程线升级成真正的 Visio connector，让后续拖框、改线更顺手

## 适用场景

- 技术架构图
- 流程图
- 系统框图
- 论文模块图
- 任何要求同时交付 `png/svg/vsdx`，并且希望 Visio 里还能继续编辑的图

## 这版和原版的区别

原先常见的问题是：

- 规则说了“要可编辑”，但没有把“哪些线必须是 connector”讲清楚
- 代理容易为了对齐视觉效果，画出很多不利于后续调整的线段
- 文档本身编码和结构也不够稳定，不利于后续复用

现在这版补了：

- 新的 `SKILL.md`，把交付标准和返工条件写清楚
- `scene_to_visio.py` 中的 connector 选择逻辑
- 一个最小回归测试，防止普通流程线再次退回到不易调整的实现

## 连线策略

默认建议：

- `dynamic_connector`
  用于普通框到框的流程线，后续在 Visio 里拖动节点时更容易一起调整
- `arrow_connector`
  用于仍然是箭头，但需要固定路线或明确拐点的情况；如果路线必须固定，请提供 `points`
- `line_segment`
  用于装饰线、总线短线、括号、视觉辅助线等非“真正连接器”

一句话判断：

- 以后要在 Visio 里继续拖着改：优先 `dynamic_connector`
- 现在这条线的具体路径不能乱：`arrow_connector` + `points`
- 这根本不是连接器：`line_segment`

## 依赖

- Windows
- Microsoft Visio 桌面版
- Python 3.10+
- `pywin32`

安装依赖：

```powershell
python -m pip install -r requirements.txt
```

## 快速检查环境

```powershell
python .\scripts\check_visio_env.py
```

## 快速使用

1. 校验 scene

```powershell
python .\scripts\scene_validate.py .\templates\examples\basic_flow.scene.json
```

2. 渲染成 Visio

```powershell
python .\scripts\scene_to_visio.py .\templates\examples\basic_flow.scene.json --output-dir .\exports --basename basic_flow
```

3. 验收

- 逐个选中框、线、文字，确认不是整图贴进去
- 拖动一个主框，确认普通流程线仍然容易调整
- 看导出的 PNG，确认视觉没有跑偏

## 包内关键文件

- `SKILL.md`
- `scripts/scene_to_visio.py`
- `scripts/scene_validate.py`
- `scripts/scene_audit.py`
- `references/scene-schema.md`
- `templates/visio_components.json`

## 安装成技能

把整个 `unified_image_visio` 文件夹放到你的技能目录里即可，例如：

```powershell
Copy-Item -Recurse -Force .\unified_image_visio "$env:USERPROFILE\.codex\skills\unified_image_visio"
```

之后在对话里调用 `unified_image_visio` 这个 skill。
