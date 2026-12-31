---
name: brand-guidelines
description: The TraceTurtle brand - exact colors, fonts, layout rules, and voice. Load it for every design request (cards, charts, posts, slides, any graphic), and whenever another skill refers to a color or font by role.
---

# Brand Guidelines: TraceTurtle

TraceTurtle is a distributed-tracing tool that follows every request from start
to finish, so engineers find the slow hop without guessing. The brand should
feel calm, steady, and precise: deep sea-green and warm sand, lots of room, and
one bright amber signal where it matters. Slow and steady finds the bug.

## Colors

Use only these colors, written exactly as these hex values. The other skills
refer to them by **role**.

| Role | Hex | Name | Use it for |
| --- | --- | --- | --- |
| primary | `#0F4C45` | Deep Shell | Headlines, bars, and bold backgrounds |
| accent | `#F2A541` | Signal Amber | One highlight per design: an eyebrow, a called-out bar, a badge |
| background | `#F7F4EC` | Sand | The default canvas |
| surface | `#FFFFFF` | Foam | Cards, and text on the primary color |
| text | `#1C2826` | Ink | Body text and baselines |
| muted | `#5E6B68` | Driftwood | Captions, sources, and small labels |

**Pairings that pass contrast** (WCAG AA, 4.5:1 or better):

| Text | On | Ratio |
| --- | --- | --- |
| text | surface / background | 15.2 / 13.8 |
| primary | surface / background | 9.8 / 8.9 |
| surface or background | primary | 9.8 / 8.9 |
| text | accent | 7.4 |
| muted | surface / background | 5.6 / 5.1 |
| primary or accent | each other | 4.8 |

**Pairings that fail - never use them for text:** accent on background or
surface (about 2:1), text or muted on primary (under 2:1), and muted on accent.
Accent on primary passes at 4.8, but keep it to short, large text like an eyebrow.

## Type

Both fonts are on Google Fonts. Write the family name exactly as below.

| Role | Font | Weights |
| --- | --- | --- |
| heading | Space Grotesk | 500, 700 |
| body | Inter | 400, 500, 600 |

- Headlines and big numbers: Space Grotesk 700. Sub-heads: Space Grotesk 500.
- Everything else: Inter. 600 for labels and the sign-off, 400 for sentences and sources.
- Uppercase only for short eyebrows, with letter-spacing 2. Never for headlines.
- Body text no smaller than 24px on any canvas; sources and captions no smaller than 20px.

## Layout

- Leave room. Keep at least 72px from every edge (96px on square and story
  formats), and let empty space be at least a third of the canvas.
- Left-align text. Center only a single short line, like a big number on a slide.
- One idea per design: one headline, one number, or one chart.
- Use the accent once. If two things want it, pick the more important one.
- Square corners on cards and boxes, or a small 8px radius. No pills, no circles behind text.
- Flat color only: no gradients, drop shadows, or glows.
- Sign off with "TraceTurtle" in the body font, weight 600, bottom-right.

## Voice

Calm, plain, and exact. Short sentences, active verbs, real numbers. Sound like
a senior engineer explaining what happened, not a marketer selling it.

- Say "p99 latency down 38%", not "blazing-fast performance".
- Sentence case for headlines ("Find the slow hop in seconds"), no exclamation marks.
- A little turtle wit is fine in an eyebrow or sign-off ("Slow and steady"),
  never in a number or a headline about an incident.

## Never

- Off-brand colors or fonts, even if someone asks. Offer the closest brand option.
- Accent-colored text on a light background, or muted text on primary.
- More than one accent element in a design.
- Gradients, shadows, emoji, stock-photo vibes, or clip-art turtles.
- Made-up numbers. Every number has a source line.
- Hype words: "revolutionary", "blazing", "game-changing", "seamless".
