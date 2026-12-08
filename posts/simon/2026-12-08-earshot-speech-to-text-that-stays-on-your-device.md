# Earshot: speech to text that stays on your device

**Date:** 2026-12-08 22:38 UTC
**Link:** https://simonwillison.net/2026/Dec/8/earshot/
**Tags:** ai, webassembly, generative-ai, llms, claude, cohere, coding-agents, speech-to-text

---

> *Feed summary: Earshot: speech to text that stays on your device
I wrote about Cohere Transcript 2 Nano yesterday, and how I was able to get it working for real time transcription on my Mac. That model is still 933M*

8th December 2026 - Link Blog

**[Earshot: speech to text that stays on your device](https://robert.wittams.com/posts/earshot/)** ([via](https://twitter.com/rjwittams/status/2130394749550924055 "@rjwittams")) I [wrote about Cohere Transcript 2 Nano](https://simonwillison.net/2026/Dec/7/transcribe-2/) yesterday, and how I was able to get it working for real time transcription on my Mac. That model is still 933MB though, so too big to comfortably run in WebAssembly in a browser...

... or so I thought. Robert Wittams used Opus 5.5 to help [port the model to ONNX](https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4) and quantiz it to 4 bits, reducing it in size to ~290 MB. They he got it working in a browser - here's [the Hugging Face Spaces demo](https://huggingface.co/spaces/rjwittams/earshot), which loaded and successfully ran real time transcription through the model in Mobile Safari on my iPhone!

Posted [8th December 2026](/2026/Dec/8/) at 10:38 pm
