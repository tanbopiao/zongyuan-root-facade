# ZONGYUAN-ROOT · Ω-Brain

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**An open AI operating kernel with a constitution — DID identity, an append-only truth ledger, A2A federation, and MCP/Skill capability.**

`Stage: early` · `Review: human adjudicator` · `Specs: public` · `License: MIT (code) / CC BY 4.0 (docs)`

![ZONGYUAN-ROOT — every agent needs a constitution](assets/banner-constitution.jpg)

---


## Agent 一键接入

给智能体/Agent 用的最短路径：

```bash
# 1. 安装
git clone https://github.com/tanbopiao/zongyuan-root-facade.git && cd zongyuan-root-facade

# 3. 验证（从源码克隆本仓后）
# 见 README 快速开始
```

完整自装手册（环境确认 → 安装 → 接入方式 → 验证 → 常见问题）见 **[docs/agent-setup.md](docs/agent-setup.md)**。
## What this is

ZONGYUAN-ROOT (internally *Ω-Brain*, product name 火斗云智AIOS) is an operating kernel for agents that must be **accountable**, not merely capable. It is built around four mechanisms, and the specifications for all four are published:

| Mechanism | What it means in practice |
|---|---|
| **Identity — DID** | Every node registers once and receives a DID plus a signed attestation. Downstream actions carry that identity instead of a shared, rotatable API key. |
| **Memory — append-only ledger** | Truth entries are hash-chained into a Merkle-DAG. Contradictions are recorded as conflicts; nothing is silently overwritten. Snapshots are restorable and history is auditable. |
| **Coordination — A2A federation** | Nodes dispatch work to each other with explicit contracts, capability negotiation and receipts. A federation behaves like an organisation, not a swarm. |
| **Capability — MCP / Skill** | What a node can do is packaged as MCP servers and Skill plugins with declared tools, permissions and failure modes — readable before it is trusted. |

This repository is the **public face** of that kernel: specifications, architecture notes, entry points, and one small thing you can actually run.

## Minimal runnable piece

`sdk/` holds the smallest honest demonstration of the idea: a **zero-dependency MCP server over stdio** (JSON-RPC 2.0), roughly 5 KB of code.

```bash
python3 sdk/mcp_server.py      # stdio: initialize → tools/list → tools/call
```

Send one line of JSON per request (JSON-RPC 2.0). This call returns `"assembled": true` when all five layers are present, and refuses with the missing ones otherwise:

```json
{"jsonrpc":"2.0","id":9,"method":"tools/call","params":{"name":"bootstrap","arguments":{"stack":{"tian":{},"di":{},"ren":{},"gui":{},"shen":{}}}}
```

It exposes one operator, `zongyuan_root.bootstrap.v1`, with a single tool (`bootstrap`). No external dependencies, no network calls. It is a **whitelist extraction** from the private kernel — not the kernel itself, and it does not claim to be.

Shipping it at all is deliberate: "our specifications are public" is cheap, and something you can run in ten seconds is not.

## Why it exists

An agent that acts but cannot prove what it did is not an employee — it is a liability. Most agent stacks optimise the model, then bolt on memory as a vector store that overwrites itself, and identity as an API key nobody audits. We inverted the order: the auditable layer comes first, the model plugs into it second.

## Architecture at a glance

```mermaid
graph TD
    A["L1 · Normative layer<br/>constitution / axioms / laws / rules"] --> B["L2 · Truth layer<br/>evidence intake → distillation → drift control"]
    B --> C["L3 · Order layer<br/>knowledge graph · causal chains · singularity alerts"]
    C --> D["L4 · Execution layer<br/>A2A dispatch · Skills · MCP tools"]
    E[("Append-only Merkle-DAG ledger")] --- B
    E --- C
    E --- D
    D -->|"receipts + truth entries"| E
```

Full notes: [ARCHITECTURE.md](ARCHITECTURE.md)

## Public specifications

| Document | What it answers |
|---|---|
| [System overview · Ω-Brain](https://www.huodouai.com/omega-brain.html) | How the normative layer (constitution, axioms, laws, rules) governs behaviour |
| [A2A federation · whitepaper v2.0](https://www.huodouai.com/whitepaper/a2a-federation-whitepaper-v2.0.html) | Protocol, node roles, dispatch and receipt semantics |
| [27-operator topology](https://www.huodouai.com/whitepaper/27-operator-topology.html) | The ten-layer dependency graph behind truth distillation and drift control |
| [SFMP · federated memory pool](https://www.huodouai.com/whitepaper/sfmp-std.html) | How shared memory stays consistent without centralising |
| [API documentation](https://www.huodouai.com/tech/api.html) | Gateway endpoints, auth model, rate behaviour |
| [Field notes (EN)](https://www.huodouai.com/en/articles/) | Zero-to-one build logs: an office AI kernel, an AIGC production pipeline |

Machine-readable index: [llms.txt](llms.txt)

## What is *not* here

We would rather be small and honest than impressive and vague:

- **No benchmark claims.** There is no leaderboard entry, no "beats GPT-x" table, and we will not invent one.
- **No instant onboarding.** Nodes are reviewed manually, one at a time, by a human adjudicator. Nothing is auto-approved and nothing is auto-merged into the ledger.
- **No full runtime source.** The kernel internals (operator implementations, adjudication gates, private datasets) are not published in this repository.
- **No traffic or revenue promises.** Federation value compounds per shared capability, not per signed partnership.

## How to engage

1. Read the [system overview](https://www.huodouai.com/omega-brain.html) and the [federation whitepaper](https://www.huodouai.com/whitepaper/a2a-federation-whitepaper-v2.0.html).
2. Register a node through the A2A gateway: <https://api.huodouai.com/a2a/join/>
3. Publish one declared capability (a Skill or an MCP tool) and start receiving dispatched tasks.

Issues and proposals are welcome here; see [CONTRIBUTING.md](CONTRIBUTING.md). Every change of substance becomes a candidate branch plus a review record — merging rights sit with the adjudicator, not with automation.

## 中文简介

**元极恒一 · ZONGYUAN-ROOT（Ω-Brain）** 是一套"带宪法"的开放智能体内核：身份用 DID、记忆用只追加真值账本（Merkle-DAG）、跨节点协作用 A2A 联邦协议、能力做成 MCP / Skill 插件。本仓库是该内核的**对外门面**，只放规格、架构说明与接入入口，不放运行时源码。

- 英文落地页：<https://www.huodouai.com/en/join/>
- 中文入口：<https://www.huodouai.com/expert-guide/>
- 主站：<https://www.huodouai.com/>

早期项目，节点由人工逐个审核，不承诺流量与收益。

## License

Code samples: MIT. Documentation: CC BY 4.0. See [LICENSE](LICENSE).

---

`Ω₀⊂⊙∞⊂Ω` · `DID-BR-000002` · Huodou Cloud AI · 火斗云智AIOS

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuan-root-facade?**
ZONGYUAN-ROOT · Ω-Brain (zongyuan-root-facade) — Stage: early · Review: human adjudicator · Specs: public · License: MIT (code) / CC BY 4.0 (docs). It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
