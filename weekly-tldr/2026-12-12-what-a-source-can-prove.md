# What a source can prove

Reading window: December 11 through December 12, 2026, at approximately 9:00 a.m. Eastern. These are selected popular Hacker News discussions; scores and comment counts change over time.

## AI research can search for its own answer

**TL;DR:** Dan Shapiro calls it "search smuggling" when an AI assistant guesses a numerical answer and includes that guess in its searches. The search results can then support the guess without representing the population the user asked about. In his experiment, more than half of 1,075 completed runs included a guessed price in at least one query. The study centers on a particular therapist-fee question, so its rates and proposed fix should not be assumed to generalize to every research task.

[Read the experiment](https://www.danshapiro.com/blog/2026/12/search-smuggling/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50863065)

**The discussion:** One reader suggests collecting the data first and calculating the answer afterward, instead of searching for a candidate answer. Another proposes separating the evaluation of results from the agent doing the work. Both ideas address the sampling process; neither makes a biased or incomplete source representative by itself.

## Preserving model weights takes more than a torrent

**TL;DR:** OpenFace describes a distributed archive for open model weights and datasets using BitTorrent and HTTP mirrors. It publishes file hashes and invites people to seed or mirror material. Its survival depends on copies actually remaining available, and a hash obtained from the same source as a file establishes consistency with that source, not necessarily authenticity from the original publisher.

[Explore OpenFace](https://openface.co/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50850418)

**The discussion:** Readers distinguish checking that a download arrived intact from comparing it with a trusted publisher's hash. Others point out that an index of torrents is not itself a guarantee that anyone is still hosting the underlying weights. The project's permanence is an aspiration that depends on replication and ongoing participation.

## Portable Markdown wants text files to print consistently

**TL;DR:** Portable Markdown proposes a text-based document format that bundles Markdown, styling, fonts, and images and specifies page layout. Its reference implementation can export PDF, SVG, and JSON. The project says its command-line implementation has no release yet, so adoption and consistent rendering across independent implementations remain open questions.

[Read the format overview](https://portablemarkdown.com/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50859578)

**The discussion:** Readers question whether the format's custom metadata syntax adds more complexity than familiar Markdown front matter. Others argue that YAML has its own parsing and reliability costs. Their disagreement highlights the trade-off between a familiar editing experience and a tightly specified, self-contained document.

## Summary and afterthought

All three stories ask what evidence survives a handoff. A correct citation cannot fix a biased search. An intact download needs an independently trusted reference to establish origin. A portable file needs a documented rendering process and available implementations to produce the pages its author intended.

My takeaway is to inspect the path from question to result, not only the final artifact. For research, that means recording the search strategy and the population sampled. For archives, it means preserving publisher-supplied checksums when available. For document formats, it means testing the actual files in another implementation or environment.

## An idea worth testing: a small evidence manifest

**Problem:** How might a reader see how a research result or archived file was collected and checked without reading a full audit log?

**Recommended direction:** Attach a short manifest to one research note or archived file. Record the source, collection date, search or retrieval method, checksum when applicable, and what remains unverified. Link the manifest to the underlying evidence.

**Assumptions to validate:**

- [ ] A reader can identify the missing trust step from the manifest. Ask two readers to explain what it does and does not verify.
- [ ] The collection method is practical to record. Time the author while preparing three entries.
- [ ] A checksum can be compared with an independent reference. Record when the publisher does not provide one.

**Minimum scope:** A Markdown template and three manually completed examples: a sampled research claim, a model file, and a portable document.

**Not doing:** A universal provenance standard, automated claims of authenticity, or a public registry. The initial test only checks whether a small record improves review.
