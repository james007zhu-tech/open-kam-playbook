# Open KAM Playbook

**AI-Native B2B Key Account Management Methodology, Templates & Cross-Platform Agent Skill**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-v1.0.0-brightgreen.svg)](CHANGELOG.md)
[![Sanitize Check](https://github.com/james007zhu-tech/open-kam-playbook/actions/workflows/sanitize.yml/badge.svg)](.github/workflows/sanitize.yml)

[English](#english) | [简体中文](#简体中文)

---

<a name="english"></a>
## English

### Why Open KAM Playbook?

Most B2B sales frameworks were written for human slide decks—not for **AI-Native account teams** where humans and autonomous agents run key accounts together every day.

**Open KAM Playbook** distills battle-tested B2B industrial Key Account Management practices into a structured, Markdown/YAML-first operating system that works both as a **human team playbook** and as a **drop-in Agent Skill** for **Grok Bot, Claude Code, Codex, and Gemini**.

### Architecture: 6 Core Modules

| # | Module | Core Mechanism | Files |
|---|---|---|---|
| **1** | **5-Stage Cashflow Loop** | Profit with cashflow, wallet share over paper frameworks, 7-day stall threshold, Ball-in-Court ownership | `playbook/01-cashflow-loop.md` |
| **2** | **Structured Account Planning** | Markdown/YAML Blue, Green & Gold Sheets, Dual-Chain Power Map (Deal + Cash), MEM/SPIN, LAMP 3→4 upgrade | `playbook/02-account-planning.md`, `templates/` |
| **3** | **Pricing, RFQ & Split-Package** | 3-tier pricing hierarchy, configurable margin & repair-to-new floors, A/B/C split-package quoting | `playbook/03-pricing-and-rfq.md` |
| **4** | **Red-Flag Defense & Bidding** | 6 churn red flags, 3 battlefield types (Core / Contested / Hollow), pre-tender anti-low-price & multi-role bids | `playbook/04-red-flags-and-bidding.md` |
| **5** | **PO-to-Cash Hard Closure** | 24h PO chain, 5-point invoice-readiness check, signed-doc standard, T-10d 4-in-1 month/year-end clearance | `playbook/05-po-to-cash.md` |
| **6** | **AI-Native Protocol & RSI** | 2h patrols, end-to-end prep, **"No-Result, No-Disturb"** silence rule, Four-Eyes principle, Recursive Self-Improvement | `playbook/06-ai-agent-protocol.md`, `playbook/07-rsi-evolution.md` |

### Repository Layout

```text
open-kam-playbook/
├── SKILL.md                          # Portable Agent Skill (Grok Bot / Claude Code / Codex / Gemini)
├── README.md                         # Bilingual documentation (EN / ZH)
├── LICENSE                           # MIT License
├── CHANGELOG.md                      # Release history
├── playbook/
│   ├── 01-cashflow-loop.md           # Mission, share targets, 7-day stall rule
│   ├── 02-account-planning.md        # Blue/Green/Gold Sheets, Dual-Chain Power Map, LAMP 3→4
│   ├── 03-pricing-and-rfq.md         # 3-tier pricing, A/B/C split-package, margin gates
│   ├── 04-red-flags-and-bidding.md   # 6 churn red flags, 3 battlefields, multi-role bidding
│   ├── 05-po-to-cash.md              # 24h PO chain, invoice readiness, AR clock, T-10d clearance
│   ├── 06-ai-agent-protocol.md       # Patrols, No-Result No-Disturb, Human-in-the-Loop, Four-Eyes
│   └── 07-rsi-evolution.md           # Recursive Self-Improvement (RSI) governance loop
├── templates/
│   ├── blue-sheet.yaml               # Opportunity tracker with Ball-in-Court & expiry fallback
│   ├── green-sheet.md                # Single-visit 1-commitment call plan + aging clocks
│   ├── gold-sheet.yaml               # Account portfolio, renewal triggers & payment calendar
│   ├── power-map.yaml                # Dual-chain Deal + Cash power map & MEM profiles
│   └── pre-submit-checklist.md       # 10-point release gate before sending any external artifact
├── examples/
│   └── acme-industrial-mro.md        # Fictional B2B industrial service end-to-end walkthrough
└── scripts/
    ├── install.sh                    # Cross-platform installer (Claude Code / Codex / Gemini)
    └── sanitize_check.py             # Leak & PII scanner (with optional org-specific blocklist)
```

### Quickstart & Installation

#### Option A: One-Command Install (Claude Code, Codex, Gemini)

```bash
git clone https://github.com/james007zhu-tech/open-kam-playbook.git
cd open-kam-playbook
bash scripts/install.sh
```

Install to specific platforms only:

```bash
bash scripts/install.sh --claude     # ~/.claude/skills/open-kam-playbook
bash scripts/install.sh --codex      # ~/.agents/skills/open-kam-playbook
bash scripts/install.sh --gemini     # ~/.gemini/skills/open-kam-playbook
```

#### Option B: Grok Bot

Copy this repository (or symlink `SKILL.md` + `playbook/` + `templates/`) into your Grok Bot skills directory as `open-kam-playbook/`.

#### Run the Sanitization Check

```bash
python3 scripts/sanitize_check.py
# Optional: check against your organization's private customer/staff blocklist
python3 scripts/sanitize_check.py --blocklist /path/to/private-terms.txt
```

---

<a name="简体中文"></a>
## 简体中文

### 为什么需要 Open KAM Playbook？

传统 B2B 大客户方法论大多停留在培训 PPT 里，很难直接落地到**碳基员工与 AI Agent 协同作战**的日常一线。

**Open KAM Playbook** 将经过一线实战打磨的 B2B 工业大客户经营体系，抽象为结构化的 Markdown/YAML 方法论与跨平台 **Agent Skill**，开箱支持 **Grok Bot、Claude Code、Codex 与 Gemini**。

### 六大核心模块

1. **五步现金流闭环（谋 → 攻 → 交 → 收 → 复）**：以「有现金流的利润」和「客户份额（而非纸面框架协议）」为目标，确立「任一环停超 7 天即为久」与「球在谁手（Ball-in-Court）」归责机制。
2. **结构化三表一图（Blue / Green / Gold Sheet + 双链权力地图 + MEM）**：将传统销售工具转化为 AI Agent 原生可读写的 YAML/Markdown 模板，并内置 **LAMP 3→4 级升维打法**（交付顺手问三数 → 第 2 次复修触发停机账 → 攒够 3 组实数约 EB）。
3. **三级取价与复杂单拆包策略**：标准价目表 → 客户历史价 → 供应商询成本；所有毛利底线与维修/新机比上限均参数化配置（`MIN_MARGIN_THRESHOLD` / `REPAIR_TO_NEW_RATIO_CAP`）；大单采用 A/B/C 拆包报价。
4. **红旗预警与多角色投标博弈**：盯死 6 类流失红旗信号，按「实处 / 拉锯区 / 虚处」三类战场分配火力；招前占住数据高地、用「实测达标 + 数字化留痕」替代排他品牌；标书兼顾 TB/EB/PB 三视角，**去免费化、拔高价值、留澄清筹码**，严格物理隔离内部底牌与对外文件。
5. **PO 到回款硬闭环与关账清零**：PO 24 小时建链、开票就绪五项检查、签章件书面口径、提前 14 天催款时钟、月末/年底 T-10 天四合一清零表，以及对口人换人时的「一页年度设备交接单」。
6. **AI-Native 自治协议与 RSI 进化闭环**：工作日定时巡检 → 一条龙推进到待批 → **「无结果免打扰」静默铁律** → 大小事 Human-in-the-Loop 决策边界 → 对外文档四眼原则 → 把每次复盘与纠正自动固化为 Checklist 的 RSI 进化机制。

### 快速安装

```bash
git clone https://github.com/james007zhu-tech/open-kam-playbook.git
cd open-kam-playbook
bash scripts/install.sh
```

安装脚本会自动将 `SKILL.md`、`playbook/` 与 `templates/` 同步到：
- **Claude Code**: `~/.claude/skills/open-kam-playbook`
- **Codex**: `~/.agents/skills/open-kam-playbook`
- **Gemini**: `~/.gemini/skills/open-kam-playbook`

### 开源脱敏红线

本仓库严格执行 100% 去敏规范，不含任何真实客户、供应商、人员、价格、银行/税号或内部系统代号。每次提交均可通过 `python3 scripts/sanitize_check.py` 及 GitHub Actions 自动校验。

### License

[MIT](LICENSE) © 2026 Contributors.
