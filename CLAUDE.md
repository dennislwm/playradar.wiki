# CLAUDE.md

Project-level rules for all agents working in this wiki.

---

## Bookmarks source

Bookmarks file: `api/bookmarks.json` in the `dennislwm/playboard` GitHub repository.
- Fetch via: `python3 helper/fetch_bookmarks.py [batch_size]` from the repo root (reads cursor automatically).
- Live document: new entries are prepended (newest is index 0, oldest is last).
- Each object fields: `href`, `description`, `extended`, `meta`, `hash`, `time` (ISO 8601 UTC), `shared`, `toread`, `tags` (space-separated).

Cursor file: `radar/_bookmark_cursor.json` in this directory.
- Tracks `last_presented_time` and `last_presented_hash` of the last presented batch's final item.
- Items at or before `last_presented_time` are never presented again.

## Bookmarks workflow (`/wiki bookmarks.json`)

1. Read cursor from `radar/_bookmark_cursor.json`.
2. Fetch next batch using `python3 helper/fetch_bookmarks.py [batch_size]` from the repo root. Do not regenerate inline Python — the script is the canonical fetch tool.
3. For each item present: index number, timestamp, title, URL, tags, and a radar assessment (proposed quadrant + ring with one-line rationale). Items without a clear radar quadrant may still be presented; if approved, absorb as a standard wiki article (not a blip).
4. Ask the user which items to approve by number (e.g. `1 3`) or `none`. Do not use `AskUserQuestion` — plain text prompt only.
5. Before absorbing, restate "Absorbing: [title] (N)" for each approved number to confirm the mapping. Then absorb and update cursor silently (no user approval required for cursor writes).
6. After absorbing, immediately fetch and present the next batch. Repeat until the user replies `stop` or no more items remain.

Default batch size is 5. The user may request a different size for the session.

Never present items whose `time` is at or before `last_presented_time`, even if asked to go back.

## Radar absorption protocol

This wiki is exclusively a technology radar. Articles go in `radar/<quadrant>/`. Blips persist to `radar/_blips.json`.

### Quadrant folders

| Quadrant | Folder |
|---|---|
| Techniques | `radar/techniques/` |
| Platforms | `radar/platforms/` |
| Tools | `radar/tools/` |
| Languages & Frameworks | `radar/languages/` |

### Ring determination

Check the Thoughtworks Radar FAQ (https://www.thoughtworks.com/en-sg/radar/faq) as a reference for ring definitions. Propose a ring with rationale and an optional `position` (inner / center / outer within the ring).

- **Trial gate:** If the proposed ring is Trial, confirm "Has this been used in production?" Trial requires confirmed production use.
- **Adopt:** Recommended for broad use; no significant reservations.
- **Trial:** Worth pursuing; used in production at least once.
- **Assess:** Worth exploring; no production use yet.
- **Hold:** Proceed with caution; do not start new work with this.

### Article format

Each radar article must include:
- Frontmatter fields: `radar_quadrant`, `radar_ring`, `radar_position`
- A `## Radar Assessment` prose section explaining the placement in flat, encyclopedic tone.

### Blip schema (`radar/_blips.json`)

Always read `_blips.json` before writing — never overwrite other blips.

```json
{
  "blips": [
    {
      "name": "Display Name",
      "quadrant": "Techniques",
      "ring": "Trial",
      "position": "inner",
      "status": "active",
      "description": "Evergreen 1-2 sentence description of the technology.",
      "wiki_article": "radar/techniques/ArticleName.md",
      "history": [
        {
          "date": "YYYY-MM-DD",
          "ring": "Trial",
          "position": "inner",
          "rationale": "Why this ring and position.",
          "returning": true
        }
      ]
    }
  ]
}
```

- `position`: optional; omit if not specified.
- `returning`: only include (set `true`) when reactivating a previously retired blip.
- New blip: add with `status: active` and a single history entry.
- Existing active blip: append a new history entry; update top-level `ring` and `position`.
- Existing retired blip: set `status: active`; append history entry with `returning: true`.

### Blip retirement

When a blip has been in Adopt long enough that it is table-stakes (universally assumed, no longer a deliberate choice), retire it: set `status: retired`, append `{ "date": "...", "ring": "retired", "rationale": "..." }` to history. Always confirm with the user before retiring.

### `_radar.md`

`radar/_radar.md` is a static human-readable summary derived entirely from `_blips.json`. Regenerate it after every session that touches the radar. Never edit by hand. It is distinct from the on-demand ASCII diagram produced by `/wiki radar` (see below).

Format: grouped by quadrant, then by ring (Adopt → Trial → Assess → Hold), retired blips in a separate section. Columns: `Blip | Position | Position Rationale | Article`.

## `/wiki radar` command

Generates an on-demand ASCII 2×2 grid diagram of the current radar from `_blips.json`. **Never save the output to any file** — it is always generated fresh.

```
╔══════════════════════════════════════╦══════════════════════════════════════╗
║           TECHNIQUES                 ║            PLATFORMS                 ║
║                                      ║                                      ║
║  Trial                               ║  Assess                              ║
║    ● ShapeUp (inner)                 ║    ○ Cloudflare Pages (inner)        ║
╠══════════════════════════════════════╬══════════════════════════════════════╣
║       LANGUAGES & FRAMEWORKS         ║               TOOLS                  ║
║                                      ║                                      ║
║  Assess                              ║  Trial                               ║
║    · doctest (center)                ║    ● Bruno (inner)                   ║
╚══════════════════════════════════════╩══════════════════════════════════════╝
```

Generate by running `python3 helper/radar_diagram.py` from the repo root. Do not regenerate inline Python — the script is the canonical diagram tool.

Rules:
- Read `radar/_blips.json` fresh each time.
- Group by quadrant (2×2 grid) and ring (Adopt → Trial → Assess → Hold); omit empty rings.
- Position symbols: `●` Adopt/Trial, `○` inner, `·` center, `◦` outer.
- Retired blips are omitted.
- Note: `/wiki-lite` has been merged into `/wiki` — all commands use `/wiki`.

## Article naming convention

Article filenames use the title in CamelCase without spaces. For tools whose display names contain dots, slashes, `@`, or other non-alphanumeric characters, convert the full name to CamelCase for the filename only.

- Example: tool named `lat.md` → filename `LatMd.md`
- The `name` field in `_blips.json` and the `title:` frontmatter field always retain the original display name.

## AskUserQuestion tool limit

The `AskUserQuestion` tool has a hard maximum of **4 options per question**. Five or more options throw `InputValidationError` at runtime. If more than 4 options are needed, issue a second `AskUserQuestion` call in the same response for the remaining options — do not defer to the next turn.
