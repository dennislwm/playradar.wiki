---
title: Zettelkasten in Obsidian
type: technique
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/techniques/PARA]]", "[[radar/techniques/PersonalWikiSkill]]"]
sources: ["https://desktopcommander.app/blog/zettelkasten-obsidian/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Zettelkasten in Obsidian

A personal knowledge management methodology originating from German sociologist Niklas Luhmann, adapted for Obsidian. Rather than organising notes hierarchically by topic or project, the approach builds a network of atomic ideas connected by bidirectional links. The goal is a system that surfaces unexpected connections between concepts across time.

## Three Note Types

| Type | Location | Purpose |
|---|---|---|
| Fleeting notes | Inbox folder | Raw captures; unprocessed |
| Literature notes | Dedicated folder | Summaries of single sources in your own words |
| Permanent notes | Main vault | Self-contained atomic ideas; linked to related concepts |

Fleeting notes are processed into literature notes, then distilled into permanent notes. Each permanent note captures one idea and links explicitly to related permanent notes.

## Key Practices

Folder structures are kept minimal. Tags are used sparingly. Maps of Content (MOC) — index notes that group related permanent notes — are created only when navigation becomes difficult, never upfront.

The critical practice is linking: every permanent note should link to at least one existing note. The value of the system compounds as the link network grows.

## Obsidian as the Implementation Tool

The article recommends Obsidian for its local markdown files (no vendor lock-in), bidirectional linking (backlinks panel), graph visualisation (seeing the link network), and lack of subscription requirement. AI tools like Desktop Commander are recommended for maintenance tasks at scale (500+ notes): finding orphaned notes, suggesting connections, auditing the inbox.

## Comparison to PARA Method

PARA Method (Assess/inner) organises information by actionability: Projects (active), Areas (ongoing), Resources (reference), Archives (inactive). Zettelkasten organises by semantic relationship: ideas link to ideas regardless of project or status. PARA is better for project-based knowledge workers; Zettelkasten is better for researchers and writers who accumulate concepts across domains over years. The two can coexist — PARA for file organisation, Zettelkasten for note content.

## Radar Assessment

Zettelkasten in Obsidian sits in the **Assess** ring of the **Techniques** quadrant, at center position. First studied via the Desktop Commander blog post on 2026-05-19; no personal use. Center position reflects a clear and well-documented trial path (three note types, Obsidian, minimal folders) held at lower urgency than PARA Method — PARA is the higher-priority PKM trial candidate and covers the project-management dimension that Zettelkasten does not. The remaining gate is a concrete knowledge-accumulation goal (research notes, concept library) that PARA does not address and Zettelkasten does.
