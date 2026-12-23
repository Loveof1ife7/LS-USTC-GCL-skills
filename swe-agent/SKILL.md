---
name: swe-agent
description: Design, implement, or review minimalist software engineering agents and workflows in the style of mini-SWE-agent. Use for agent feedback loops, explicit orchestration, role boundaries, and context or artifact handoffs in single-agent and multi-agent systems.
---

# 极简 Agentic System 设计

沿一个真实入口追踪任务，先分清两种决策。**模型选择下一步采取什么动作，编排代码根据节点结果决定接下来运行哪个节点。**

## Agent、Orchestration 与 Role

**Agent = Model + Environment + Loop**。在入口显式装配这三个部分，把 `run(task)` 设计成可组合的执行单元。

- `Model` 根据当前上下文选择动作和参数。模型适配器负责供应商协议、动作解析和观测格式化。
- `Environment` 执行动作，返回观测，管理工作区和文件等外部状态。
- `Loop` 管理会话和生命周期，将动作与观测追加到历史，供下一轮决策使用。程序定义可用动作，检查预算、超时和审批条件，按终止规则退出。

可恢复失败作为观测反馈给模型。预期退出返回结构化状态与产物，意外失败保留诊断信息并向调用方传播。

**Orchestration（编排）** 用普通代码显式定义节点的执行顺序、依赖和流转条件，包括串联、并行、分支与复核。节点可以是普通函数、一次模型调用或一次 Agent 运行。多个 Agent 沿用同样的运行契约，各自管理上下文、局部限额和退出条件。

**Role（角色）** 规定模型负责什么业务判断，用提示词和输出契约说明目标、方法与可选决策。一个 Agent 可以使用多个角色。判断有几个 Agent 时，沿调用链找出各自独立的决策反馈循环和运行状态。

## History → Handoff → Context

- **History（历史）** 按执行顺序完整记录任务、实际动作、观测和退出原因。用同一份记录支撑反馈和轨迹追溯。
- **Handoff（交接）** 从历史中选取、压缩并传递下一次调用需要的状态与证据。交接内容是短期记忆的紧凑表达。大文件可传产物引用，关键结论保留对应的观测或轨迹引用。压缩时保留原始历史。
- **Context（上下文）** 是模型本次实际看到的输入。根据任务、角色指令、运行约束和交接内容组装，按需读取引用的产物。历史较短时可直接使用完整历史。

## 示例 · 补丁修复与复核

修复 Agent 根据测试结果选择读代码、改文件或重跑测试。提交补丁后，编排代码调用 Reviewer。Reviewer 判断是否需要修订，编排代码根据判定和剩余预算决定是否退回。退回时交接补丁、相关测试结果和修改意见。

即使编排反复退回补丁，每次只对给定证据作出判断的 Reviewer 仍是一个角色。若 Reviewer 自己能选择检查动作、根据观测继续调查并独立结束运行，就可以把它作为第二个 Agent 编排。

## 编程风格与验证

- 让入口、查询、执行、回写和退出可顺着调用链读完。选用少量通用动作，用短函数、小协议和稳定的小型数据结构传递信息。场景差异优先放到独立入口或可替换的实现，共享需求稳定后再提炼接口。
- 优先复用项目已有的配置模型与工具。Python 代码用类型注解、内置泛型、`pathlib` 和 `pytest`。在项目需要配置化提示词或新增 CLI 时，可沿用 mini-SWE-agent 的 Jinja 与 Typer 写法。
- 让业务逻辑表明意图，注释解释隐含约束。仅在能提供恢复、转换或诊断的边界处理异常。
- 沿正常入口验证，可注入确定性模型并使用实际执行环境。检查动作产生的观测能否进入下一轮决策、退出状态与产物是否一致。涉及编排时，再检查节点顺序、分支条件和下游实际收到的证据。

需要对照真实实现、阅读扩展示例或核对 mini-SWE-agent 的仓库约定时，打开 [mini-SWE-agent 源码案例](references/mini-swe-agent.md)。
