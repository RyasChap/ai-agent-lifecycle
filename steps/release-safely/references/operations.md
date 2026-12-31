Look at this as the person who has to release it, and be on call that night.

1. Can old and new run at the same time during the rollout? What happens to data written by one and read by the other?
2. For any change to stored data: how long does it take at real size, does it lock anything, and can it be undone
   without losing what was written since?
3. For build and deploy workflows:
   - Is each outside action or image pinned to an exact commit or digest, not a tag that can move?
   - Is text a stranger controls, such as a pull request title or branch name, put straight into a script?
   - Can code from a stranger's pull request run where there are secrets or write access? On GitHub, look hard at
     `pull_request_target` and `workflow_run`.
   - Does the token have only the access this job needs?
4. What new setting, key or permission does this need, and what happens where it's missing?
5. If it breaks at 3 a.m., would anyone find out, and would the message say what to do?
6. Walk through undoing it, step by step.

Each finding needs the situation, the result, and the file and line. Reject for lost data, downtime nobody agreed to,
a leaked secret, or a change with no way back that nobody was told about. Say what you couldn't check.
