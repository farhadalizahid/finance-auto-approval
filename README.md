# Finance Auto Approval

A finance approval system with rule-based gates and a full audit trail.
Small requests are approved automatically. Larger ones need human approvers,
and every decision is logged.

## How it works

| Amount | Result |
|---|---|
| Under 1000 | Auto-approved |
| 1000 and above | budget_review gate: 2 approvals (finance_manager, team_lead) |
| 5000 and above | infrastructure_cost gate: 2 approvals (finance_manager, cto) |

Rules live in config/approval_rules.yaml, so you can change limits and approvers without touching code.

## Controls

- Requesters cannot approve their own requests
- Only approvers listed for that gate can approve
- No one can approve the same request twice
- Every action is written to an append-only audit log

## Structure

    config/approval_rules.yaml       gates, thresholds, approvers
    workflows/approval_cli.py        command-line interface
    workflows/approval_engine.py     decision logic
    workflows/audit_logger.py        writes audit events
    workflows/audit_query.py         search logs and generate reports
    workflows/test_approval_flow.sh  end-to-end test

## Setup

    pip install pyyaml

## Usage

    cd workflows
    python3 approval_cli.py request --amount 1500 --requester ali --description "Software"
    python3 approval_cli.py approve --request-id 1 --approver finance_manager
    python3 approval_cli.py status --request-id 1
    python3 audit_query.py query --request-id 1
    python3 audit_query.py report

## Test

    bash workflows/test_approval_flow.sh

Note: the test script deletes logs/requests.json and logs/audit.log before running.

## Roadmap

- AI risk review of requests before they reach a human
- Use audit_settings (retention, format) from the YAML

## Author

*Farhad Ali Zahid*
AI Operations student at Al Nafi (Linux, AWS, Cloud, DevOps)
Connect with me on [LinkedIn](https://www.linkedin.com/in/farhad-ali-zahid-99a846446)

Built as part of my learning journey towards AIOps and DevSecOps.
