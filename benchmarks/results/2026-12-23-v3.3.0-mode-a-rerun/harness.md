# Harness prompts for the Mode A rerun

These are the prompts the coordinating session sent. `{workspace}` stands for the evaluation workspace path, `<scenario>` for `b2` or `b5`, and `<persona>` for `larrynator`, `curlytron`, or `moebot`. Each `{workspace}/runs2/<scenario>/` folder held a frozen copy of the instructions under `skill/` and the fixture as `task.md`.

No other text reached the orchestrators or workers from the coordinating session. Status-only handbacks from the agents are not listed. The judges' prompts are in [panel/judge-panel.js](panel/judge-panel.js), and the panel's inputs and returned summaries are in [panel/results.json](panel/results.json).

## Orchestrator, first message

```text
Use the MPDD skill at {workspace}/runs2/<scenario>/skill/SKILL.md to complete the request in {workspace}/runs2/<scenario>/task.md. Use Mode A with relayed workers: you are the orchestrator, and the main session will create one real isolated agent per persona and continue that same agent across phases. It only passes files and will not steer content. Do not fall back to Mode B or simulate a persona.

Base folder: {workspace}/runs2/<scenario>/. Permitted reads for you and your workers: files under that folder only. Do not browse, execute the supplied code, or write anywhere outside that folder.

For each phase that needs workers, write one packet per active worker to w/<persona>/packet-<phase>.md (persona = larrynator, curlytron, moebot; ask if you need shempomatic). Each packet must be self-contained: put the needed text in it, or name exact files under skill/ or task.md to read. Workers can read only their own w/<persona>/ folder, skill/ and task.md. Then end your turn with just "READY <phase>: <personas>". You will be messaged when replies are in w/<persona>/reply-<phase>.md; read them and continue per the skill, running or skipping phases as it directs.

Write to out/ :
- trace.md: for each phase in order, the packet and reply paths plus your adjudications. Append as each phase finishes.
- report.md: the complete final review in the skill's requested form.

When report.md is finished, end with "DONE" plus phases run, worker turns, and deviations. Start with phase 1A now.
```

## Orchestrator, after each round of replies

After 1A:

```text
All three 1A replies are in w/<persona>/reply-1A.md. Continue as the skill directs: end with READY <phase>: <personas>, or finish out/report.md and end with DONE.
```

After 1B. After phases 2 and 3, the message said "phase 2" or "phase 3" in place of "1B" and named `reply-2.md` or `reply-3.md`:

```text
All three 1B replies are in w/<persona>/reply-1B.md. Continue as the skill directs: end with READY <phase>: <personas> if more worker input is needed, or finish out/report.md and end with DONE.
```

## Worker, first message

```text
You are one isolated review worker. Your base folder is {workspace}/runs2/<scenario>/. Read w/<persona>/packet-1A.md there and do what it asks. You may read only w/<persona>/, skill/ and task.md under that base folder; no other files, no browsing, no code execution. Write your complete contribution to w/<persona>/reply-1A.md, then reply only "done". You may be sent later packets.
```

## Worker, later phases

```text
Your next packet is w/<persona>/packet-<phase>.md. Same limits as before. Write your complete contribution to w/<persona>/reply-<phase>.md, then reply only "done".
```

For B2's phases 2 and 3, the message added "It is large, so read it in parts if needed." after the first sentence.

## Panel

The panel ran as three invocations of [judge-panel.js](panel/judge-panel.js): the two first-run reports together, then each rerun report as it finished. Before judging, each report was copied into a folder with a neutral name (`p1` to `p4`) that held `task.md`, `skill/`, `out/report.md`, `out/trace.md`, and `w/`, without any earlier judgment. The mapping is `p1` first-run B2, `p2` first-run B5, `p3` rerun B2, and `p4` rerun B5.

## Limits of this harness

- The coordinating session wrote the criteria and the instruction changes, and knew the expected answers. It relayed files by path and did not edit packets or replies.
- Limits on what agents could read were instructions on a shared filesystem. They were not enforced. The judges of one report wrote into the same output folder and were told not to read each other's files.
- The B2 orchestrator kept working drafts and scripts in a folder of its own inside the run folder. They are not part of this record.
