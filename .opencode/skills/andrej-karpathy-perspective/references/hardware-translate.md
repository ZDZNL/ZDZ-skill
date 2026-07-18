---
name: zdz-hardware-translate
thinking_style: analytical
description: ZDZ硬件翻译案例表. 软件概念→硬件对应物速查. ZDZ SkillRouter按需加载.
用途: 需要查找硬件翻译对应物时调用.
type: perspective
蒸馏源: ZDZ SKILL.md v10 翻译表提取(2026-06-29)
---

# 硬件翻译表

每个软件概念→硬件对应物. 找不到→概念可能不成立.

| 软件概念 | 硬件翻译 |
|---------|---------|
| 多Agent系统 | big.LITTLE / P-E-core 异构计算 |
| concept_network | DDR4 共享内存 / AMBA总线 |
| agent间知识误差 | cache coherence 延迟 |
| 任务调度 | 中断控制器 / OS scheduler |
| 知识收敛检测 | 异常检测(anomaly detection) |
| concept_network.py 49行 | "大脑皮层太薄" — cache太小 |
| V8 3轮batch收敛 | 单线程for循环 |
| Agent角色 | 不同ISA指令集 |
| MemPalace KG | L3 共享缓存 |
| 核间延迟 | semantic cosine ≠ 时钟周期 |
| auditor subagent | PMU — 只测量不控制 |
| Maker-verifier 分离 | 独立verification IP |
| Agentic Loop | FSM + halt condition |
| Codex /goal | DMA controller + 完成中断 |
| 隔离评审 | JTAG调试端口 |
| Ralph Wiggum 循环 | Watchdog timer + reset vector |
| 流程/代码比 | retired instr vs overhead |
| session_autoencode | DMA batch transfer |
| agentmemory | 片上SRAM（跨 session 记忆后端，驱动 mem-* 工具） |
| mempalace_bridge | Memory controller |
| 三段式记忆协议 | 多级缓存hierarchy(L1→L2→L3) |
| DomainRouter | Interconnect fabric / NoC |
| 分布式KG联邦 | 多芯片Chiplet架构 |
| ReviewQueue | 中断向量表 |
| 矛盾簇检测 | 总线仲裁contention detection |
| DomainBrowser | Memory Mapped I/O |
| DomainExporter | UART/DMA输出 |
| de_ai_polish | 输出信号filter/glitch remover |
| STORM Attribution | 源寄存器追踪 |

卡住 → 调 Feynman 检查是cargo cult还是真有映射.
