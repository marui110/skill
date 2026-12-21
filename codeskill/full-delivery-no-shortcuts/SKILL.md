---
name: full-delivery-no-shortcuts
description: >-
  Enforce 100% / 1:1 task completion with no cut corners. Use when the user asks for full parity, 1:1 alignment, complete implementation, or corrects the agent for shortcuts, stubs, placeholders, or “good enough” delivery

---

# Full Delivery · No Shortcuts

## 铁律

用户要求 **完整 / 100% / 1:1 / 对齐参考实现 / 功能完全一致** 时：

```
交付物必须覆盖验收清单每一项；缺一项 = 未完成。
禁止用 stub、占位、桥接凑合、少做半套再写「边界说明」冒充交付。
```

违反字面即违反精神。不得把「偷工减料」包装成 lean / 渐进 / 可选。

## 何时启用（自动）

命中任一即 **本轮按本 skill 执行**（不必等用户再说「按 skill」）：

- 文案含：`1:1`、`一对一`、`完全对齐`、`功能完全`、`完整实现`、`100%`、`照抄/复刻参考页`
- 用户纠正：偷工减料、耍小聪明、半成品、占位糊弄、少做组件
- 对照外部产品/仓库页面做功能对齐（如 stock-panel Dashboard）

未命中「1:1/完整」时，仍可用 `lean-build` / 薄切片；**一旦命中，本 skill 优先于 lean-build / ponytail「故意最简」**。

## 开工前（强制）

1. **拆验收清单**：从参考实现列出必须项（页面壳、每个组件/字段、交互、数据口径、空态/错误态）。
2. **标依赖**：每项写清数据从哪来；缺数据源则 **先补数据/移植装配**，禁止只画空壳。
3. **禁止默认可选项**：参考里有的默认组件/字段，不得自行降为「可不做」；仅用户书面缩小 scope 才可删项。
4. **边界声明 ≠ 减 scope**：硬边界（如 sealed 不准第二真相源）须换 **等价完整方案**（移植 builder、只读桥+全量 UI、或请用户改边界），不得用边界当少做借口。

## 实现中（禁止）

| 禁止 | 说明 |
|------|------|
| Stub / TODO UI | 标题在、数据假或永远 Empty |
| 「先做主路径」假装完成 | 未勾清单却宣称对齐 |
| 少做半套写进 docs 当验收 | 研究笔记不能代替功能 |
| 用外进程/外仓糊弄却声称 1:1 自洽 | 桥接若仅作数据源，**UI 与字段仍须 1:1**；不可少组件 |
| 把拖拽/弹窗一律砍掉不告知 | 若参考默认体验依赖它们，须实现或 **先征得用户同意** 从清单移除 |
| 完成话术 | 「基本上齐了」「视觉接近」 |

## 交付门禁（与 `verification-before-completion` 叠加）

声称完成前必须同时满足：

1. **对照表**：参考项 → 本仓文件/行为，逐项 ✅；有 ❌ 则不得说完成。
2. **证据**：跑项目验证命令 / 打开目标页核对；输出可复查。
3. **明示剩余**：若用户同意缩 scope，列出 **未做项** 与原因；否则继续做完。

## 与其它 skill

| Skill | 关系 |
|-------|------|
| `verification-before-completion` | 证据门；本 skill 管 **范围是否偷减** |
| `lean-build` / `ponytail` | **不**用于 1:1/100% 任务 |
| `incremental-implementation` | 可切片提交，但 **最终切片必须清单清零** |
| `source-driven-development` | 对齐官方/参考时用来读源，不能用来少实现 |

## 检查清单（每轮结束自问）

- [ ] 验收清单是否在实现前写出来了？
- [ ] 参考默认集是否每一项都有对应实现？
- [ ] 是否把「做不到」升级成了「不做」而未经用户确认？
- [ ] 完成声明是否附带对照表 + 验证证据？

## 何时使用（触发与边界全文）

also before claiming any such task is done.
