# sqlite-utils 4.4

**Date:** 2026-12-14 22:41 UTC
**Link:** https://simonwillison.net/2026/Dec/14/sqlite-utils/
**Tags:** sqlite-utils, annotated-release-notes

---

> *Feed summary: Release: sqlite-utils 4.4
        
table.transform() and table.extract() now accept a before_swap= callback. You can use this to inspect or modify the replacement table after the rows have been copied*

# [Simon Willison’s Weblog](/)

[Newsletter](/newsletters/)

**Sponsored by:** Fireworks — Your next big idea. Seven days. $100K in prizes. [Join the Fireworks Ultra-fast Buildathon](https://fandf.co/3W9Xopr)

14th December 2026

[Release](/elsewhere/release/)
[sqlite-utils 4.4](https://github.com/simonw/sqlite-utils/releases/tag/4.4)
— Python CLI utility and library for manipulating SQLite databases

> `table.transform()` and `table.extract()` now accept a `before_swap=` callback. You can use this to [inspect or modify the replacement table](https://sqlite-utils.datasette.io/en/latest/python-api.html#python-api-before-swap) after the rows have been copied but before it takes the place of the original. ([#1064](https://github.com/simonw/sqlite-utils/pull/1064))

That feature was suggested by GPT-6.3 Astra to help resolve an edge case in the implementation of [column extraction for Datasette](https://simonwillison.net/2026/Dec/14/refactoring-tables/).

Posted [14th December 2026](/2026/Dec/14/) at 10:41 pm

## Recent articles

* [GPT-6.3 Astra is a beast at video creation and 3D modeling](/2026/Dec/13/astra-is-a-beast/) - 13th December 2026
* [dbshare.town publishes SQLite databases via AT Protocol and Bluesky](/2026/Dec/9/dbshare-town/) - 9th December 2026
* [A web app for running live transcription through Cohere Transcribe 2](/2026/Dec/7/transcribe-2/) - 7th December 2026
* [Lenny's Podcast: Coding is solved—now what do we do?](/2026/Nov/29/lennys-podcast/) - 29th November 2026

This is a **beat** by Simon Willison, posted on [14th December 2026](/2026/Dec/14/).

[sqlite-utils
242](/tags/sqlite-utils/)
[annotated-release-notes
66](/tags/annotated-release-notes/)

### Monthly briefing

Sponsor me for **$10/month** and get a curated email digest of the month's most important LLM developments.

Pay me to send you less!

[Sponsor & subscribe](https://github.com/sponsors/simonw/)

* [Disclosures](/about/#disclosures)
* [Colophon](/about/#about-site)
* ©
* [2002](/2002/)
* [2003](/2003/)
* [2004](/2004/)
* [2005](/2005/)
* [2006](/2006/)
* [2007](/2007/)
* [2008](/2008/)
* [2009](/2009/)
* [2010](/2010/)
* [2011](/2011/)
* [2012](/2012/)
* [2013](/2013/)
* [2014](/2014/)
* [2015](/2015/)
* [2016](/2016/)
* [2017](/2017/)
* [2018](/2018/)
* [2019](/2019/)
* [2020](/2020/)
* [2021](/2021/)
* [2022](/2022/)
* [2023](/2023/)
* [2024](/2024/)
* [2025](/2025/)
* [2026](/2026/)
