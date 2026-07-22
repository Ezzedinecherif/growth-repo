---
name: protect-the-website
description: The production website ships via branch → preview → approval → merge, never a direct push. Use whenever editing, previewing, or deploying anything in landing/.
---

# Protect the website

`landing/` is production. The workflow is non-negotiable:

1. **Branch** — never work on main.
2. **Preview** — deploy or run a preview and check it yourself (pages render, links work,
   no console errors) before showing a human.
3. **Approval** — a human reviews the preview and approves in their own words.
4. **Merge** — only after approval. Never push directly to main, never force-push.

Two extra gates:

- **Claims gate:** every promise added to a page must already exist in
  `1-Context/Product-Truth/SELLABLE-TODAY.md`. If it doesn't, stop and ask.
- **Design system:** reuse the site's existing tokens and components; don't invent new
  styles for one page.

If the site is broken and the fix is urgent, still branch and preview — say it's urgent to
get a faster review, but never skip the workflow.
