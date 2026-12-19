# ijson-pyodide 3.6.0.post1

**Date:** 2026-12-18 17:30 UTC
**Link:** https://simonwillison.net/2026/Dec/18/ijson-pyodide/
**Tags:** pyodide, webassembly, python, projects, json, datasette-lite

---

> *Feed summary: Release: ijson-pyodide 3.6.0.post1
        See alse re2-pyodide the other day - the ijson Python streaming JSON parser library doesn't yet have a WebAssembly/Pyodide wheel on PyPI, so I've published t*

18th December 2026

[Release](/elsewhere/release/)
[ijson-pyodide 3.6.0.post1](https://github.com/simonw/ijson-pyodide/releases/tag/3.6.0.post1)
— ijson with the YAJL C backend compiled to WebAssembly for Pyodide

See alse [re2-pyodide](https://simonwillison.net/2026/Dec/17/re2-pyodide/) the other day - the [ijson](https://github.com/ICRAR/ijson) Python streaming JSON parser library doesn't yet have a WebAssembly/Pyodide wheel on PyPI, so I've published this one as a stop-gap until they have their own.

You can use it in `pyproject.toml` like this:

```
dependencies = [
    "ijson; sys_platform != 'emscripten'",
    "ijson-pyodide; sys_platform == 'emscripten'",
]
```

Now that Datasette plugins [work in Datasette Lite](https://simonwillison.net/2026/Nov/17/datasette-lite/) I keep finding dependencies like this that need a Pyodide wheel.

Posted [18th December 2026](/2026/Dec/18/) at 5:30 pm
