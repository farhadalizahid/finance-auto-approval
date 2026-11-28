#!/usr/bin/env python3
import argparse
from audit_logger import AuditLogger

def main():
    parser = argparse.ArgumentParser(description='Audit Log Query')
    parser.add_argument('command', choices=['query', 'report'])
    parser.add_argument('--event', help='Filter by event')
    parser.add_argument('--request-id', help='Filter by request ID')
    parser.add_argument('--actor', help='Filter by actor')
    args = parser.parse_args()

    audit = AuditLogger()

    if args.command == 'query':
        results = audit.query_logs(args.event, args.request_id, args.actor)
        if not results:
            print("No matching events.")
        for e in results:
            print(f"{e['time']} | {e['event']} | request {e['request_id']} | {e['actor']} | {e['details']}")
    elif args.command == 'report':
        print(audit.generate_report())

if __name__ == '__main__':
    main()
