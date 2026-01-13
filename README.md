# grind

A lightweight CLI tool that helps CS students stay consistent with daily, after-class revision using structured prompts and workflows.

## Why this exists

As a Computer Science student, I noticed that most studying problems aren’t about motivation — they’re about *friction*.
This project treats studying as a workflow problem, not a willpower problem.


After lectures, I often knew I should review, but:
- I didn’t know where to start
- my notes were messy
- and I postponed revision until exams (cramming)

`grind` was built to remove that friction by:
- enforcing small, consistent after-class workflows
- guiding reflection instead of passive note-taking
- and turning messy notes into structured revision sessions

## What it does

Currently, `grind` provides:

- `grind revise`
  - asks for course, topic, date, and raw notes
  - produces a consistent, copy-paste-ready prompt for any LLM
  - automatically copies it to the clipboard for fast use

- Clipboard-first UX
  - no UI, no distractions
  - one command → ready to paste into ChatGPT / Claude / Gemini

More commands (reflection, focus timer, stats) are planned.

## Demo

```bash
$ grind revise
Course: CSC227
Lecture topic: Process Scheduling
Date [2026-01-13]:
Paste your raw notes below...

Copied to clipboard. Paste into your AI (Cmd+V).


```
## Installation

```bash
git clone https://github.com/yourusername/grind
cd grind
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .


```
## Usage

Generate an after-class revision prompt:

```bash
grind revise

```
## Design decisions

- CLI-first design to minimize friction and distractions
- No direct AI API calls — prompts are AI-agnostic and work with any LLM
- Clipboard-based workflow to keep the tool lightweight and fast
- Focus on same-day revision instead of long study sessions

## What I learned

- Designing CLI tools with good UX and defaults
- Structuring prompts for reliable LLM output
- Using `pyproject.toml` and editable installs
- Thinking in terms of workflows, not just features