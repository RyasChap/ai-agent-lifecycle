# Task tracker
Knows where the work is, and ties every check and review to the exact version it was made on.

- Code: skills/ai-agent-lifecycle/scripts/lifecycle.py, hooks/
- Tests: tests/
- Owns: task state, receipts, feature map
- Rule: a check or a review counts only for the version it was made on
- Rule: it never uses the network, and needs only Python's standard library
- Rule: a broken hook never blocks work, but it says so
