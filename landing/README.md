# landing — your website, in the same repo

Put your marketing site here (Next.js, Astro, plain HTML — whatever you ship). Having it
live next to the strategy docs is the unlock: the same agent that knows your ICPs, product
truth, and competitor wedges is the one writing and shipping your pages.

## The workflow (non-negotiable)

```
branch → preview deploy → human approval → merge
```

Never push directly to main. The `protect-the-website` skill in `.claude/skills/` enforces
this for agents; enforce it for humans with branch protection on your repo host.

## Two guardrails worth stealing

- **Claims gate:** every promise on a page must exist in `1-Context/Product-Truth/` first.
- **Design system:** once you have one, write it down (tokens, type, components) and tell
  agents to reuse it — that's how the site stays coherent when many hands ship it.
