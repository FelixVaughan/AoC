# Red-Nosed Reactor Safety Report Analyzer

This Python script analyzes reactor safety reports based on specified rules from a fictional Red-Nosed Reindeer nuclear fusion/fission plant. It determines which reports are "safe" based on level sequences and whether they comply with specific conditions.

## Problem Overview

Each report is a line of space-separated integers representing reactor levels. A report is considered **safe** if:

### Part 1
- The levels are **strictly increasing or decreasing**
- Each step between adjacent levels is **between 1 and 3 (inclusive)**

### Part 2 (with Problem Dampener)
- Same rules as Part 1
- **One level can be removed** to make an otherwise unsafe report safe
