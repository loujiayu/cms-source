# CMS Source Search Demo

A small, dependency-free Python demo that searches every CMS endpoint in [`source.json`](./source.json), uses the local GitHub Copilot CLI as an LLM, and verifies that the selected HLS manifest is actually playable.

## What it does

1. Copilot converts a natural-language query into structured intent and up to three CMS keywords.
2. The demo searches all configured CMS sources concurrently with `ac=list&wd=...`.
3. Results are normalized and shortlisted with deterministic title/year/type/version/source scoring.
4. Copilot reranks only the shortlisted candidate IDs. It cannot invent IDs or playback URLs.
5. The demo validates the latest HLS URL with a bounded Range request and requires `#EXTM3U`; if it fails, it tries another source for the same work.

CMS fields are treated as untrusted data. Built-in Copilot MCP servers and custom repository instructions are disabled for LLM calls.

## Requirements

- Python 3.9+
- Authenticated GitHub Copilot CLI
- Network access to the configured CMS endpoints

The default Copilot binary is `/opt/homebrew/bin/copilot`. Override it if needed:

```bash
export COPILOT_BIN=/path/to/copilot
```

No Python packages are required.

## CLI demo

```bash
python3 demo.py '想看网飞版三体，不要腾讯版和动画'
```

Each successful query currently makes **two Copilot requests**: intent extraction and candidate reranking.

Useful result fields:

- `intent`: Copilot's structured interpretation
- `llm_rerank`: ranked candidate IDs and confidence
- `semantic_match`: best semantic match before playback verification
- `verified_playback`: the first matching source whose latest HLS manifest returned HTTP 200/206 and started with `#EXTM3U`
- `playback_attempts`: failed and successful fallback attempts
- `source_reports`: per-source latency/errors

## Local HTTP API

```bash
python3 demo.py --serve
```

Health check:

```bash
curl http://127.0.0.1:8787/health
```

Search:

```bash
curl --get \
  --data-urlencode 'q=想看网飞版三体，不要腾讯版和动画' \
  http://127.0.0.1:8787/search
```

The server binds to `127.0.0.1` by default. This is a local demo and has no authentication or rate limiting; do not expose it directly to the Internet.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Notes

The CMS interfaces are unofficial and may change, disappear, or contain content you are not licensed to use. Confirm rights before production use. Production deployments should also add persistent health history, caching, rate limits, authentication, and a circuit breaker.
