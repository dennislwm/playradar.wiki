---
title: i-have-adhd
radar_quadrant: Tools
radar_ring: Trial
radar_position: inner
---

# i-have-adhd

i-have-adhd is a plugin for Claude Code that restructures the assistant's
responses to put the answer first and strip out surrounding noise
[[i-have-adhd repository][repo]]. It is presented as ADHD-friendly output, but
its author notes no diagnosis is required and the format suits anyone who wants
direct, scannable answers [[i-have-adhd README][readme]].

## The Problem

A default assistant response often opens with preamble, restates the question,
adds caveats and tangents, and closes with a pleasantry. The reader has to hunt
through that padding to find the part they can act on. For anyone working
quickly, or anyone who loses the thread across long replies, the useful content
is buried.

## What It Does

The plugin is installed through the Claude Code plugin marketplace and invoked
with the `/i-have-adhd` command; it can be turned off again with
`claude plugin disable` [[i-have-adhd README][readme]]. Once active it applies a
set of formatting rules that reshape every reply: state the answer before any
explanation, break multi-step work into numbered steps, end with one concrete
next action, drop side discussions, recap the current state each turn, give
time estimates in concrete minutes rather than vague terms, show what has been
accomplished, report errors factually, cap lists at five items, and remove
closing phrases such as "Hope this helps" [[i-have-adhd README][readme]].

## Customization and Limits

The behavior is defined in a single `SKILL.md` rule file. Changing how the
plugin behaves means editing that file by hand; there is no configuration
interface [[i-have-adhd README][readme]].

## Radar Assessment

i-have-adhd sits in Tools at Trial, positioned inner. It is a single-purpose
output-styling skill for Claude Code, MIT-licensed and widely starred
[[i-have-adhd repository][repo]]. The ring rests on the owner's confirmed
first-person use: the skill is installed and used in the owner's own Claude Code
sessions, and the owner keeps a local copy of the repository. Popularity is not
the basis for Trial. The inner position reflects that it is directly usable in a
Claude Code workflow, low-risk, and easy to disable. It stays below Adopt
because the use covers one person's sessions and the rules are edited by hand in
a single file.

## References

[repo]: https://github.com/ayghri/i-have-adhd "ayghri/i-have-adhd repository"
[readme]: https://raw.githubusercontent.com/ayghri/i-have-adhd/main/README.md "i-have-adhd README"
