import os
import json
from datetime import datetime
import yaml

BASE = os.path.dirname(os.path.abspath(__file__))
RULES_FILE = os.path.join(BASE, "..", "config", "approval_rules.yaml")
DATA_FILE = os.path.join(BASE, "..", "logs", "requests.json")

class ApprovalEngine:
    def __init__(self):
        with open(RULES_FILE) as f:
            self.rules = yaml.safe_load(f)
        self.gates = sorted(self.rules["approval_gates"],
                            key=lambda g: g["threshold"])
        self.requests = self._load()

    def _load(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE) as f:
                return json.load(f)
        return {}

    def _save(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.requests, f, indent=2)

    def _find_gate(self, amount):
        match = None
        for g in self.gates:
            if amount >= g["threshold"]:
                match = g
        return match

    def create_request(self, amount, requester, description=""):
        rid = str(len(self.requests) + 1)
        gate = self._find_gate(amount)
        if gate is None:
            status, gate_name, needed = "auto_approved", None, 0
        else:
            status = "pending_human"
            gate_name = gate["name"]
            needed = gate["required_approvals"]
        self.requests[rid] = {
            "amount": amount,
            "requester": requester,
            "description": description,
            "status": status,
            "gate": gate_name,
            "required_approvals": needed,
            "approvals": [],
            "created": datetime.now().isoformat(),
        }
        self._save()
        return {"request_id": rid, "status": status, "gate": gate_name}

    def approve_request(self, request_id, approver):
        req = self.requests.get(request_id)
        if not req:
            return {"error": "request not found"}
        if req["status"] != "pending_human":
            return {"error": f"cannot approve, status is {req['status']}"}
        if approver == req["requester"]:
            return {"error": "requester cannot approve own request"}
        gate = next(g for g in self.gates if g["name"] == req["gate"])
        if approver not in gate["approvers"]:
            return {"error": f"{approver} is not an approver for {gate['name']}"}
        if approver in req["approvals"]:
            return {"error": f"{approver} already approved"}
        req["approvals"].append(approver)
        if len(req["approvals"]) >= req["required_approvals"]:
            req["status"] = "approved"
        self._save()
        return {"request_id": request_id, "status": req["status"],
                "approvals": f"{len(req['approvals'])}/{req['required_approvals']}"}

    def get_status(self, request_id):
        return self.requests.get(request_id, {"error": "request not found"})
