# HN week 47: Ai

> **TLDR:** Five high-scoring Hacker News stories for Nov 16 to Nov 22, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-11-16 through 2026-11-22  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Levent Alpöge claims proof of the Generalized Riemann Hypothesis [pdf]

2935 points and 2131 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50574968).

[Read the linked source](https://alpo.ge/remark.pdf).

Top comment signal:

- 283 replies. [xianshou's comment](https://news.ycombinator.com/item?id=50575281) starts: "This is Levent Alpöge ( https://en.wikipedia.org/wiki/Levent_Alp%C3%B6ge ), a supremely qualified mathematician and one of the best in the world at guiding AI."
- 243 replies. [yewenjie's comment](https://news.ycombinator.com/item?id=50575797) starts: "I know this thread will be full of people in denial about full recursive self-improvement / intelligence explosion / superintelligence (the original."

### 2. Hurried Announcement: Alessandro Masullo GRH

2454 points and 1227 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50579568).

[Read the linked source](https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/).

Top comment signal:

- 241 replies. [Aurornis's comment](https://news.ycombinator.com/item?id=50581412) starts: "The manuscript claims he has been working on this problem for 12 years. I can only imagine the feelings that must have."
- 165 replies. [kyykky's comment](https://news.ycombinator.com/item?id=50585878) starts: "While ago, there used to be a world where a person, with large enough brain capacity, could earn a living simply by."

### 3. Carnegie Mellon is putting computer science courses on YouTube for free

2390 points and 334 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50522980).

[Read the linked source](https://www.cs.cmu.edu/learn/).

Top comment signal:

- 176 replies. [pcompeau's comment](https://news.ycombinator.com/item?id=50523040) starts: "Hi! I'm Phillip Compeau, I teach in Carnegie Mellon's Griffin School of Computer Science, and I run CS Learn, which launched today.."
- 63 replies. [JSR_FDED's comment](https://news.ycombinator.com/item?id=50524935) starts: "To those asking why this is still valuable in the age of AI? If you learn the fundamentals properly, then AI will."

### 4. Unauthenticated remote code execution in Nginx

1521 points and 649 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50547374).

[Read the linked source](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities).

Top comment signal:

- 142 replies. [fn-mote's comment](https://news.ycombinator.com/item?id=50548180) starts: "AI is burning down the internet. This is insane. Are we going to discover in a year that every server online this."
- 122 replies. [black3r's comment](https://news.ycombinator.com/item?id=50548510) starts: "The bug was apparently fixed in open source repo a week earlier, this could've been abused by anyone smart enough to monitor."

### 5. Inkling 2 Mini

1488 points and 297 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50581260).

[Read the linked source](https://thinkingmachines.ai/news/inkling-2-mini/).

Top comment signal:

- 68 replies. [montroser's comment](https://news.ycombinator.com/item?id=50581726) starts: "This is bonkers good if these benchmarks hold up in real-world scenarios. To be at the level of Qwen3.8-27B with a looped."
- 23 replies. [lilytweed's comment](https://news.ycombinator.com/item?id=50582638) starts: "Whoa, not just a model that acknowledges and embraces using a looped architecture (GPT Astra 6+ and Sol 6.1+ are only [heavily]."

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
