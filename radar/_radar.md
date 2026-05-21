---
generated: 2026-05-19
source: radar/_blips.json
note: This file is auto-generated. Edit _blips.json, not this file.
---

# Personal Technology Radar

## Techniques

### Adopt
_No blips._

### Trial
_No blips._

### Assess

| Blip | Position | Position Rationale | Article |
|---|---|---|---|
| API-first Architecture | inner | Mature industry pattern (Thoughtworks: Adopt); strong conceptual understanding. Likely to move to Trial on next suitable project. | [[radar/techniques/ScriptToProduct]] |
| Request for Discussion (RFD) | inner | Personal implementation experience exists. One real-team engagement is the only remaining gate before Trial. | [[radar/techniques/RequestForDiscussion]] |
| PARA Method | inner | Mature PKM methodology; four-folder structure applies to any existing tool with zero new software. Remaining gate is a sustained period of actual use. | [[radar/techniques/PARA]] |
| LLM-Maintained Wiki | inner | Pattern actively implemented via Personal Wiki Skill in this repo; conceptual understanding proven through hands-on exposure. Remaining gate is a standalone implementation against a document corpus. | [[radar/techniques/LLMMaintainedWiki]] |
| Personal Wiki Skill | inner | Active use confirmed in this repository; radar wiki maintained using this skill. Remaining gate is validation across a non-radar data corpus to confirm the technique generalises. | [[radar/techniques/PersonalWikiSkill]] |
| Structured-Prompt-Driven Development | inner | Directly applicable to any active Claude Code project; no tooling required, only the REASONS canvas discipline and versioned prompts. Remaining gate is a completed project using this approach throughout. | [[radar/techniques/StructuredPromptDrivenDevelopment]] |
| Lambda Unit Testing with Moto | center | Trial feasible but not immediately actionable — handler restructuring (resource classes, dependency injection) required first. | [[radar/techniques/LambdaUnitTesting]] |
| Telegram Bot on Cloud Run | center | Complete working recipe available; low friction to trial. Held at center by narrow applicability to Telegram bot projects only. | [[radar/techniques/TelegramBotOnCloudRun]] |
| Docker Security Hardening | center | Broadly applicable; partial adoption delivers value. Held at center by zero personal implementation to date. | [[radar/techniques/DockerSecuritySelfHosting]] |
| Multi-Armed Bandit Testing | center | Side project experience exists but applicability is contingent on measurable conversion events. No production deployment holds it from moving inner. | [[radar/techniques/MultiArmedBandit]] |
| LLM TDD Loop | center | Experimental proof-of-concept; llm CLI toolchain is accessible but narrow scope (pure functions) and open code-quality questions hold it from inner. | [[radar/techniques/LLMTDDLoop]] |
| Zettelkasten in Obsidian | center | Adjacent to PARA Method (inner); distinct linking-focused approach but lower urgency without a specific gap PARA doesn't cover. Remaining gate is a knowledge-accumulation goal PARA cannot address. | [[radar/techniques/ZettelkastenObsidian]] |
| MCP Server Design Patterns | center | Actionable patterns contingent on building MCP servers first — which requires trialing MCP (Platforms/Assess/inner) as the prerequisite. | [[radar/techniques/MCPServerDesignPatterns]] |

### Hold
_No blips._

---

## Platforms

### Adopt
_No blips._

### Trial
_No blips._

### Assess

| Blip | Position | Position Rationale | Article |
|---|---|---|---|
| Model Context Protocol (MCP) | inner | Native Claude Desktop support; trial requires only a JSON config edit to add a pre-built server. Remaining gate is a completed integration in an active project. | [[radar/platforms/ModelContextProtocol]] |
| Cloudflare Pages | inner | Mature platform with unlimited bandwidth free tier; trial requires only a GitHub repo and Cloudflare account. Remaining gap is a completed deployment. | [[radar/platforms/CloudflarePages]] |

### Hold
_No blips._

---

## Tools

### Adopt
_No blips._

### Trial

| Blip | Position | Position Rationale | Article |
|---|---|---|---|
| Varlock | inner | Production use confirmed; schema-first AI-safe config is an established pattern in active projects. Remaining gate before Adopt is broader team adoption and multi-project validation. | [[radar/tools/Varlock]] |

### Assess

| Blip | Position | Position Rationale | Article |
|---|---|---|---|
| CLI Printing Press | inner | Mature generator (2.2K stars, 61 releases, v4.9.0); already requires Claude Code (in active use); produces both CLI and MCP server from a single API spec. Remaining gate is first completed CLI generation from a real spec. | [[radar/tools/CLIPrintingPress]] |
| TDD Guard | inner | Active project (v1.6.8, 2.1k stars); minimal install friction; directly addresses observable AI code drift from TDD discipline. Remaining gate is first use on a Claude Code project. | [[radar/tools/TDDGuard]] |
| Statewright | inner | Addresses observable Claude Code tool-overload problem via hooks/MCP; free tier available; remaining gate is first workflow definition on an active project. | [[radar/tools/Statewright]] |
| Infisical | inner | Mature self-hostable secrets platform (22k+ commits); familiar problem space given prior AWS Secrets Manager use. Remaining gate is a completed self-hosted deployment. | [[radar/tools/Infisical]] |
| Floci | inner | Wire-compatible LocalStack replacement (same port/credentials); near-zero migration cost; MIT licence with no auth token. Remaining gate is substitution on an active project. | [[radar/tools/Floci]] |
| Lattice | inner | Composable Atoms/Molecules/Refiners design directly applicable to active Claude Code workflow; installs via plugin marketplace. Remaining gate is a completed workflow run on an active project. | [[radar/tools/Lattice]] |
| lat.md | inner | Resolves observable agent hallucination from flat AGENTS.md; npm install + lat init is the only friction. Pairs with MCP blip; complements Statewright and Lattice. Remaining gate is first lat init on an active Claude Code project. | [[radar/tools/LatMd]] |
| wrkflw | center | Trial is feasible but held by the availability of the more proven act alternative and Docker prerequisite for most workflow execution. | [[radar/tools/Wrkflw]] |
| fnox | center | Git-encryption approach is distinct from Varlock and Infisical; trial feasible but lower urgency with two secrets tools already assessed. Remaining gate is a concrete gap neither existing tool fills. | [[radar/tools/Fnox]] |
| MiniStack | center | Same problem space as Floci (inner); real-container approach offers higher production fidelity but Floci is the higher-priority trial candidate for CI/CD use cases. | [[radar/tools/MiniStack]] |
| Agent Governance Toolkit | center | Deterministic agentic policy enforcement (0.00% violation rate); public preview and enterprise-oriented. Lower urgency without a production AI agent deployment. | [[radar/tools/AgentGovernanceToolkit]] |
| AutoGenLib | outer | Non-deterministic by design, runtime API dependency, arbitrary code execution at import without sandboxing. Concept worth watching; not actionable for production today. | [[radar/tools/AutoGenLib]] |

### Hold
_No blips._

---

## Languages and Frameworks

### Adopt
_No blips._

### Trial
_No blips._

### Assess

| Blip | Position | Position Rationale | Article |
|---|---|---|---|
| doctest | center | Narrow applicable scope (pure functions with clear I/O) lowers urgency. No personal implementation yet to justify moving inner. | [[radar/languages/Doctest]] |

### Hold
_No blips._

---

## Retired

| Blip | Quadrant | Retired | Rationale |
|---|---|---|---|
| Architectural Decision Records (ADR) | Techniques | 2026-05-16 | Table-stakes. Operational format in place in this repo; practice is universally assumed, not a deliberate choice. |
