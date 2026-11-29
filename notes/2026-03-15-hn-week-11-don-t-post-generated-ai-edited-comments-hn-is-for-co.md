# HN week 11: Ai

> **TLDR:** Five high-scoring Hacker News stories for Mar 9 to Mar 15, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-03-09 through 2026-03-15  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Don't post generated/AI-edited comments. HN is for conversation between humans

4229 points and 1668 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47340079).

[Read the linked source](https://news.ycombinator.com/newsguidelines.html#generated).

Top comment signal:

- 146 replies. [uni_baconcat's comment](https://news.ycombinator.com/item?id=47346032) starts: "For quite a while, I like use LLM to refine and fix my grammar issue, but my colleagues and professors reminds me."
- 126 replies. [Someone1234's comment](https://news.ycombinator.com/item?id=47340603) starts: ""AI-edited comments" is a very interesting one. Where is the line between a spelling/grammar/tone checker like Grammarly, that at minimum use N-Grams."

### 2. Tony Hoare has died

2043 points and 268 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47324054).

[Read the linked source](https://blog.computationalcomplexity.org/2026/03/tony-hoare-1934-2026.html).

Top comment signal:

- 37 replies. [arch_deluxe's comment](https://news.ycombinator.com/item?id=47324179) starts: "One of the greats. Invented quicksort and concurrent sequential processes. I always looked up to him because he also seemed very humble.."
- 33 replies. [srean's comment](https://news.ycombinator.com/item?id=47325228) starts: "As Dijkstra was preparing for his end of life, organizing his documents and correspondence became an important task. Cancer had snuck up."

### 3. Shall I implement it? No

1563 points and 564 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47357042).

[Read the linked source](https://gist.github.com/bretonium/291f4388e2de89a43b25c135b44e41f0).

Top comment signal:

- 112 replies. [inerte's comment](https://news.ycombinator.com/item?id=47358247) starts: "Codex has always been better at following agents.md and prompts more, but I would say in the last 3 months both Claude."
- 42 replies. [dostick's comment](https://news.ycombinator.com/item?id=47358725) starts: "Its gotten so bad that Claude will pretend in 10 of 10 cases that task is done/on screenshot bug is fixed, it."

### 4. Can I run AI locally?

1520 points and 353 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47363754).

[Read the linked source](https://www.canirun.ai/).

Top comment signal:

- 84 replies. [mark_l_watson's comment](https://news.ycombinator.com/item?id=47367770) starts: "I have spent a HUGE amount of time the last two years experimenting with local models. A few lessons learned: 1. small."
- 12 replies. [twampss's comment](https://news.ycombinator.com/item?id=47366487) starts: "Is this just llmfit but a web version of it? https://github.com/AlexsJones/llmfit."

### 5. Malus – Clean Room as a Service

1433 points and 531 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47350424).

[Read the linked source](https://malus.sh).

Top comment signal:

- 171 replies. [jerf's comment](https://news.ycombinator.com/item?id=47352848) starts: "An interesting aspect of this, especially their blog post ( https://malus.sh/blog.html ), is that it acknowledges a strain in our legal system."
- 33 replies. [utopiah's comment](https://news.ycombinator.com/item?id=47353349) starts: "Don't believe in hell but I were I hope they'd be a special place for them. It's like... revert patent troll? I'm."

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
