# A web app for running live transcription through Cohere Transcribe 2

**Date:** 2026-12-07 21:46 UTC
**Link:** https://simonwillison.net/2026/Dec/7/transcribe-2/
**Tags:** projects, youtube, ai, generative-ai, llms, cohere, vibe-coding, claude-code, speech-to-text

---

> *Feed summary: Cohere released their new Transcribe 2 family of speech-to-text models this morning - two models, one full-sized and one "nano" variant, both under the Apache 2.0 license. I had Claude Opus 5.5 help b*

## A web app for running live transcription through Cohere Transcribe 2

7th December 2026

Cohere [released their new Transcribe 2 family](https://cohere.com/blog/transcribe-2) of speech-to-text models this morning—two models, one full-sized and one “nano” variant, both under the Apache 2.0 license. I had Claude Opus 5.5 help build a web app for exercising the models which upgrades them to handle live transcription.

The new models score well on [the Hugging Face OpenASR leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard). The [full model](https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/main) is 4.32GB while [the Nano model](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/main) is just 933MB. Cohere are running [a live demo here](https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0).

I read about the new models on my phone this morning, and since I have [Claude Code Remote Control](https://code.claude.com/docs/en/remote-control) configured I kicked off a remote session on my MacBook Pro to have Claude install the model and figure out how to run it.

After some iteration—almost all of it through my phone, previewing the app via [Tailscale](https://tailscale.com)—I had something that worked really well.

The code is at [simonw/cohere-transcribe-ui](https://github.com/simonw/cohere-transcribe-ui). The app lets you upload audio, or record from a microphone to transcribe audio against either of the two models (or both of them at once).

The best feature is the **live transcription** mode, which displays results directly as you talk.

Live transcription isn’t supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds.

Here’s [a video demo](https://www.youtube.com/watch?v=Zru_YHvgCFM) showing that in action. The UI occasionally has to replace a word—“ocean” becoming “oceonography” for example—when the extended audio clip reveals that the original guess was incorrect.

Posted [7th December 2026](/2026/Dec/7/) at 9:46 pm · Follow me on [Mastodon](https://fedi.simonwillison.net/@simon), [Bluesky](https://bsky.app/profile/simonwillison.net), [Twitter](https://twitter.com/simonw) or [subscribe to my newsletter](https://simonwillison.net/about/#subscribe)
