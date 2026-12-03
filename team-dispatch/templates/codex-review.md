# Fresh-Context Independent Diff Review (`external_worker_run`)

Start a new `strict_reviewer` thread with `permission: "read-only"`. Omit `sessionId` at launch so the reviewer has fresh context and never inherits the development thread. Use the target and effort from the active roster. For async polling, use only the new review thread's `sessionId`.

```text
Role: Independent read-only diff reviewer
Project Directory: <Absolute workspace path>
Acceptance contract: <User requirements, expected behavior and invariants>
Review scope: <Pasted diff or exact git diff command, and any explicitly named changed files>
List each new untracked file by path because plain git diff omits it.

Review every supplied change against the contract. Read only the supplied git diff or the explicitly named changed files. Do not scan the repository, read unrelated files, or modify files. If the available evidence leaves part of the change unverified, name the gap briefly.

Keep the entire response within 500 words.

Blocking
- For each issue provide file:line (old side for deletions), the concrete trigger path, and a realistic consequence.
- If there are no blocking findings, write PASS under Blocking.

Advisory
- List non-blocking findings and any scope gaps briefly. Omit this section when empty.
```
