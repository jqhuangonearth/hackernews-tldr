# HN week 18: Ai

> **TLDR:** Five high-scoring Hacker News stories for Apr 27 to May 3, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-04-27 through 2026-05-03  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Ghostty is leaving GitHub

3521 points and 1051 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47939579).

[Read the linked source](https://mitchellh.com/writing/ghostty-leaving-github).

Top comment signal:

- 416 replies. [mitchellh's comment](https://news.ycombinator.com/item?id=47939809) starts: "I know this is ridiculously dramatic, but its the truth: I actually cried writing this blog post (tears hit my keyboard, I'm."
- 92 replies. [tedivm's comment](https://news.ycombinator.com/item?id=47939743) starts: "It really has been remarkable watching GitHub just crumble as an organization. There's a lot of discussion about why: the switch from."

### 2. Zed 1.0

2153 points and 690 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47949027).

[Read the linked source](https://zed.dev/blog/zed-1-0).

Top comment signal:

- 118 replies. [Meekro's comment](https://news.ycombinator.com/item?id=47949512) starts: "I really want to like Zed because they've clearly put so much work into it, but so far I've been sticking with."
- 78 replies. [jorgeleo's comment](https://news.ycombinator.com/item?id=47953501) starts: "I was all for trying it until I saw this in the License Agreement: "4.1. Zed's Use of Customer Data Customer hereby."

### 3. Your phone is about to stop being yours

1702 points and 889 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47935853).

[Read the linked source](https://keepandroidopen.org/en/).

Top comment signal:

- 206 replies. [pngwen's comment](https://news.ycombinator.com/item?id=47936881) starts: "This change has served me well! I have been a Mac OS X users for years who used an android phone. As."
- 70 replies. [NDlurker's comment](https://news.ycombinator.com/item?id=47936589) starts: ">Android's openness was never just a feature. It was the promise that distinguished it from iPhone. Millions chose Android for exactly that."

### 4. VS Code inserting 'Co-Authored-by Copilot' into commits regardless of usage

1513 points and 850 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47989883).

[Read the linked source](https://github.com/microsoft/vscode/pull/310226).

Top comment signal:

- 277 replies. [rsynnott's comment](https://news.ycombinator.com/item?id=47990516) starts: "One fascinating thing about the whole AI phenomenon is how incredibly hostile it is to _standards_. Whether something works properly, or is."
- 156 replies. [dmitriv's comment](https://news.ycombinator.com/item?id=47991835) starts: "I am the person who approved this PR and would like to acknowledge and apologize for the mistake of turning this feature."

### 5. Copy Fail

1491 points and 516 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47952181).

[Read the linked source](https://copy.fail/).

Top comment signal:

- 85 replies. [ebiggers's comment](https://news.ycombinator.com/item?id=47956312) starts: "As someone who works on the Linux kernel's cryptography code, the regularly occurring AF_ALG exploits are really frustrating. AF_ALG, which was added."
- 41 replies. [smlacy's comment](https://news.ycombinator.com/item?id=47953244) starts: "The fetishism of "byte count" (here, as "732 byte python script") needs to stop, especially when in a context like this where."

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
