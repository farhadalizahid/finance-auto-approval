#!/bin/bash
cd "$(dirname "$0")"
rm -f ../logs/requests.json ../logs/audit.log

echo "=== 1. Small request (auto_approved) ==="
python3 approval_cli.py request --amount 500 --requester ali --description "Stationery"

echo "=== 2. Medium request (pending, budget_review) ==="
python3 approval_cli.py request --amount 1500 --requester ali --description "Software"

echo "=== 3. Self approval (FAIL) ==="
python3 approval_cli.py approve --request-id 2 --approver ali

echo "=== 4. Not an approver (FAIL) ==="
python3 approval_cli.py approve --request-id 2 --approver sara

echo "=== 5. finance_manager approves (1/2) ==="
python3 approval_cli.py approve --request-id 2 --approver finance_manager

echo "=== 6. Same person again (FAIL) ==="
python3 approval_cli.py approve --request-id 2 --approver finance_manager

echo "=== 7. team_lead approves (approved 2/2) ==="
python3 approval_cli.py approve --request-id 2 --approver team_lead

echo "=== 8. Large request (infrastructure_cost) ==="
python3 approval_cli.py request --amount 6000 --requester ali --description "Servers"

echo "=== 9. Status of request 3 ==="
python3 approval_cli.py status --request-id 3

echo "=== 10. Audit log for request 2 ==="
python3 audit_query.py query --request-id 2

echo "=== 11. Audit report ==="
python3 audit_query.py report
