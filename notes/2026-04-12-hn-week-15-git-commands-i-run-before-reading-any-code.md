# HN week 15: Ai

> **TLDR:** Five high-scoring Hacker News stories for Apr 6 to Apr 12, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-04-06 through 2026-04-12  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Git commands I run before reading any code

2338 points and 509 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47687273).

[Read the linked source](https://piechowski.io/post/git-commands-before-reading-code/).

Top comment signal:

- 136 replies. [pzmarzly's comment](https://news.ycombinator.com/item?id=47688065) starts: "Jujutsu equivalents, if anyone is curious: What Changes the Most jj log --no-graph -r 'ancestors(trunk()) & committer_date(after:"1 year ago")' \ -T 'self.diff().files().map(|f|."
- 102 replies. [bsuvc's comment](https://news.ycombinator.com/item?id=47689190) starts: "I love how the author thinks developers write commit messages. All joking aside, it really is a chronic problem in the corporate."

### 2. Sam Altman may control our future – can he be trusted?

2202 points and 916 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47659135).

[Read the linked source](https://www.newyorker.com/magazine/2026/04/13/sam-altman-may-control-our-future-can-he-be-trusted).

Top comment signal:

- 257 replies. [ronanfarrow's comment](https://news.ycombinator.com/item?id=47660332) starts: "Ronan Farrow here. Andrew Marantz and I spent 18 months on this investigation. Happy to answer questions about the reporting.."
- 41 replies. [arionhardison's comment](https://news.ycombinator.com/item?id=47667992) starts: "Hi @ronanfarrow — I have only had one interaction with Sam Altman in person, and I was advised to keep it to."

### 3. I ported Mac OS X to the Nintendo Wii

1924 points and 328 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47691730).

[Read the linked source](https://bryankeller.github.io/2026/04/08/porting-mac-os-x-nintendo-wii.html).

Top comment signal:

- 55 replies. [NetOpWibby's comment](https://news.ycombinator.com/item?id=47692582) starts: "Before figuring out how to tackle this project, I needed to know whether it would even be possible. According to a 2021."
- 34 replies. [guyzero's comment](https://news.ycombinator.com/item?id=47692465) starts: "In addition to the incredible engineering work here the OP casually flexes by showing the development happening _in an economy class airplane."

### 4. Project Glasswing: Securing critical software for the AI era

1541 points and 836 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47679121).

[Read the linked source](https://www.anthropic.com/glasswing).

Top comment signal:

- 116 replies. [ofjcihen's comment](https://news.ycombinator.com/item?id=47685285) starts: "I’m sure the new model is a step above the old one but I can’t be the only person who’s getting tired."
- 96 replies. [redfloatplane's comment](https://news.ycombinator.com/item?id=47679406) starts: "The system card for Claude Mythos (PDF): https://www-cdn.anthropic.com/53566bf5440a10affd749724787c89... Interesting to see that they will not be releasing Mythos generally. [edit: Mythos Preview."

### 5. EFF is leaving X

1427 points and 1316 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47706268).

[Read the linked source](https://www.eff.org/deeplinks/2026/04/eff-leaving-x).

Top comment signal:

- 119 replies. [Brendinooo's comment](https://news.ycombinator.com/item?id=47706557) starts: "That statement pretty clearly shows that they have certain ideological concerns that they value more highly than the kind of stuff we."
- 102 replies. [davidw's comment](https://news.ycombinator.com/item?id=47707038) starts: "My grandparents were pretty WASPy, conservative people who lived in northern Idaho. And they hated the white supremacist/neonazi groups up there with."

## Summary

The week's attention clustered around ai, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.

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
