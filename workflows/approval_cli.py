#!/usr/bin/env python3
import sys
import argparse
from approval_engine import ApprovalEngine

def main():
    parser = argparse.ArgumentParser(description='Finance Approval System')
    parser.add_argument('action', choices=['request', 'approve', 'status'])
    parser.add_argument('--request-id', help='Request ID')
    parser.add_argument('--amount', type=float, help='Financial amount')
    parser.add_argument('--requester', help='Requester username')
    parser.add_argument('--approver', help='Approver username')
    parser.add_argument('--description', help='Request description')

    args = parser.parse_args()
    engine = ApprovalEngine()

    if args.action == 'request':
        if args.amount is None or not args.requester:
            parser.error("request needs --amount and --requester")
        result = engine.create_request(
            args.amount, args.requester, args.description or ""
        )

    elif args.action == 'approve':
        if not args.request_id or not args.approver:
            parser.error("approve needs --request-id and --approver")
        result = engine.approve_request(args.request_id, args.approver)

    elif args.action == 'status':
        if not args.request_id:
            parser.error("status needs --request-id")
        result = engine.get_status(args.request_id)

    print(result)

if __name__ == '__main__':
    main()
