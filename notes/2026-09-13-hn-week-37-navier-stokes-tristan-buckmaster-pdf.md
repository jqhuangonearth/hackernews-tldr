# HN week 37: Ai

> **TLDR:** Five high-scoring Hacker News stories for Sep 7 to Sep 13, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-09-07 through 2026-09-13  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Navier-Stokes – Tristan Buckmaster [pdf]

2054 points and 827 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49605915).

[Read the linked source](https://cims.nyu.edu/~tristanb/statement.pdf).

Top comment signal:

- 288 replies. [n2d4's comment](https://news.ycombinator.com/item?id=49607239) starts: "Drama/accusation summary: - Aug 15th: Tristan Buckmaster & Levent Alpöge make progress on a few important math problems, "finite-time blowup with smooth."
- 87 replies. [mayakacz's comment](https://news.ycombinator.com/item?id=49606404) starts: "I'm not one to comment often but this really pisses me off. OpenAI looked at user data, stole world class researchers' work,."

### 2. iPhone Duo

1485 points and 2545 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49630931).

[Read the linked source](https://www.apple.com/iphone-duo/).

Top comment signal:

- 211 replies. [hbarka's comment](https://news.ycombinator.com/item?id=49633379) starts: "There’s a standard for paper sizes called the ISO 216 international standard, aka A-series paper sizes. You may be familiar with it."
- 201 replies. [ksec's comment](https://news.ycombinator.com/item?id=49632516) starts: "I think the Duo looks great. And from the few hands on video I have seen I think the Apple presentation actually."

### 3. On the Navier–Stokes Millennium Prize Problem

1346 points and 1137 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49613262).

[Read the linked source](https://openai.com/index/navier-stokes-solution/).

Top comment signal:

- 177 replies. [arctic-true's comment](https://news.ycombinator.com/item?id=49613569) starts: "Buried under the drama is the fact that OpenAI is claiming that an internal model they’ve been training for less than two."
- 155 replies. [dorjoycb's comment](https://news.ycombinator.com/item?id=49613457) starts: "It seems like some other mathematicians (not affiliated with openAI) have also (or close to) done this. A statement was posted about."

### 4. Shopify is moving from React Native back to Swift and Kotlin

1275 points and 957 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49643982).

[Read the linked source](https://shopify.engineering/back-to-native).

Top comment signal:

- 158 replies. [atonse's comment](https://news.ycombinator.com/item?id=49644503) starts: "We did the same thing - had 90% of it overnight. Then spent a few days in the background tweaking for polish.."
- 144 replies. [sashank_1509's comment](https://news.ycombinator.com/item?id=49653269) starts: "Numbers from GPT Astra - Shopify has 3000 engineers as of 2026 - Google Chrome when released in 2008 conservatively had ~."

### 5. A misalignment of AI in mathematics

1242 points and 1215 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49662371).

[Read the linked source](https://mathandai.org/).

Top comment signal:

- 308 replies. [tmhn2's comment](https://news.ycombinator.com/item?id=49664047) starts: "As a mathematician maybe I am a little more optimistic than this declaration. I am thinking of Mochizuki's abc conjecture: He worked."
- 129 replies. [jeremysalwen's comment](https://news.ycombinator.com/item?id=49663236) starts: "To me it doesn't seem like what AI has destroyed is the ability for mathematicians to develop understanding and share it with."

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
