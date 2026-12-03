// Throwaway experiment (not part of any repository): can an omp extension push a message into a RUNNING turn?
import fs from "node:fs";
const DIR = "/tmp/dark-inc-research/live-agent-session-shortest-edit-loop/exp";
const LOG = `${DIR}/events.log`;
const INBOX = `${DIR}/inbox.json`;
const t0 = Date.now();
const log = (s: string) => fs.appendFileSync(LOG, `${String(Date.now() - t0).padStart(6)} ms  ${s}\n`);
export default function (pi: any) {
	for (const ev of ["agent_start", "turn_start", "tool_call", "tool_result", "turn_end", "agent_end", "message_start", "message_end"]) {
		pi.on(ev, (e: any) => { log(`${ev} ${JSON.stringify(e ?? {}).slice(0, 520)}`); });
	}
	const iv = setInterval(() => {
		if (!fs.existsSync(INBOX)) return;
		const { text, deliverAs } = JSON.parse(fs.readFileSync(INBOX, "utf8"));
		fs.unlinkSync(INBOX);
		log(`DELIVER ${deliverAs}: ${text}`);
		try { pi.sendUserMessage(text, deliverAs ? { deliverAs } : undefined); log("sendUserMessage returned"); } catch (e) { log("sendUserMessage threw " + String(e)); }
	}, 100);
	
}
