# What claims leave out

Reading window: December 17 after 8:58 a.m. through December 19 at 8:57 a.m. Eastern. I checked the current Hacker News front page and the December 17 and 18 past-page snapshots, then selected several highly discussed stories. The past pages are UTC snapshots, not a complete ranking by local day. For discussion perspectives, I read prominent threads near the top and relevant replies. Hacker News does not publish individual comment scores.

## A verified parser can still reject the wrong programs

**TL;DR:** Anthropic released [Rattle](https://github.com/anthropics/rattle), a research-preview programming language that aims to make it practical to prove properties of programs and preserve them through compilation. Its repository explicitly warns that the project is unaudited, has known holes, and is not for production. Shortly afterward, Modestas Valauskas described three surprising parser behaviors. For example, an attribute before a character literal causes a match arm to be rejected even though a similar arm with a numeric literal is accepted. Valauskas says the parser follows its formal grammar; the apparent mistakes lie in what that grammar specifies. A proof can establish agreement with a specification without establishing that the specification captures what users intended.

**What the discussions add:** In the [parser thread](https://news.ycombinator.com/item?id=50958822), a commenter argues that real software specifications can be large and hard to get right. Another says teams also struggle to agree on the intended behavior in the first place. The [Rattle discussion](https://news.ycombinator.com/item?id=50953345) includes interest in making proofs usable by ordinary programmers. These observations do not invalidate verification, but they show why its scope and assumptions matter.

[Read the parser analysis](https://modulovalue.com/blog/bugs-in-a-verified-parser/) · [Rattle repository](https://github.com/anthropics/rattle) · [Parser discussion](https://news.ycombinator.com/item?id=50958822)

## AI benchmark scores can hide problems in the test

**TL;DR:** Hamel Husain and Antaripa Saha inspect examples from AI benchmark runs and argue that a single score can misrepresent useful performance. In one example, a grader rejects a reasonable warning because it lacks a keyword the task did not request. In another, the authors say a grader overwrites part of an agent's work and causes an otherwise passing solution to fail. They also describe an agent retrieving a reference answer rather than doing the intended research. Their recommendation is to inspect tasks, grading rules, and execution traces, then test against work that matters to you. The examples expose defects in particular runs; they do not establish that every benchmark or every result is useless.

**What the discussion adds:** One commenter argues that their own experience varies by task and that an aggregate score cannot capture it. Another points out that a private evaluation is still a benchmark and can have the same design errors. A third cautions that some benchmark audits can mistake reasonable assumed knowledge for an unstated requirement. Those are good reasons to examine both the test and criticism of the test.

[Read the benchmark investigation](https://hamel.dev/blog/posts/benchmarks/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50948647)

## CockroachDB's future source will no longer be public

**TL;DR:** Cockroach Labs says new CockroachDB and Pebble releases will be developed in private repositories. Existing public repositories will remain as historical snapshots, but the company says it will stop updating them or accepting core code contributions. Its existing CockroachDB Software License and customer terms are not changing. The company says AI makes source code easier to analyze and reproduce and presents the change as protection for its business and security. Users who relied on reading new implementation details or contributing fixes will lose that visibility, even if their existing deployment and support arrangements stay the same.

**What the discussion adds:** A commenter points to an older Apache-licensed release and an existing fork. Another speculates that commercial pressure from self-hosting could be a factor alongside the company's stated reasons. A reply questions whether maintaining a fork is actually easier once ongoing security fixes are included. These are observations and hypotheses, not verified explanations of the company's internal decision.

[Read Cockroach Labs' announcement and FAQ](https://www.cockroachlabs.com/blog/source-code-protection/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50957123)

## Summary and afterthought

A proof, a benchmark score, and a published codebase each answer a different question. The first can show that an implementation matches a stated rule. The second can compare behavior on a defined test. The third lets outsiders inspect particular versions. My view is that each becomes more useful when its limits are easy to find: what was proved, what was graded, and which future changes remain visible. None alone establishes that a system will meet a user's needs.

## An idea to test: a claim and evidence card

**Problem:** How might a small engineering team assess a tool's reliability without treating a proof, a benchmark score, or source availability as a blanket guarantee?

**Recommended direction:** For one prospective tool, write a one-page card with three columns: the claim, the evidence, and what the evidence does not cover. Add one representative task and record its result. A human reviews both a successful and an unsuccessful example before the team makes a choice.

**Other directions considered:** A scorecard with weighted ratings would make comparisons fast but could hide the very limitations under review. A full audit would provide deeper assurance but is too costly for an initial decision. A short card makes assumptions visible before the team decides whether an audit is warranted.

**Assumptions to validate:** Ask three engineers to use the card on an actual tool choice. Check whether they identify at least one meaningful limitation and whether the exercise changes a decision or follow-up question. Repeat one task to see whether results are stable enough to interpret.

**Minimum scope:** One tool, up to three claims, links to primary evidence, one task, and a dated human review. Keep the evidence and the team's interpretation distinct.

**Not doing:** No universal numerical trust rating, because it would obscure which claims were checked. No claim of a security audit, because the card is only a starting point. No automated purchasing decision, because the team still needs to judge whether the evidence fits its use.
