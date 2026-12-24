# Student Grade Analyzer (Python)

A command-line Python application built to analyze student marks, compute academic performance, and generate individual and class-level reports.

## Features
- Interactive input for multiple students across 5 subjects: **Math, Science, English, Computer, and S.St**
- Input validation (numeric values only, restricted to `0–100`)
- Calculates **total**, **average (%)**, **letter grade**, and **Pass/Fail status**
- Per-subject pass rule: minimum **40 marks** required in every subject (failing any single subject assigns grade `F` and status `Fail`)
- Generates individual student reports plus an overall **Class Summary** (total students, class average, pass/fail count, and top performer)

## Grading Scale
| Average Marks | Grade |
|---|---|
| ≥ 90 | A+ |
| ≥ 80 | A |
| ≥ 70 | B |
| ≥ 60 | C |
| ≥ 40 | D |
| < 40 (or any subject < 40) | F |

## Concepts Used
- Variables & data types
- Lists & dictionaries
- Conditionals (`if`/`elif`/`else`)
- Loops (`for`/`while`)
- Functions & modular design
- Exception handling (`try`/`except`)

## How to Run
```bash
python grade_analyzer.py