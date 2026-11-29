# HN week 14: Browser

> **TLDR:** Five high-scoring Hacker News stories for Mar 30 to Apr 5, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-03-30 through 2026-04-05  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Claude Code's source code has been leaked via a map file in their NPM registry

2095 points and 1022 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47584540).

[Read the linked source](https://twitter.com/Fried_rice/status/2038894956459290963).

Top comment signal:

- 181 replies. [bkryza's comment](https://news.ycombinator.com/item?id=47585326) starts: "They have an interesting regex for detecting negative sentiment in users prompt which is then logged (explicit content): https://github.com/chatgptprojects/claude-code/blob/642c7f94... I guess these."
- 142 replies. [BoppreH's comment](https://news.ycombinator.com/item?id=47585596) starts: "Undercover mode also pretends to be human, which I'm less ok with: https://github.com/chatgptprojects/claude-code/blob/642c7f94...."

### 2. Axios compromised on NPM – Malicious versions drop remote access trojan

1934 points and 807 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47582220).

[Read the linked source](https://www.stepsecurity.io/blog/axios-compromised-on-npm-malicious-versions-drop-remote-access-trojan).

Top comment signal:

- 164 replies. [postalcoder's comment](https://news.ycombinator.com/item?id=47582632) starts: "PSA: npm/bun/pnpm/uv now all support setting a minimum release age for packages. I also have `ignore-scripts=true` in my ~/.npmrc. Based on the."
- 163 replies. [bob1029's comment](https://news.ycombinator.com/item?id=47584459) starts: ""Batteries included" ecosystems are the only persistent solution to the package manager problem. If your first party tooling contains all the functionality."

### 3. LinkedIn is searching your browser extensions

1897 points and 770 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47613981).

[Read the linked source](https://browsergate.eu/).

Top comment signal:

- 425 replies. [haswell's comment](https://news.ycombinator.com/item?id=47614309) starts: "The headline seems pretty misleading. Here’s what seems to actually be going on: > Every time you open LinkedIn in a Chrome-based."
- 33 replies. [andersonpico's comment](https://news.ycombinator.com/item?id=47614288) starts: "this is a massive violation of trust > The scan doesn’t just look for LinkedIn-related tools. It identifies whether you use an."

### 4. Google releases Gemma 4 open models

1812 points and 474 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47616361).

[Read the linked source](https://deepmind.google/models/gemma/gemma-4/).

Top comment signal:

- 81 replies. [canyon289's comment](https://news.ycombinator.com/item?id=47617137) starts: "Hi all! I work on the Gemma team, one of many as this one was a bigger effort given it was a."
- 78 replies. [danielhanchen's comment](https://news.ycombinator.com/item?id=47616439) starts: "Thinking / reasoning + multimodal + tool calling. We made some quants at https://huggingface.co/collections/unsloth/gemma-4 for folks to run them - they work."

### 5. Copilot edited an ad into my PR

1606 points and 643 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47570269).

[Read the linked source](https://notes.zachmanson.com/copilot-edited-an-ad-into-my-pr/).

Top comment signal:

- 102 replies. [timrogers's comment](https://news.ycombinator.com/item?id=47573233) starts: "Tim from the Copilot coding agent team here. We've now disabled these tips in pull requests created by or touched by Copilot,."
- 94 replies. [plastic041's comment](https://news.ycombinator.com/item?id=47571336) starts: "This "ad" is not exactly new. Looks like MS thinks it's a "tip" rather than an ad. I don't know if Raycast."

## Summary

The week's attention clustered around browser, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.

## Afterthought

High scores measure attention, not correctness. The strongest comments are valuable because they name the constraint that a post leaves implicit. Treat the post as a proposal and the comment thread as an adversarial review before you adopt its conclusion.

## An idea worth testing

### Problem statement

How might we turn fast-moving technical discussions into a small weekly decision record that a builder can use later?

### Recommended direction

Keep a five-story reading note with links to the source and the dissent that changes the decision. Write one concrete conclusion for each week. Do not try to predict the market or score every comment.

### Assumptions to validate

- [ ] Readers return to a short decision record more often than to a saved-link list. Test this by revisiting five notes after a month.
- [ ] The most discussed comments contain useful constraints. Compare them with a random comment sample.
- [ ] Five stories leave enough room for judgment. Track whether a sixth story repeatedly feels necessary.

### Minimum scope

One Markdown file per week. Include the original discussion, one linked source when available, two high-scoring comments per story, a summary, and an afterthought.

### Not doing

- A universal ranking system. Hacker News already provides the attention signal.
- A full transcript of comments. The links preserve the primary record.
- A recommendation for every story. A good note can end with uncertainty.

## References

- [Hacker News front page](https://news.ycombinator.com/)
- [Hacker News Algolia API](https://hn.algolia.com/api)
