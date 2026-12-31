# hermes-clinepass

ClinePass model-provider plugin for [Hermes Agent](https://github.com/NousResearch/hermes-agent).

Use [ClinePass](https://cline.bot/cline-pass) models (`cline-pass/*`) from Hermes with a normal API key. Includes Kimi K3, GLM, DeepSeek, and the rest of the curated catalog.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Hermes](https://img.shields.io/badge/Hermes-plugin-6f42c1)](https://github.com/NousResearch/hermes-agent)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab)](https://www.python.org/)

Requires Hermes 1.1.0 or later.

## Quick start

### 1. Install

**Linux / macOS**

```bash
curl -fsSL https://raw.githubusercontent.com/Adolanium/hermes-clinepass/main/scripts/install.sh | bash
```

**Windows (PowerShell)**

```powershell
irm https://raw.githubusercontent.com/Adolanium/hermes-clinepass/main/scripts/install.ps1 | iex
```

### 2. API key

Create a key at [app.cline.bot](https://app.cline.bot) (Settings → API Keys). You need an active [ClinePass](https://cline.bot/cline-pass) subscription for `cline-pass/*` models.

```bash
# $HERMES_HOME/.env  (Windows: %LOCALAPPDATA%\hermes\.env)
CLINE_API_KEY=your_key_here
```

### 3. Chat

```bash
hermes chat -q "Reply with exactly: HELLO" --provider clinepass -m cline-pass/kimi-k3
```

Or in `config.yaml`:

```yaml
model:
  provider: clinepass
  default: cline-pass/kimi-k3
```

Provider aliases: `clinepass`, `cline-pass`, `cline`.

## Models

| Model | ID |
| --- | --- |
| Kimi K3 | `cline-pass/kimi-k3` |
| GLM-5.3 | `cline-pass/glm-5.3` |
| GLM-5.3 Flash | `cline-pass/glm-5.3-flash` |
| DeepSeek V4 Pro | `cline-pass/deepseek-v4-pro` |
| DeepSeek V4.1 Flash 1017 | `cline-pass/deepseek-v4.1-flash-1017` |
| Kimi K3.1 Pro | `cline-pass/kimi-k3.1-pro` |
| MiniMax M3.1 Flash | `cline-pass/minimax-m3.1-flash` |
| Qwen3.8 Max | `cline-pass/qwen3.8-max` |

Default auxiliary model: `cline-pass/deepseek-v4.1-flash-1017` (flash tier — cheap short auxiliary calls; `deepseek-v4-flash` is retired).

The gateway's generic model listing omits `cline-pass/*` IDs. The plugin reads the `clinePass` and `free` blocks from [Cline's live catalog](https://api.cline.bot/api/v1/ai/cline/recommended-models), matching [Cline's ClinePass picker](https://github.com/cline/cline/blob/8eee168b80127b0c94bad849323754b5864865e7/sdk/packages/llms/src/catalog/catalog-cline-recommended.ts). Free models keep their exact gateway IDs, including `stealth/*` and `cline-free/*`; the plugin does not add a `cline-pass/` prefix. New pass and free models appear without a plugin update when Cline advertises them in those blocks.

The table above is the built-in fallback used when that request fails. It contains pass models only because free offerings rotate. The plugin supplies `ProviderProfile.fallback_models` and `fetch_models()`; Hermes owns picker and validator integration. If a live refresh fails, discovery returns to the curated fallback, so rotating free models require an available live catalog. Catalog discovery does not verify account access or successful inference. See [ClinePass docs](https://docs.cline.bot/getting-started/clinepass).

Usage-billing model ids (OpenRouter-style) work on the same host and key if you pass them with `-m`, for example `anthropic/claude-sonnet-4.6`.

## Verify

```bash
hermes doctor
hermes chat -q "Reply with exactly: PING" --provider clinepass -m cline-pass/deepseek-v4.1-flash-1017
```

## Other install methods

<details>
<summary>Manual copy</summary>

```bash
mkdir -p "${HERMES_HOME:-$HOME/.hermes}/plugins/model-providers"
git clone https://github.com/Adolanium/hermes-clinepass.git /tmp/hermes-clinepass
cp -R /tmp/hermes-clinepass/clinepass "${HERMES_HOME:-$HOME/.hermes}/plugins/model-providers/clinepass"
```

Windows:

```powershell
$homeDir = if ($env:HERMES_HOME) { $env:HERMES_HOME } else { Join-Path $env:LOCALAPPDATA "hermes" }
$dest = Join-Path $homeDir "plugins\model-providers\clinepass"
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
git clone https://github.com/Adolanium/hermes-clinepass.git $env:TEMP\hermes-clinepass
Copy-Item -Recurse -Force $env:TEMP\hermes-clinepass\clinepass $dest
```

</details>

<details>
<summary>pip</summary>

```bash
git clone https://github.com/Adolanium/hermes-clinepass.git
cd hermes-clinepass
pip install .
```

Registers `hermes_agent.plugins` entry point `clinepass = clinepass_pip:register`.

</details>

## Notes

<details>
<summary>Non-streaming / titles / compaction</summary>

Cline’s gateway nests non-streaming completions under a `data` key unless the request carries the `X-Response-Format: openai` header (see [ClinePass docs](https://docs.cline.bot/getting-started/clinepass#using-clinepass-outside-of-cline), “Using ClinePass outside of Cline”). The profile sets it via `default_headers`, so Hermes core applies it to every OpenAI client built for this provider — streaming and non-streaming alike, including the auxiliary clients used for titles, summaries, and compaction. No response patching involved.

Background:

- [hermes-agent#66750](https://github.com/NousResearch/hermes-agent/issues/66750)
- [hermes-agent#66751](https://github.com/NousResearch/hermes-agent/pull/66751)

The built-in fallback table is a stable snapshot for when the live catalog request fails; the live catalog (see Models) stays the source of truth and already carries newer models.

</details>

## License

MIT. ClinePass and Cline are trademarks of their respective owners. This is an independent community plugin.
