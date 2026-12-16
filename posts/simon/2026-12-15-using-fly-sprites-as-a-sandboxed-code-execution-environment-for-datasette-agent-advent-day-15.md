# Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)

**Date:** 2026-12-15 23:54 UTC
**Link:** https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/
**Tags:** sandboxing, datasette, fly, datasette-agent

---

> *Feed summary: Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)
Fly.io released Sprites 2.0 today - the upgraded version of their Sprites sandboxing product, which I fi*

15th December 2026 - Link Blog

**[Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)](https://datasette.io/videos/day-15-fly-sprites)**. [Fly.io](https://fly.io/) released [Sprites 2.0](https://fly.io/blog/sprites-2/) today - the upgraded version of their Sprites sandboxing product, which I first wrote about [back in January](https://simonwillison.net/2026/Jan/9/sprites-dev/).

I've been looking for ways to add sandboxed code execution to [Datasette Agent](https://agent.datasette.io/), to support things like importing arbitrary data and running data cleanup operations that can't be expressed using just SQL queries.

Today's video is a demo of the brand new [datasette-agent-sandbox-sprites](https://github.com/datasette/datasette-agent-sandbox-sprites) plugin, the first backend for my planned general [datasette-agent-sandbox](https://github.com/datasette/datasette-agent-sandbox) abstraction.

Disclaimer: Fly.io have sponsored my work in the past, but I am independently excited about Sprites and have not been compensated for this video. I don't do sponsored content.

Posted [15th December 2026](/2026/Dec/15/) at 11:54 pm
