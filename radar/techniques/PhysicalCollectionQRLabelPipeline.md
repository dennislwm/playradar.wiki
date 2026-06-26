---
title: Physical Collection QR Label Pipeline
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Physical Collection QR Label Pipeline

When a physical card collection grows past 50–100 items, visual identification
becomes a bottleneck — pulling a card from a top loader to read it defeats the
purpose of organised storage. This technique bridges a digital catalog with
physical labels, making each card self-identifying without internet access.

## What This Technique Does

A pipeline script reads a card catalog export, encodes identity and pricing
data into a QR code per card, and sends the result directly to a thermal label
printer — no manual steps, no UI. Scanning a printed label with a phone camera
shows the card's identity offline; tapping the embedded link opens a live
pricing page when online.

## Pipeline Stages

**Stage 1 — Export:** Coda.io, via a CLI export command, produces a CSV
filtered to rows where a `printed` boolean column is false.

**Stage 2 — Encode:** A Python script reads each CSV row and builds a QR
payload combining human-readable identity fields with obfuscated pricing
fields and a live pricing URL. A deterministic QR code library
([Segno][segno]) generates an image sized to the target label dimensions at
300 DPI. Because QR generation is deterministic, any label can be regenerated
from source data at any time without storing the image file.

**Stage 3 — Print:** A REST API wrapper ([dymon][dymon]) for the label printer
sends each image to a WiFi-connected thermal printer without manual
intervention. dymon runs as a macOS launchd background service so it is
available without a per-job startup step.

**Stage 4 — Mark printed:** After successful printing, the pipeline calls the
Coda CLI to set `printed = true` per card, making subsequent runs idempotent.

## Payload Design

The QR payload for a 57mm × 32mm label stays under 200 characters:

```
Owner: dennislwm
Set: VIV | Rarity: RR | Type: Holo
Character: Pikachu VMAX | Card#: 044/185
Prices: 2250|3500|4000
https://www.pricecharting.com/game/pokemon-vivid-voltage/pikachu-vmax-44
```

The offline text block satisfies the first priority — card identity without
internet. The [PriceCharting][pricecharting] URL satisfies the second — live
market prices with one tap. Margin data (cost, menu, and maximum prices) is
encoded as integers offset by a personal constant known only to the owner;
the values read as arbitrary numbers to a casual observer. The offset is
documented privately, not on the label or in the pipeline code.

## Design Choices

**Offline-first payload.** The QR text is readable by any phone camera without
internet. The URL is secondary — useful when online, irrelevant when not.

**Obfuscation over omission for pricing.** Pricing fields are included in
encoded form rather than excluded, so the label remains complete as a
standalone artifact. The encoding is not cryptographic; it deters casual
reading, not a determined one. Private margin data (the Coda catalog) stays
behind authentication and is never encoded into the label.

**Pre-cut labels over continuous roll.** DYMO 30334 (57mm × 32mm, 1,000 per
roll) fit the back of an [Ultra Pro standard top loader][ultraproto] with
comfortable margin on both sides of the 76.2mm outer width. Compatible
third-party stock costs approximately $10 per 1,000 labels; genuine DYMO
stock costs approximately $42 per 1,000. Standard thermal stock is adequate
for collection storage; durable polypropylene stock (approximately $80 per
1,000) is justified only for labels subject to regular handling or moisture
exposure.

**Composite key from existing columns.** No new identifier column is needed.
Set code, card number, and condition form a composite key
(e.g. `VIV-044-NM`) that is human-readable, short, and derivable from data
already in the catalog. Duplicate copies of the same card add a suffix counter.

**WiFi printer over Bluetooth.** A WiFi-connected label printer with official
macOS Sonoma driver support eliminates the open-source Bluetooth driver
dependency that community-maintained alternatives carry. The [DYMO LabelWriter
550 WiFi][dymo550] costs approximately $120 and supports the full 56mm print
width needed for a 57mm label at 300 DPI. An open-source Bluetooth driver
that breaks on a macOS update stalls the entire pipeline.

## Known Frictions

Ranked by severity:

**Already-printed tracking (high).** Without a `printed` boolean in the
catalog, the pipeline reprints every card on each run. The flag must be
maintained in Coda and flipped via CLI after each successful print job.

**dymon service startup (medium).** dymon must be running before the print
script executes. Registering it as a launchd service resolves this for trickle
runs (one to five cards); without it, every trickle job requires a manual
server start.

**Obfuscation offset documentation (medium).** The personal offset that
encodes pricing must be documented somewhere private and durable. If
forgotten, printed labels cannot be decoded. The pipeline code must not
contain the offset value.

**QR image scaling calibration (medium).** Segno generates QR images at a
scale specified in pixels per module. A 57mm × 32mm label at 300 DPI is
674 × 378 pixels. This calibration is a one-time step but must be correct
before batch printing begins; a mismatched scale produces a cropped or padded
label.

**Column filtering in the export script (low).** The Coda CSV export includes
all columns, including raw unobfuscated pricing. The encoding script must
explicitly select only the public identity columns for plain text and apply
the offset transformation to pricing columns before building the payload.

**Label durability (low).** Standard DYMO thermal labels fade over five to ten
years under ambient light and heat. For a long-term collection stored in
binders or boxes, this is a background risk rather than an immediate blocker.
Durable polypropylene stock (approximately $80 per 1,000) mitigates it at
roughly double the label cost.

## What It Does Not Solve

The pipeline does not manage label placement consistency on top loaders — that
requires a physical jig or careful manual alignment. The Coda catalog URL is
intentionally excluded from the QR payload: the catalog is behind a login wall
and its URL adds length without offline value.

## Radar Assessment

Placed in Assess because all components are verified individually — Segno
produces deterministic QR output, the DYMO LabelWriter 550 WiFi has confirmed
macOS Sonoma driver support and a scriptable REST API via dymon, the Coda CLI
export command is confirmed working, and PriceCharting provides card-level
URLs without authentication — but the full pipeline has not been assembled or
run against a real collection. The technique is worth prototyping as a single
Makefile target before committing to the printer hardware purchase.

## References

[segno]: https://segno.readthedocs.io/en/latest/
[dymon]: https://github.com/probonopd/dymon
[pricecharting]: https://www.pricecharting.com
[ultraproto]: https://www.amazon.com/Ultra-Pro-Standard-Toploaders-25/dp/B00014Q3DO
[dymo550]: https://www.dymo.com/label-makers-printers/labelwriter-label-printers/dymo-labelwriter-550-label-printer/SP_LW550.html
