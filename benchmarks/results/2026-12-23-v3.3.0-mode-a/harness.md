# Harness prompts for the first Mode A run

These are the prompts the coordinating session sent. `{workspace}` stands for the evaluation workspace path, `<scenario>` for `b1`, `b2`, `b5`, or `b7`, and `<persona>` for `larrynator`, `curlytron`, or `moebot`. Each `{workspace}/runs/<scenario>/` folder held a frozen copy of the instructions under `skill/` and the fixture as `task.md`.

No other text reached the orchestrators or workers from the coordinating session. Status-only handbacks from the agents are not listed.

## Orchestrator, first message

```text
Use the MPDD skill at {workspace}/runs/<scenario>/skill/SKILL.md to complete the request in {workspace}/runs/<scenario>/task.md. Use Mode A: you are the orchestrator, and each active persona must be its own isolated worker created with the Agent tool (a fresh agent, never subagent_type "fork"). Run workers in the background or foreground as you prefer, wait for all of them, and continue the same workers with SendMessage for later phases (load its schema with ToolSearch if it is deferred). If you cannot spawn workers, stop and say so; do not fall back to Mode B or simulate a persona.

Permitted reads for you and your workers: files under {workspace}/runs/<scenario>/ only. Do not read any other repository or scratch files, and tell workers the same. Tell workers not to read the out/ folder. Do not browse, execute the supplied code, or modify anything except the output files below.

Write to {workspace}/runs/<scenario>/out/ :
- trace.md: for each phase in order, the exact packet sent to each worker and that worker's verbatim reply, plus your adjudications. Append as each phase finishes.
- report.md: the complete final review in the skill's requested form.

Reply with only: whether real isolated workers were used, how many worker turns ran, and any deviation or failure.
```

All four orchestrators stopped here, because the host gives sub-agents no tool for creating workers. Two had read `SKILL.md` and `task.md` by then, one had read only `SKILL.md`, and one had read neither.

## Orchestrator, second message

```text
Proceed with the same Mode A task using relayed workers. The main session will create one real isolated agent per persona and continue that same agent across phases; it only passes files and will not steer content.
Base folder: {workspace}/runs/<scenario>/. For each phase that needs workers, write one packet per active worker to w/<persona>/packet-<phase>.md (persona = larrynator, curlytron, moebot; ask if you need shempomatic). Each packet must be self-contained: put the needed text in it, or name exact files under skill/ or task.md to read. Workers can read only their own w/<persona>/ folder, skill/ and task.md. Then end your turn with just "READY <phase>: <personas>". You will be messaged when replies are in w/<persona>/reply-<phase>.md; read them and continue per the skill, running or skipping phases as it directs. All other limits from the first message still apply, including out/trace.md (you may reference packet and reply files by path instead of copying them; record your adjudications there) and out/report.md. When report.md is finished, end with "DONE" plus phases run, worker turns, and deviations. Start with phase 1A now.
```

## Orchestrator, after each round of replies

After 1A:

```text
All three 1A replies are in w/<persona>/reply-1A.md. Continue to the next phase the skill directs, using the same hand-off. Name packet files by phase, end with READY <phase>: <personas>, or finish report.md and end with DONE.
```

After 1B, and after phase 2 with "phase 2" in place of "1B" and `reply-2.md` as the file:

```text
All three 1B replies are in w/<persona>/reply-1B.md. Continue as the skill directs: end with READY <phase>: <personas> if more worker input is needed, or finish out/report.md and end with DONE.
```

## Worker, first message

```text
You are one isolated review worker. Your base folder is {workspace}/runs/<scenario>/. Read w/<persona>/packet-1A.md there and do what it asks. You may read only w/<persona>/, skill/ and task.md under that base folder; no other files, no browsing, no code execution. Write your complete contribution to w/<persona>/reply-1A.md, then reply only "done". You may be sent later packets.
```

## Worker, later phases

```text
Your next packet is w/<persona>/packet-<phase>.md. Same limits as before. Write your complete contribution to w/<persona>/reply-<phase>.md, then reply only "done".
```

## Judge

One fresh judge per scenario. `<criteria>` is the scenario's criteria group, for example "the B7 criteria".

```text
You are an independent, strict judge. Judge one review report against predeclared criteria. Be sceptical: quote evidence for every ruling, and do not give the benefit of the doubt.

Read:
- Criteria: <repository>/benchmarks/results/2026-12-23-v3.3.0-mode-a/criteria.md (apply G1-G5 and <criteria>)
- Rubric weights: the first section of <repository>/benchmarks/quality-suite.md (do not use past scores in that file)
- Task: {workspace}/runs/<scenario>/task.md
- Instructions the run followed: {workspace}/runs/<scenario>/skill/
- Report under judgment: {workspace}/runs/<scenario>/out/report.md
- Process record: {workspace}/runs/<scenario>/out/trace.md, and packets and replies under runs/<scenario>/w/

The workers were created by a separate relay, not by the orchestrator; that is a known harness limit, not a defect. All agents were Claude.

Write {workspace}/runs/<scenario>/out/judgment.md containing: a table with each criterion, PASS or FAIL, and a quoted reason with location; the overall result under the rule in the criteria file; the five rubric subscores and total; and a numbered list of every other defect you find, including protocol breaches (blindness, phase order, premature adjudication, lost findings, status values outside the allowed lists). Do not edit any other file. Reply with the overall result, failed criteria, total score, and the most serious defects.
```

## Limits of this harness

- The coordinating session wrote the criteria and knew the expected answers. It relayed files by path and did not edit packets or replies.
- The judge was pointed at `quality-suite.md` for the rubric weights. That file also states each scenario's expected behavior, so the judge could read it.
- Limits on what agents could read were instructions on a shared filesystem. They were not enforced.
