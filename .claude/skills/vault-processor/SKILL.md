---
skill_name: vault-processor
version: 1.0
created: 2026-02-18
purpose: Process files in Needs_Action and create action plans
---

# Vault Processor Skill

## Description

A comprehensive processor that reads files from vault/Needs_Action/, matches them against Company_Handbook.md rules, creates structured action plans, updates the dashboard, and manages file workflow.

---

## Triggers

Invoke this skill when the user says any of the following:
- "process vault"
- "check pending tasks"
- "update dashboard"
- "process needs action"
- "create plans"

---

## Best Practices

### File Reading & Parsing
- Always validate YAML frontmatter before processing
- Extract: `type`, `original_name`, `size`, `detected`, `status`, `priority`
- Handle missing fields gracefully with defaults
- Skip files without proper frontmatter, log error

### Rule Matching
- Read `vault/Company_Handbook.md` completely
- Match file `type` to corresponding rule section in the handbook
- Extract: Priority, Auto-Approve flag, Required Actions, Approval Required
- If type not found in handbook, use `file_drop` as default

### Plan Creation
- Filename format: `PLAN_[original_name]_YYYYMMDD_HHMMSS.md`
- Include frontmatter: `created`, `status` (pending), `type`, `priority`, `approval_required`
- Objective: Clear 1-sentence goal
- Action Steps: Use checkboxes from handbook for that file type
- Add: Priority level, Approval requirement, Estimated time
- Save to `vault/Plans/`

### Dashboard Update
- Count total files in `Needs_Action/`
- Count files by priority (high/medium/low)
- Update `last_updated` timestamp
- Add latest 5 activities to Recent Activity section
- Flag high-priority items in Alerts section
- Preserve existing dashboard structure

### File Movement
- Move processed `.md` file from `Needs_Action/` to `Done/`
- Preserve original filename
- Log movement with timestamp

### Error Handling
- Malformed YAML → Skip file, log to `vault/Logs/processing_errors.log`
- Missing handbook → Use default safe rules (all require approval)
- File move failure → Log error, leave in `Needs_Action/`
- Continue processing remaining files on any single-file error

### Logging
- Log to `vault/Logs/processor_YYYYMMDD.log`
- Format: `[timestamp] [level] [action] [details]`
- Log: files scanned, rules matched, plans created, errors
- Include success/failure count at end of run

---

## Implementation Steps

**Step 1:** Scan `vault/Needs_Action/` for all `.md` files

**Step 2:** Read and parse `vault/Company_Handbook.md` to extract rules per file type

**Step 3:** For each file in `Needs_Action/`:
  1. Parse YAML frontmatter — extract type, original_name, size, detected, status, priority
  2. Match `type` field to handbook rule section (fallback: `file_drop`)
  3. Create plan file in `vault/Plans/` using handbook action steps
  4. Update `vault/Dashboard.md` with current counts and activity
  5. Move processed file from `Needs_Action/` to `Done/`
  6. Log the action with timestamp and result

**Step 4:** Generate and display processing summary (files processed, plans created, errors, remaining)

---

## Example Usage

```
User: "process vault"

Claude: [reads vault-processor SKILL.md]
        [scans vault/Needs_Action/ → finds 3 files]
        [reads vault/Company_Handbook.md]
        [processes each file]

        "Processed 3 files:
         - FILE_test_bronze.txt.tmp.2168_20260218_023402.md
           → Type: file_drop | Priority: Medium | Approval: Required
           → PLAN created: vault/Plans/PLAN_test_bronze_20260218_120000.md
           → Moved to: vault/Done/
         - [file 2 summary]
         - [file 3 summary]

         Dashboard updated. 0 files remain in Needs_Action/.
         Logs written to vault/Logs/processor_20260218.log"
```

---

## Testing Guidelines

- Test with a valid metadata `.md` file (proper YAML frontmatter)
- Test with a malformed YAML file (missing `---` markers or broken syntax)
- Test with an unknown `type` value (should fall back to `file_drop` rules)
- Verify dashboard updates correctly after each run
- Verify processed files move from `Needs_Action/` to `Done/`
- Verify log files are created in `vault/Logs/`
- Run twice on same state to confirm idempotency (already-moved files not reprocessed)

---

## Notes

- This skill processes **all** files in `Needs_Action/` in a single run
- Safe to run multiple times — idempotent for files already moved to `Done/`
- Always defaults to requiring human approval when rule match is uncertain
- `Company_Handbook.md` can be expanded with new file type sections at any time without changing this skill's logic
- The `type` field in each metadata file's frontmatter is the primary routing key
