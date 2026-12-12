# Unpatched critical vulnerabilities in orjson

**Date:** 2026-12-11 08:30 UTC
**Link:** https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/
**Tags:** json, python, security

---

> *Feed summary: Unpatched critical vulnerabilities in orjson
Trail of Bits found critical vulnerabilities in the orjson Python/C JSON parsing library, and were unable to get the maintainer to release a patched versio*

11th December 2026 - Link Blog

**[Unpatched critical vulnerabilities in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/)**. Trail of Bits found critical vulnerabilities in the `orjson` Python/C JSON parsing library, and were unable to get the maintainer to release a patched version.

If you use it to handle JSON from untrusted sources (a very common use case for that library) you should act now. Removing it entirely or switching to the new [meteorjson](https://github.com/trailofbits/meteorjson) fork are two good options.

You should also check that none of the software or libraries you use depend on `orjson`. [According to gitranks](https://gitranks.com/package/pypi/orjson) it's the 155th most popular package on PyPI, with 227 million monthly downloads. Dependents include vLLM, AutoGPT, Streamlit, DSPy and many more.

Posted [11th December 2026](/2026/Dec/11/) at 8:30 am
