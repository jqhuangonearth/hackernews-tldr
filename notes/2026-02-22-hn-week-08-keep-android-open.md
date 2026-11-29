# HN week 08: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Feb 16 to Feb 22, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-02-16 through 2026-02-22  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Keep Android Open

2258 points and 737 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47091419).

[Read the linked source](https://f-droid.org/2026/02/20/twif.html).

Top comment signal:

- 285 replies. [fermigier's comment](https://news.ycombinator.com/item?id=47092304) starts: "It is a disgrace how Google has managed this situation. To recap the storyline, as far as I understand it: last August,."
- 106 replies. [tadfisher's comment](https://news.ycombinator.com/item?id=47091612) starts: "Just to put out what Google actually said in their blog post [0]: > We appreciate the community's engagement and have heard."

### 2. I built Timeframe, our family e-paper dashboard

1616 points and 369 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47113728).

[Read the linked source](https://hawksley.org/2026/02/17/timeframe.html).

Top comment signal:

- 71 replies. [NikxDa's comment](https://news.ycombinator.com/item?id=47114207) starts: "This is super cool, and I wish something like this existed at my place, as it enables information sharing without the need."
- 67 replies. [AuthAuth's comment](https://news.ycombinator.com/item?id=47114448) starts: "This is awesome but I still find it funny that he said he wants a healthy relationship with technology then goes and."

### 3. Trump's global tariffs struck down by US Supreme Court

1527 points and 1291 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47089213).

[Read the linked source](https://www.bbc.com/news/live/c0l9r67drg7t).

Top comment signal:

- 272 replies. [edot's comment](https://news.ycombinator.com/item?id=47089443) starts: "Howard Lutnick and his sons are surely happy about this. It’s almost like Howard Lutnick, the Secretary of Commerce , knew this."
- 185 replies. [apexalpha's comment](https://news.ycombinator.com/item?id=47089822) starts: "It's odd to me that something as fundamental as 'can the President unilaterally impose tariffs on any country he wants anytime he."

### 4. I want to wash my car. The car wash is 50 meters away. Should I walk or drive?

1516 points and 949 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47031580).

[Read the linked source](https://mastodon.world/@knowmadd/116072773118828295).

Top comment signal:

- 367 replies. [prasoonds's comment](https://news.ycombinator.com/item?id=47031882) starts: "I've used LLMs enough that I have a good sense of their _edges_ of intelligence. I had assumed that reasoning models should."
- 46 replies. [jaccola's comment](https://news.ycombinator.com/item?id=47031796) starts: "All of the latest models I've tried actually pass this test. What I found interesting was all of the success cases were."

### 5. Facebook is cooked

1513 points and 847 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=47091748).

[Read the linked source](https://pilk.website/3/facebook-is-absolutely-cooked).

Top comment signal:

- 119 replies. [mbo's comment](https://news.ycombinator.com/item?id=47093428) starts: "My mother is an international flight attendant in her 60s. I recently caught a glimpse of her Facebook and I was shocked."
- 114 replies. [shirro's comment](https://news.ycombinator.com/item?id=47095090) starts: "The algorithm has been given a job todo. First priority on any platform is engagement and a well functioning, complete human being."

## Summary

The week's attention clustered around engineering judgment, but the comments rewarded evidence over novelty. The useful test is whether a claim survives contact with operating cost, maintenance, and the experience of people who have used the tool or idea for years.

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
