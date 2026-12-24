# Security policy

## What this repository contains

MPDD is a set of Markdown instructions that an AI agent reads. The eight instruction files (`SKILL.md`, `agents/`, and `references/`) contain no program and make no network calls. The repository holds two scripts, both under `benchmarks/results/`: a shell script that builds a benchmark workspace, and a judging workflow written for one agent host. Neither is part of the skill.

## What to report

Report privately if you find any of the following:

- Instruction text that leads an agent to act outside what the user authorized, for example to run or change something during a review the user asked to be read-only, or to read files outside the stated scope.
- Instruction text that leads an agent to reveal secrets or personal data it encounters while reviewing.
- A secret, credential, or personal detail in any file or in the commit history.
- A defect in a script that lets it write or delete outside the workspace it is given.

A review that misses a real problem, or reports one that is not there, is a quality issue. Open a public issue for it. The [benchmark limitations](README.md#benchmark-limitations) describe what the recorded runs do and do not show.

## How to report

Use GitHub's private reporting form: <https://github.com/ylecoyote/mpdd/security/advisories/new>. Do not open a public issue for a security problem.

Include the file and line, the version or commit, and what an agent or script did or could do. If an agent was involved, name the agent and model if you can, and include the prompt.

## What to expect

One person maintains this project, without a guaranteed response time. Reports are read, and a fix or a decision not to fix is recorded on the advisory. The current `main` branch and the latest tagged release are supported.
