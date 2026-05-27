---
title: execute_code_py
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# execute_code_py

execute_code_py is a Claude Code plugin that restricts the agent to a single tool: Python code execution. All other Claude Code tools — file read/write, shell commands, web browsing, external API calls — are blocked. The result is a pure computational environment where Claude can only write and run Python code, with no side effects outside the Python process.

## Radar Assessment

Claude Code's default tool set is broad: it can read and write files, run arbitrary shell commands, and make network requests. This breadth is useful for general coding tasks but introduces risk surface in contexts where the goal is computational — data analysis, mathematical calculation, algorithm verification. A model given unrestricted tools may reach for the file system or network when a pure computation would suffice.

execute_code_py demonstrates the constrained tool environment pattern: defining a minimal, purpose-specific tool set for a specific agent use case rather than giving the agent the full default toolkit. The plugin itself is simple; its value is the pattern it embodies and the precedent it sets for task-specific tool restriction.

Placed in Assess at center position because constrained tool environments are an emerging agent safety and focus technique with broad applicability. The center position reflects that the pattern is most valuable in computational and analytical contexts; general coding workflows benefit from the full tool set. Teams using Claude Code for data science, quantitative analysis, or algorithmic work should evaluate this pattern.
