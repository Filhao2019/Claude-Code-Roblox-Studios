---
paths:
  - "src/server/Monetization/**"
---

# Monetization
- Grant only from a receipt handler, once per PurchaseId, after saving.
- Gate paid random items with PolicyService. See `.claude/docs/monetization-policy.md`.
