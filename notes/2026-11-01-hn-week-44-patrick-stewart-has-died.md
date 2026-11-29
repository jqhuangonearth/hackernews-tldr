# HN week 44: Engineering judgment

> **TLDR:** Five high-scoring Hacker News stories for Oct 26 to Nov 1, with the comments that shaped the practical case for and against them.

**Coverage:** 2026-10-26 through 2026-11-01  
**Method:** Ranked by Hacker News points, with comment count as the tie-breaker. Hacker News does not publish comment scores, so comments are ranked by replies.

## What drew attention

### 1. Patrick Stewart has died

3314 points and 769 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50294702).

[Read the linked source](https://www.nytimes.com/2026/10/29/arts/television/patrick-stewart-dead.html).

Top comment signal:

- 319 replies. [halflife's comment](https://news.ycombinator.com/item?id=50294990) starts: "Watching him in Star Trek TNG made me reevaluate how management of people should be done, his character was assertive but compassionate.."
- 25 replies. [baron3dl's comment](https://news.ycombinator.com/item?id=50294906) starts: "I'm so saddened by this news, I still watch TNG regularly. Separately, I'm also kind of blown away that Captain Kirk outlived."

### 2. HackerTube: YouTube built from videos recommended by HN

2895 points and 646 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50319510).

[Read the linked source](https://karpathy.bearblog.dev/hacker-tube/).

Top comment signal:

- 78 replies. [murm's comment](https://news.ycombinator.com/item?id=50320462) starts: "It's so refreshing browsing this compared to YouTube, it feels like I don't have to constantly be on high alert at being."
- 20 replies. [theptip's comment](https://news.ycombinator.com/item?id=50327005) starts: "I think there is a massive opportunity for this kind of feed disaggregation. Used to be the recommender and indexing of content."

### 3. Show HN: HackerBooks – HackerTube, but for books mentioned on HN

1870 points and 308 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50326821).

[Read the linked source](https://hackerbooks.org).

Top comment signal:

- 19 replies. [sarreph's comment](https://news.ycombinator.com/item?id=50336411) starts: "On the subject of reading (since the 'decline' in literacy is being raised in this thread) -- especially if you haven't read."
- 14 replies. [irisflower95's comment](https://news.ycombinator.com/item?id=50335269) starts: "We are talking less about books now. The number of book mentions in the site peaked in 2022 and has been decreasing."

### 4. Binance-hacker-1029 – $5.6B stolen from Binance

1764 points and 1269 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50296470).

[Read the linked source](https://arkm.com/explorer/entity/21a94755-f604-45e5-9501-6542e23005e8).

Top comment signal:

- 260 replies. [Tiberium's comment](https://news.ycombinator.com/item?id=50296587) starts: "About $2.4 billion out of this is already frozen by Circle and Tether. Some of the big ones: - 971.15M USDT (Ethereum):."
- 84 replies. [madradavid's comment](https://news.ycombinator.com/item?id=50300610) starts: "Looks like a DevOps guy is going to take the blame for this: "Binance's initial investigation suggests that the security incident may."

### 5. We're releasing the weights of Mistral Large 4

1732 points and 441 comments. [Read the Hacker News discussion](https://news.ycombinator.com/item?id=50289418).

[Read the linked source](https://mistral.ai/news/mistral-large-4-oss/).

Top comment signal:

- 186 replies. [maxloh's comment](https://news.ycombinator.com/item?id=50290476) starts: "> 2. If the Licensee or any of its affiliates operates a Model as a Service business, the Licensee must enter into."
- 40 replies. [rcr-anti's comment](https://news.ycombinator.com/item?id=50289652) starts: "It's not open weight, it's weights available as they use a modified MIT license that is not OSI. It's the common "if."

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
