---
version: 1.0
last_updated: 2026-02-18
---

# Company Handbook - Rules & Guidelines

## 🎯 General Principles
- Always log important actions
- Never take destructive actions without confirmation
- Keep the system simple and safe
- Transparency: All AI actions must be auditable

---

## 📁 File Processing Rules by Type

### file_drop (Generic Files)
**Priority:** Medium
**Auto-Approve:** No
**Actions:**
- [ ] Review file name and size
- [ ] Determine file category (document/image/data/other)
- [ ] Check if file needs human review
- [ ] Create appropriate categorization plan
- [ ] Wait for human approval before moving/processing

**Approval Required:** Always (unknown file type)

---

### email (Email Messages)
**Priority:** High (if from known contact), Medium (if new contact)
**Auto-Approve:** No
**Actions:**
- [ ] Check sender against known contacts
- [ ] Analyze subject and content for urgency
- [ ] Draft appropriate response if needed
- [ ] Flag for approval if reply is required
- [ ] Log interaction

**Approval Required:** Always for sending replies

---

### whatsapp (WhatsApp Messages)
**Priority:** High (if contains keywords: urgent, asap, payment, invoice)
**Auto-Approve:** No
**Actions:**
- [ ] Check for urgent keywords
- [ ] Identify sender
- [ ] Determine if business or personal
- [ ] Draft response if needed
- [ ] Flag for approval before sending

**Approval Required:** Always for sending messages

---

### payment_request (Payment/Invoice Related)
**Priority:** High
**Auto-Approve:** No
**Actions:**
- [ ] Verify payment amount
- [ ] Check if recipient is known
- [ ] Cross-reference with Business_Goals.md budget
- [ ] Create payment approval request
- [ ] Log transaction details

**Approval Required:** ALWAYS (financial transactions)
**Special Rule:** Any payment over $100 requires explicit human approval

---

### social_media_draft (Social Media Content)
**Priority:** Medium
**Auto-Approve:** No
**Actions:**
- [ ] Review content for brand alignment
- [ ] Check against Business_Goals.md messaging
- [ ] Verify no sensitive information included
- [ ] Schedule optimal posting time
- [ ] Create approval request

**Approval Required:** Always before posting

---

## 🚦 Priority Levels

**HIGH Priority** (process within 1 hour):
- Customer requests
- Payment-related items
- Messages with urgent keywords
- Emails from known important contacts

**MEDIUM Priority** (process within 24 hours):
- Routine emails
- File drops
- Social media drafts
- Administrative tasks

**LOW Priority** (process within 48 hours):
- General file organization
- Non-urgent documentation
- Archive requests

---

## ⚠️ Safety Rules

1. **Destructive Actions:** Never delete, move outside vault, or modify original files without approval
2. **Financial Actions:** All payments require approval, regardless of amount
3. **External Communication:** All emails, messages, posts require approval before sending
4. **Data Privacy:** Never log sensitive information (passwords, API keys, personal data)
5. **Error Handling:** If uncertain, create approval request rather than proceeding

---

## 📊 Approval Thresholds

| Action Type | Auto-Approve | Requires Approval |
|-------------|--------------|-------------------|
| File review | ✅ Yes | ❌ No |
| Email draft | ✅ Yes | ❌ No |
| Email send | ❌ No | ✅ Yes |
| Payment <$50 recurring | After initial approval | First time only |
| Payment >$50 | ❌ No | ✅ Always |
| Social media post | ❌ No | ✅ Yes |
| File deletion | ❌ No | ✅ Yes |

---
