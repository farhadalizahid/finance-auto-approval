import os
import json
from datetime import datetime
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
AUDIT_FILE = os.path.join(BASE, "..", "logs", "audit.log")

class AuditLogger:
    def __init__(self, path=AUDIT_FILE):
        self.path = path

    def log_event(self, event, request_id, actor, details=None):
        entry = {
            "time": datetime.now().isoformat(),
            "event": event,
            "request_id": request_id,
            "actor": actor,
            "details": details or {},
        }
        with open(self.path, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def query_logs(self, event=None, request_id=None, actor=None):
        if not os.path.exists(self.path):
            return []
        results = []
        with open(self.path) as f:
            for line in f:
                e = json.loads(line)
                if event and e["event"] != event:
                    continue
                if request_id and e["request_id"] != request_id:
                    continue
                if actor and e["actor"] != actor:
                    continue
                results.append(e)
        return results

    def generate_report(self):
        logs = self.query_logs()
        if not logs:
            return "No events recorded."
        events = Counter(e["event"] for e in logs)
        actors = Counter(e["actor"] for e in logs)
        lines = [
            "=== AUDIT REPORT ===",
            f"Total events: {len(logs)}",
            f"First event: {logs[0]['time']}",
            f"Last event:  {logs[-1]['time']}",
            "",
            "By event:",
        ]
        lines += [f"  {k}: {v}" for k, v in events.items()]
        lines.append("")
        lines.append("By actor:")
        lines += [f"  {k}: {v}" for k, v in actors.items()]
        return "\n".join(lines)
