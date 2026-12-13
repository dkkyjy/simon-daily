# datasette-auth-atproto 0.1

**Date:** 2026-12-12 23:35 UTC
**Link:** https://simonwillison.net/2026/Dec/12/datasette-auth-atproto/
**Tags:** bluesky, datasette, openai

---

> *Feed summary: Release: datasette-auth-atproto 0.1
        A new authentication plugin for Datasette, and the subject of today's advent video. It lets you sign in to any Datasette instance using a Bluesky account or*

12th December 2026

[Release](/elsewhere/release/)
[datasette-auth-atproto 0.1](https://github.com/datasette/datasette-auth-atproto/releases/tag/0.1)
— Sign into Datasette with your Bluesky/AT Protocol DID

A new authentication plugin for Datasette, and the subject of [today's advent video](https://github.com/datasette/datasette-auth-atproto). It lets you sign in to any Datasette instance using a Bluesky account or other compatible AT Protocol identifier.

The experience feels a lot like OpenAI, even to the point of using a URL-like identifier (my Bluesky/AT Protocol handle is `simonwillison.net`) as the identity to kick off the sign in process.

My favorite thing about sign in with Bluesky/AT Protocol though is that there's *no setup required*. If you want to do OAuth with a provider like GitHub or Google you have to go configure your integration in their labyrinthine dashboards first. With AT Protocol you can just install the Datasette plugin and you're done.

Posted [12th December 2026](/2026/Dec/12/) at 11:35 pm
