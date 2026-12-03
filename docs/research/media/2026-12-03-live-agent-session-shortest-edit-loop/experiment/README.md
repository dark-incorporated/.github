# Experiment: can an omp extension push a message into a warm session? (2026-12-03, this run, measured)

Setup: omp 19.4.1, model `anthropic/claude-haiku-4-5`, thinking off, `--no-session --no-skills --no-rules --no-lsp`, one throwaway extension loaded with `-e` (source in `ext/index.ts`, logs beside this file; the extension is a throwaway and not part of any project).
The extension polls a file every 100 ms and, when it appears, calls `pi.sendUserMessage(text, { deliverAs })`, logging the time of every agent event.
Prompt for the mid-turn runs: three bash tool calls, each `sleep 4; echo <letter>`, then reply with the letters; the note "also append the word BANANA" is sent about 1.2 s into the first call.
Print mode for the mid-turn runs, RPC mode (`--mode rpc`, stdin held open) for the idle runs. Not tried in the interactive terminal UI the editor's tab runs.

| delivery | sent | what the running tool did | message in the transcript | the agent's answer |
|---|---|---|---|---|
| idle session, `followUp` | t = 3944 ms | nothing running | 46 ms later (`agent_start` at +4 ms) | PING complete 916 ms after sending |
| idle session, no mode | t = 12960 ms | nothing running | 37 ms later (`agent_start` at +15 ms) | PONG complete 899 ms after sending |
| mid-turn, `steer` (two runs) | 5229 ms / 2772 ms, 1.1-1.2 s into the 4 s call | the call returned at once with `[backgrounded as bg_1 (incoming message) ... result arrives as follow-up; never poll]`; the command kept running | 33 ms / 31 ms later, flagged `"steering": true` | next model output about 1.1 s later; the final answer ended in BANANA both times |
| mid-turn, `aside` | 2775 ms, 1.3 s into the call | the call ran its full 4.06 s | at the end of that call, 2.81 s after sending | final answer `ABC BANANA` |
| mid-turn, `followUp` | 2744 ms, 1.2 s into the call | all three calls ran | after the whole run ended, 14.96 s after sending | one more model call of 0.9 s; `ABC` then `BANANA` |

`sendUserMessage` returned in the same millisecond every time and says nothing about consumption; the extension saw consumption as a `message_start` event with role `user` carrying the text.
A fresh `omp -p` for a trivial prompt took 1.22 to 2.78 s wall (five runs, the same model, with and without skill, rule and LSP discovery).

What it settles: an extension inside a warm omp session can push a note in without typing into the terminal, can choose between landing now, at the next step and after the run, and can tell when the note was read.
What it does not settle: the interactive terminal UI, a long context, a real `cargo build` in flight (a `steer` moves the running command to the background and does not kill it), and the hop from the editor to the extension.

The extension in `ext/index.ts` is the final version. The mid-turn runs used it before two small edits: a longer slice of each event in the log, and `deliverAs` made optional for the idle runs. The delivery call, `pi.sendUserMessage(text, { deliverAs })`, is the same in every run. `events_steer.log`, `events_aside.log` and `events_followUp.log` are the mid-turn runs; `events_idle.log` is the idle run. The first steer run's log was overwritten by its repeat.
