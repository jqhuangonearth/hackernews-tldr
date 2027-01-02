# Choosing the right problem

Reading window: December 31 after approximately 9:11 a.m. Eastern through January 2 at approximately 8:56 a.m. Eastern. I checked the current Hacker News front page and the December 31 and January 1 past-page snapshots, then selected three popular discussions. Past pages are UTC snapshots, not definitive rankings by local day. I read prominent comments and replies. Hacker News does not publish individual comment scores.

## Localhost can have subdomains

**TL;DR:** Michal Charemza describes using names such as `app.localhost` for local web development instead of adding each name to a hosts file. Separate local names can make it easier to work on applications that expect distinct hostnames. The article says browsers treat these names as potentially trustworthy even over HTTP. Behavior can differ across resolvers and tools, so check the actual development environment before relying on it.

**What the discussion adds:** One commenter points out that cookies are not isolated by port, so separate applications on different `localhost` ports can interfere with each other. Replies distinguish cookie scope from the browser's origin rules and discuss platform differences. Distinct names can help organize local testing, but cookie attributes still matter.

[Read Charemza's note](https://charemza.name/blog/posts/development/tips/subdomains-of-localhost/) · [Hacker News discussion](https://news.ycombinator.com/item?id=51146184)

## Faster software production still needs a customer

**TL;DR:** Jason Gorman argues that cheaper, faster software creation may not produce proportional demand. He points to app-store data as a reason to ask whether users' limited time and attention are the real constraint, and encourages teams to investigate unmet needs before building. App-store downloads cover only part of software use and do not establish that all business or internal software demand is saturated. His conclusion is a hypothesis about value, not proof that demand has stopped growing.

**What the discussion adds:** A commenter says duplicated apps do not tell us much about demand for genuinely useful problem-solving. Another emphasizes customer trust and selecting the right features, while a reply argues that cheaper development could let customers build tools internally. Those views describe different markets rather than a settled economic forecast.

[Read Gorman's essay](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/) · [Hacker News discussion](https://news.ycombinator.com/item?id=51147917)

## A year of AI agents using tools

**TL;DR:** Simon Willison's year-end essay describes the growing use of language models that repeatedly call tools while working toward a goal. He argues that these loops have broadened what coding agents can build, and raises the question of how to verify software when people do not read every line. His sweeping account and model categories reflect his own experiences and predictions, not a controlled assessment of every task. A convincing demonstration does not by itself establish production reliability.

**What the discussion adds:** One reader finds the framing helpful but questions whether an agent could produce a fully compatible browser or operating system. The author believes enough agents and testing could make such ports possible; others question cost and practical readiness. Those are disputed predictions, not demonstrated outcomes.

[Read Willison's review](https://simonwillison.net/2027/Jan/1/2026-in-llms/) · [Hacker News discussion](https://news.ycombinator.com/item?id=51154827)

## Summary and afterthought

The localhost tip makes a small development task easier. The other two stories ask what to build and how to tell whether it works. My view is that faster tools make the choice of problem more valuable, and a convenient demo needs a test against the conditions in which people will actually use it.

## An idea to test: a problem-first trial card

**Problem:** How might a small team avoid building an agent-generated tool that nobody needs?

**Recommended direction:** Before implementation, write a one-page card naming a specific user, their current workaround, and a measurable sign that a solution helps. Show a sketch to users before investing in a full build.

**Other directions considered:** Building a full prototype gives concrete feedback but costs more before demand is understood. A survey reaches more people but may measure enthusiasm rather than actual need. A short interview with a sketch is a smaller first test.

**Assumptions to validate:** Interview three people with the same problem and ask them to show their existing workaround. Test whether two would try the sketch in their real workflow. Reconsider the idea if the problem is rare or the workaround is already adequate.

**Minimum scope:** One user group, one problem, a sketch, three interviews, and a dated decision to proceed or stop.

**Not doing:** No automated demand score, because it could hide weak evidence. No production build before the interviews, because the need is unproven. No claim that three interviews establish market size, because they only test whether the problem warrants further study.
