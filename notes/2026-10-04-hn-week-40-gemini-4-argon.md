# HN week 40: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Sep 28 to Oct 4, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-09-28 through 2026-10-04  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Gemini 4 Argon

1705 points and 1199 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49913571).

[Read the linked source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/).

Top comment signal:

- 329 replies. [nickysielicki's comment](https://news.ycombinator.com/item?id=49913802) starts: "The important take away here: the leapfrogging we’ve seen this year doesn’t seem to be a temporary thing. The famous theory of."
- 217 replies. [taylorfinley's comment](https://news.ycombinator.com/item?id=49913755) starts: "Ten days ago I had an experience with Gemini 3.8 flash that made me wonder if I was being routed to a."

### 2. Pi 1.0

1689 points and 610 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49926069).

[Read the linked source](https://earendil.com/posts/pi-1-0/).

Top comment signal:

- 116 replies. [wasting_time's comment](https://news.ycombinator.com/item?id=49926247) starts: "So, how are people actually using Pi? Here I am with Claude Code and Codex in a terminal like a caveman.."
- 116 replies. [julesrms's comment](https://news.ycombinator.com/item?id=49932278) starts: "Every few weeks Pi hits #1 here and I quietly grumble "mine does that too, but with lovely graphics.", so I'm saying."

### 3. Owed a billion dollars in Nvidia stock

1092 points and 459 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49872723).

[Read the linked source](https://colo.to/nvidia-stock-narrative.html).

Top comment signal:

- 98 replies. [Eric_Gullichsen's comment](https://news.ycombinator.com/item?id=49873282) starts: "Author here. Thanks for all the comments, I've been hesitant to post this to the court of public opinion, yet curiosity about."
- 51 replies. [klausa's comment](https://news.ycombinator.com/item?id=49874957) starts: "I feel like I'm going crazy reading the comments, and I guess, big props to the author for writing this in a."

### 4. GPT 6.1 Sol: Near-Astra intelligence for a fifth of the price

1067 points and 955 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49896586).

[Read the linked source](https://openai.com/index/introducing-gpt-6-1-sol/).

Top comment signal:

- 221 replies. [proxysna's comment](https://news.ycombinator.com/item?id=49898356) starts: "I am yet to spend $200 on deepseek this year. Not sure what kind of usage can justify $200/month of either openai."
- 102 replies. [gradus_ad's comment](https://news.ycombinator.com/item?id=49896666) starts: "Ominous for the industry and investors that token price is becoming the main battleground. Could be Anthropic's rationale for IPOing this year.."

### 5. Tell HN: Bob Cringely has died

947 points and 222 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=49949438).

Top comment signal:

- 24 replies. [tjansen's comment](https://news.ycombinator.com/item?id=49952084) starts: "Damn. I've loved Bob and his writings ever since I read Accidental Empires as a kid. He went through some crazy shit."
- 16 replies. [havaloc's comment](https://news.ycombinator.com/item?id=49949828) starts: "When searching to verify the veracity of this, this post made me laugh: https://www.cringely.com/2020/01/23/not-dead-yet-what-bob-cr... (Circa 2020).."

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
