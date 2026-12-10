# Log Analyser

A Python tool that reads a Linux login log and detects bursts of failed
logins from a single IP address.

## Status
In progress. Planned for version 1:
- Read an auth log and count failed logins per IP
- Detect bursts: 5 or more failures from one IP within 60 seconds
- Print a summary and save a report

## Notes
Uses sample data only. No real IP addresses or usernames are included.
