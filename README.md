# OAIRoute examples

Runnable examples for the [OAIRoute](https://oairoute.com) API gateway. Every example reads the key from an environment variable and uses the real endpoint — copy it, set two variables, run it.

## Prerequisites

- `curl`
- Python 3.9+ — `pip install -r python/requirements.txt`
- Node.js 18+ — `npm install --prefix node`

## Setup

```bash
export OAIROUTE_API_KEY="sk-..."
export OAIROUTE_BASE_URL="https://api.oairoute.com/v1"   # optional, this is the default
```

Windows PowerShell:

```powershell
$env:OAIROUTE_API_KEY = "sk-..."
```

The scripts read environment variables directly. If you keep a `.env` file, load it into the shell first:

```bash
set -a; . ./.env; set +a
```

## Examples

| Path | What it shows |
|---|---|
| [`curl/chat.sh`](./curl/chat.sh) | a minimal Chat Completions request |
| [`curl/stream.sh`](./curl/stream.sh) | SSE streaming |
| [`curl/tools.sh`](./curl/tools.sh) | a function/tool call |
| [`curl/vision.sh`](./curl/vision.sh) | an image input |
| [`curl/image.sh`](./curl/image.sh) | GPT Image generation, decoded from Base64 |
| [`curl/video.sh`](./curl/video.sh) | Seedance task submission and polling on the ark domain |
| [`python/chat.py`](./python/chat.py) | the official OpenAI Python SDK with a custom `base_url` |
| [`python/stream.py`](./python/stream.py) | streaming deltas |
| [`python/tools.py`](./python/tools.py) | the full tool-call round trip |
| [`python/vision.py`](./python/vision.py) | an image URL in a chat request |
| [`python/image.py`](./python/image.py) | GPT Image, Base64 decoded to `out.png` |
| [`python/video.py`](./python/video.py) | Seedance submission and polling |
| [`node/chat.mjs`](./node/chat.mjs) | the official OpenAI Node SDK |
| [`node/stream.mjs`](./node/stream.mjs) | streaming with `for await` |
| [`node/tools.mjs`](./node/tools.mjs) | a tool call |

## Two domains, two keys

| Domain | Use it for | Key |
|---|---|---|
| `https://api.oairoute.com/v1` | text, reasoning, vision, audio, GPT Image, most video models | API key from [api.oairoute.com/keys](https://api.oairoute.com/keys) |
| `https://ark.oairoute.com/v1` | Seedance and Seedream only | separate key from [ark.oairoute.com](https://ark.oairoute.com) |

Keys and balances are **not** interchangeable. An api key will not work on the ark domain.

## Model IDs change

The model string in each example is a starting point, not a permanent contract. Read the current list before hardcoding one:

- `GET https://api.oairoute.com/api/pricing` — public
- `GET https://api.oairoute.com/v1/models` — requires a key
- [oairoute.com/#models](https://oairoute.com/#models) — human-readable

If a model returns `404`, it was retired or your account group does not include it.

## Notes

- **Image generation** returns `data[0].b64_json`, not a URL. Decode it and write a file.
- **Video generation** is asynchronous. Submit, then poll the matching query path. A task submitted at `/v1/video/generations` must be queried at `/v1/video/generations/{id}`.
- **Streaming** is SSE. Do not buffer the whole response before printing.
- **Errors**: `401` means a bad or missing key, `402` means insufficient balance, `429` means rate limited. Do not retry `401` or `402`.

## Checks

```bash
make check
```

This runs `bash -n`, `python -m compileall` and `node --check`. It does not call the API, so it needs no key.

## Contributing

See the [organization contributing guide](https://github.com/OAI-Route/.github/blob/main/CONTRIBUTING.md). Do not commit keys, tokens or customer data.

## License

MIT — see [LICENSE](./LICENSE).
