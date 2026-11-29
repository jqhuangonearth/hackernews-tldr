# HN week 25: Ai

> **TLDR:** Five high-scoring Hacker News stories for Jun 15 to Jun 21, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-06-15 through 2026-06-21  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. A backdoor in a LinkedIn job offer

1614 points and 304 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48546294).

[Read the linked source](https://roman.pt/posts/linkedin-backdoor/).

Top comment signal:

- 72 replies. [wxw's comment](https://news.ycombinator.com/item?id=48546825) starts: "> a recruiter at a small crypto startup [...] she described a broken proof-of-concept they needed a lead engineer for, and then."
- 63 replies. [jmward01's comment](https://news.ycombinator.com/item?id=48546712) starts: "So, this is a crime right? Why isn't there a well known '911' for cybercrime to report things like this to and."

### 2. Running local models is good now

1596 points and 608 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48555993).

[Read the linked source](https://vickiboykis.com/2026/06/15/running-local-models-is-good-now/).

Top comment signal:

- 206 replies. [c0rruptbytes's comment](https://news.ycombinator.com/item?id=48557467) starts: "I don't know about good, I use a lot of local models and they're still pretty painful to run locally You have."
- 100 replies. [hypfer's comment](https://news.ycombinator.com/item?id=48556741) starts: "After having been a happy user of Qwen3.6-27B for a few weeks, due to being away from the hardware, I'm currently forced."

### 3. Iroh 1.0

1398 points and 462 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48542480).

[Read the linked source](https://www.iroh.computer/blog/v1).

Top comment signal:

- 77 replies. [Thaxll's comment](https://news.ycombinator.com/item?id=48543369) starts: "I don't understand the problem its trying to solve in the first place, IP works just fine, such as DNS. There is."
- 72 replies. [apitman's comment](https://news.ycombinator.com/item?id=48546782) starts: "If you're new to Iroh, my mental model is roughly "Tailscale at the application layer instead of the network layer". If your."

### 4. Midjourney Medical

1377 points and 878 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48579650).

[Read the linked source](https://www.midjourney.com/medical/blogpost).

Top comment signal:

- 147 replies. [tgsovlerkhgsel's comment](https://news.ycombinator.com/item?id=48580724) starts: "I think a lot of medical diagnosis could be solved with mass data collection if it was cheap enough. Right now, blood."
- 71 replies. [jmhmd's comment](https://news.ycombinator.com/item?id=48584483) starts: "Some initial thoughts as a practicing radiologist: - This looks really cool and I hope they keep innovating on this. I love."

### 5. Ask HN: Has anyone replaced Claude/GPT with a local model for daily coding?

1318 points and 563 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=48542100).

Top comment signal:

- 156 replies. [Greenpants's comment](https://news.ycombinator.com/item?id=48545304) starts: "I have! I care about data privacy and LLMs being free. I'm using the Pi coding harness but containerized and sandboxed, to."
- 58 replies. [horsawlarway's comment](https://news.ycombinator.com/item?id=48544680) starts: "For personal use, yes. I replaced a $100/m subscription to claude in favor of running pi harness pointed at unsloth studio, using."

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
