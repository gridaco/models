# Catalogue research notes

Source-specific qualifications and references for the values in
[`models.json`](./models.json). The JSON holds the values; these notes explain
where they came from and any caveat a value cannot carry itself. Update a note
in the same change as the fact it qualifies.

Each `##` heading names the entry or declaration a note qualifies. The headings
are code fragments carried over from the TypeScript literals the catalogue was
first written as in [gridaco/grida](https://github.com/gridaco/grida), so they
keep that historical spelling (for example `imageInputMimes` rather than
`image_input_mimes`).

## `agents.openai-codex.client_version`

Use the [latest stable Codex CLI release](https://github.com/openai/codex/releases/latest)
when its `rust-vX.Y.Z` tag agrees with [`@openai/codex` on npm](https://www.npmjs.com/package/@openai/codex)
under `latest`. Cite that exact GitHub release on the card. Exclude drafts and
prereleases. Bundled clients can ship on a different schedule. Hold the recorded
value if the channels disagree, either source is unavailable, or the version recedes.

Codex [derives a discovery version from the running package](https://github.com/openai/codex/blob/8b7448bd1489ccff187abb4d59a35809f9fd020d/codex-rs/models-manager/src/lib.rs#L26-L32)
and [requests the catalogue once for that version](https://github.com/openai/codex/blob/8b7448bd1489ccff187abb4d59a35809f9fd020d/codex-rs/models-manager/src/manager.rs#L932-L940).
The selector minima in the upstream model catalogue answer a separate question.
Never compute the CLI release from their maximum.

## `const OPENAI_IMAGE_INPUT_MIMES = [`

Provider-family capabilities are kept private so catalogue entries remain
explicit while sharing one source-backed value. Do not derive these from
`multimodal`; a future model may be multimodal without a documented image
input format set.
https://developers.openai.com/api/docs/guides/images-vision#image-input-requirements

## `const ANTHROPIC_IMAGE_INPUT_MIMES = [`

https://platform.claude.com/docs/en/build-with-claude/vision#supported-formats

## `const GOOGLE_IMAGE_INPUT_MIMES = [`

https://ai.google.dev/gemini-api/docs/image-understanding#supported-image-formats

## `const OPENAI_LONG_CONTEXT_PRICING = {`

OpenAI bills the full request at these multipliers once its total input
exceeds 272K tokens. The same rule is published for GPT-5.5, every
GPT-5.6 family member, and GPT-6 Astra.
https://developers.openai.com/api/docs/models/gpt-5.5
https://developers.openai.com/api/docs/models/gpt-5.6-sol
https://developers.openai.com/api/docs/models/gpt-6-astra

## `"openai/gpt-5.6-sol": {`

Base rates; OPENAI_LONG_CONTEXT_PRICING represents the request-wide
band that applies above 272K total input tokens.

Sol is cheaper than GPT-5.5, the card directly above it. It was
introduced carrying 5.5's rates verbatim; these are OpenAI's own.
https://developers.openai.com/api/docs/models/gpt-5.6-sol

## `"openai/gpt-6-astra": {`

OpenAI's September 3 introduction remained a limited rollout. The
September 4 date below is the exact Vercel AI Gateway route's broad availability,
which is the release fact relevant to this route card.
https://openai.com/products/release-notes/
https://vercel.com/ai-gateway/models/gpt-6-astra

## `anthropic/claude-opus-5.6` and `anthropic/claude-sonnet-5.6`

Anthropic released [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview)
and [Sonnet 5.6](https://platform.claude.com/docs/en/models/sonnet-5-6/overview) on
December 21, 2026. The model summaries list text and image inputs. The Messages
API also accepts [PDFs on all active models](https://platform.claude.com/docs/en/build-with-claude/pdf-support)
and supports [streaming](https://platform.claude.com/docs/en/build-with-claude/streaming).
The [vision guide](https://platform.claude.com/docs/en/build-with-claude/vision)
places both in the high-resolution group.

The [standard rates](https://platform.claude.com/docs/en/about-claude/pricing)
use five-minute writes for `cost.cache_write`. The Claude API binding also
records one-hour writes. [Vercel's feed](https://ai-gateway.vercel.sh/v1/models)
lists separate Batch IDs. The standard bindings exclude those rates.
On OpenRouter, the [Opus endpoints](https://openrouter.ai/api/v1/models/anthropic/claude-opus-5.6/endpoints)
and [Sonnet endpoints](https://openrouter.ai/api/v1/models/anthropic/claude-sonnet-5.6/endpoints)
confirm both cache durations. The default [model feed](https://openrouter.ai/api/v1/models)
and those exact listings took precedence over the [all-modalities feed](https://openrouter.ai/api/v1/models?output_modalities=all),
which initially omitted both models.

The [Opus](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
and [Sonnet](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6)
migration notes confirm that the extended batch output beta no longer raises
the 128K limit.

[Claude Code v2.1.354](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)
introduced `claude-opus-5-6` and `claude-sonnet-5-6`. [Model configuration](https://code.claude.com/docs/en/model-config)
specifies that version or later. Enterprise access depends on administrator settings.
[Fast mode](https://code.claude.com/docs/en/fast-mode#opus-5-6-and-fast-mode)
can keep a Claude plan session on Opus 5.5. The release's Google Cloud Fast
support does not establish a general Claude API Fast tier for Opus 5.6.

[Grida discovery](https://gateway.grida.ai/v1/models) lists both Standard models
for Chat Completions and Responses with text and image input. Both accept
`auto` and `none` for tool choice. Grida publishes rates in USD mills per token.
The cards divide each rate by 1,000 to express USD per token. Per million
input, cached input and output tokens, respectively,
[Opus 5.6](https://gateway.grida.ai/v1/models/anthropic/claude-opus-5.6)
costs $4, $0.20 and $20, and
[Sonnet 5.6](https://gateway.grida.ai/v1/models/anthropic/claude-sonnet-5.6)
costs $2, $0.10 and $10.

## `"anthropic/claude-opus-5.5": {`

Anthropic API ID `claude-opus-5-5`; this is the Vercel AI Gateway ID, whose
model feed lists the same rates. Cache reads are 0.05x base input ($0.20);
`cache_write` is the 5-minute write ($5; the 1-hour write is $8). Released
2026-09-22 as generally available; only its fast mode is a research preview.
https://platform.claude.com/docs/en/models/opus-5-5/overview
https://platform.claude.com/docs/en/about-claude/pricing
https://vercel.com/ai-gateway/models/claude-opus-5.5

Claude Opus 5 stays catalogued. Opus 5.5 is cheaper, but it is not a drop-in
successor: thinking can't be disabled, forced tool use (`tool_choice`
`any`/`tool`) returns an error, and `computer_20251124` is not accepted on
the Claude API and Google Cloud. Opus 5 is still the choice for those.
https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5

## `"anthropic/claude-haiku-5.5": {`

Anthropic API ID `claude-haiku-5-5`; this is the Vercel AI Gateway ID. Priced
by prompt length: a request whose prompt is over 100,000 tokens, counting all
input tokens including cache reads and writes, pays $0.50 input, $2.50
output, $0.05 cache read and $0.625 5-minute cache write, 5x each base rate.
`long_context` records that band; its input multiplier also applies to cache
reads and writes. The gateway's model feed publishes the same tiers. The
1.1x US-only inference multiplier (`inference_geo`) also applies to the
higher band.
https://platform.claude.com/docs/en/models/haiku-5-5/overview
https://platform.claude.com/docs/en/about-claude/pricing
https://vercel.com/ai-gateway/models/claude-haiku-5.5

## `"anthropic/claude-sonnet-5.5": {`

Anthropic API ID `claude-sonnet-5-5`; this is the Vercel AI Gateway ID, whose
model feed lists the same rates. Same $2/$10 card as Claude Sonnet 5, with
cache reads at 0.05x base input ($0.10) instead of $0.20; `cache_write` is
the 5-minute write ($2.50; the 1-hour write is $4).
https://platform.claude.com/docs/en/models/sonnet-5-5/overview
https://platform.claude.com/docs/en/about-claude/pricing
https://vercel.com/ai-gateway/models/claude-sonnet-5.5

Claude Sonnet 5 stays catalogued. Sonnet 5.5 is not a drop-in successor:
forced tool use (`tool_choice` `any`/`tool`) returns a 400 error, thinking
can't be fully disabled (`between_tools` is its lowest setting), and
`computer_20251124` is not accepted on the Claude API and Google Cloud.
https://platform.claude.com/docs/en/models/sonnet-5-5/whats-new-sonnet-5-5

## `"anthropic/claude-sonnet-5": {`

$2/$10 per million input/output tokens is Anthropic's published regular rate.
Do not substitute an obsolete higher rate.
https://platform.claude.com/docs/en/about-claude/pricing

## `"anthropic/claude-fable-5.2": {`

Anthropic dates the exact `claude-fable-5-2` model to November 9, 2026.
Its standard synchronous global rates are $8 input, $40 output, $0.20
cache read, $10 five-minute cache write and $16 one-hour cache write per
million tokens. These are published regular rates, independently verified
for Vercel and OpenRouter against each provider's model page and public
model feed. Vercel does not publish a separate one-hour write rate in its
model feed, so that binding leaves it unrecorded. Batch, fast-mode,
regional premiums and optional tool charges are outside these token rates.
https://platform.claude.com/docs/en/models/fable-5-2/overview
https://vercel.com/ai-gateway/models/claude-fable-5.2
https://ai-gateway.vercel.sh/v1/models
https://openrouter.ai/anthropic/claude-fable-5.2
https://openrouter.ai/api/v1/models

The 1,000,000-token context and 128,000-token output limits are unchanged
from Fable 5.1. Native image support uses the documented high-resolution
vision tier for Claude 4.7 and later: 28-pixel patches, a 2,576-pixel long
edge and at most 4,784 visual tokens. JPEG, PNG, GIF and WebP are supported;
only the first animation frame is used.
https://platform.claude.com/docs/en/build-with-claude/vision

Adaptive thinking is always on, with `low`, `medium`, `high`, `xhigh` and
`max` efforts and `high` as the API default. Thinking tokens count toward
the output limit. Forced tool choice (`any`/`tool`) is rejected; automatic
tool use and structured outputs remain supported, with structured-output
availability qualified for organizations using customer-managed encryption
keys. The native overview advises omitting sampling controls. Both Fable
5.1 and 5.2 require 30-day data retention; zero data retention requires
express Anthropic authorization. Prefix checking of preserved thinking applies to all
accounts. Fable 5.1 cannot read Fable 5.2 thinking blocks, and the earlier
`computer_20251124` tool is rejected outside Amazon Bedrock. Existing Fable
cards remain catalogued independently.
https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2
https://platform.claude.com/docs/en/models/fable-5-2/migration-guide

## `"anthropic/claude-fable-5.1": {`

Same input/output/cacheWrite card as Claude Fable 5, with cache reads
cut to $0.25/MTok. Not a drop-in successor — forced tool choice
(`tool_choice` `any`/`tool`) is rejected here — which is why Fable 5
stays catalogued rather than being removed.
https://platform.claude.com/docs/en/models/fable-5-1/overview

## `"anthropic/claude-fable-5": {`

Unlike Fable 5.1, this version accepts forced tool choice.

## `"anthropic/claude-opus-5": {`

Same $5/$25 rate card as Claude Opus 4.8, but not a drop-in successor, so
Opus 4.8 stays catalogued. On Opus 5, `thinking: {"type": "disabled"}` with
effort `xhigh` or `max` returns a 400 error, which Anthropic lists as a
breaking change from Opus 4.8; and Opus 5 thinks by default, where Opus 4.8
runs without thinking unless asked. (Corrects an earlier note that called
Opus 5 a drop-in successor.)
https://platform.claude.com/docs/en/release-notes/overview
https://platform.claude.com/docs/en/models/opus-5-5/migration-guide

## `"google/gemini-3.8-flash": {`

Google's cache model is read + hourly storage (no one-time write
premium that matches `cacheWrite` semantics), so the field is omitted.

The intrinsic cost records Google's published regular rates: $1.50 input,
$7.50 output, and $0.15 cached input per million tokens. Promotional rates
and their expiry dates are excluded. This evidence applies to Google's
rates; each serving provider's regular prices need its own evidence.
Gemini 3.8 Flash is GA, and this exact id is listed on both Vercel AI Gateway
and OpenRouter.
https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash
https://ai.google.dev/gemini-api/docs/pricing
https://vercel.com/ai-gateway/models/gemini-3.8-flash
https://openrouter.ai/google/gemini-3.8-flash

## `"google/gemini-3.7-flash": {`

3.8 improves accuracy and reliability at the same rate, but Google
still recommends 3.7 when compute efficiency matters because 3.8 can
consume more tokens.
https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-flash

## `longContext: {`

Google bills the full request at $4 in / $18 out / $0.40
cacheRead above 200K tokens. `inputMultiplier` covers every
input bucket, so cacheRead 0.2 x 2 lands on $0.40 without a
separate field.
https://ai.google.dev/gemini-api/docs/pricing

## `const GPT_IMAGE_2_5_FAL_PRICING: PerTokenPricing = {`

Both 2.5 variants use this fal meter. Keep the separate text-output
rate: fal publishes it even though its result schema exposes only images.
https://fal.ai/models/openai/gpt-image-2.5/flare/text-to-image
https://fal.ai/models/openai/gpt-image-2.5/sunburst/text-to-image

## `const GPT_IMAGE_2_5_VERCEL_AI_GATEWAY_PRICING: PerTokenPricing = {`

Each serving provider publishes its own meter; do not copy fal's extra
image-cache/text-output rates into providers that do not advertise them.
https://ai-gateway.vercel.sh/v1/models (verified 2026-09-09 KST)

## `const GPT_IMAGE_2_5_OPENROUTER_PRICING: PerTokenPricing = {`

Both variants' /api/v1/images/models/{id}/endpoints publish this meter.
https://openrouter.ai/api/v1/images/models/openai/gpt-image-2.5-flare/endpoints
https://openrouter.ai/api/v1/images/models/openai/gpt-image-2.5-sunburst/endpoints

## `"openai/gpt-image-2": {`

---

OpenAI
-----------------------------------------------------------------

https://developers.openai.com/api/docs/models/gpt-image-2

## `transparent_background: true,`

Native transparency added 2026-08-20; provider exposure differs.
https://developers.openai.com/api/docs/changelog

## `providers: {`

ids/prices verified 2026-06-29, see github.com/gridaco/grida/issues/908

## `transparent_background: null,`

This provider's page does not establish background support.
https://vercel.com/ai-gateway/models/gpt-image-2 (2026-09-09)

## `transparent_background: false,`

Published background enum is auto | opaque (2026-09-09).
https://openrouter.ai/api/v1/images/models/openai/gpt-image-2/endpoints

## `references: { id: "openai/gpt-image-2", max: 16 },`

input_references advertised by OpenRouter (0–16), 2026-07-01.

## `},`

Inherits native transparency: fal-ai/gpt-image-2's published
background enum includes transparent (verified 2026-09-09).

## `"openai/gpt-image-2.5-flare": {`

Released as two distinct models. All three providers now list both
variants; fal separates generation and edit endpoint ids, while
OpenRouter advertises input_references on the same id (2026-09-09 KST).

## `transparent_background: true,`

Both fal generation and edit schemas expose background=transparent.
https://fal.ai/models/openai/gpt-image-2.5/flare/text-to-image/api
https://fal.ai/models/openai/gpt-image-2.5/flare/edit/api

## `url: "https://vercel.com/ai-gateway/models/gpt-image-2.5-flare",`

The model page exposes background=transparent; reference input
is not established by the Vercel AI Gateway feed (2026-09-09 KST).

## `transparent_background: false,`

Endpoint schema's background enum is auto | opaque.

## `constraints: {`

Model-specific fal documentation overrides its generic ImageSize
component's wider bounds. The API also accepts auto-sized output.
https://fal.ai/models/openai/gpt-image-2.5/flare/text-to-image/api

## `avg_cost_usd: 0.055,`

High 1024² output estimate is $0.05268, plus a small input allowance.
Not a fixed per-image price: actual cost depends on all billed tokens.
https://developers.openai.com/api/docs/guides/image-generation

## `transparent_background: true,`

Both fal generation and edit schemas expose background=transparent.
https://fal.ai/models/openai/gpt-image-2.5/sunburst/text-to-image/api
https://fal.ai/models/openai/gpt-image-2.5/sunburst/edit/api

## `url: "https://vercel.com/ai-gateway/models/gpt-image-2.5-sunburst",`

The model page exposes background=transparent; reference input
is not established by the Vercel AI Gateway feed (2026-09-09 KST).

## `transparent_background: false,`

Endpoint schema's background enum is auto | opaque.

## `constraints: {`

https://fal.ai/models/openai/gpt-image-2.5/sunburst/text-to-image/api

## `"openai/gpt-image-1.5": {`

https://developers.openai.com/api/docs/models/gpt-image-1.5

## `constraints: null,`

Preset-only — provider rejects arbitrary sizes.

## `pricing: {`

https://developers.openai.com/api/docs/models/gpt-image-1.5

## `"openai/gpt-image-1-mini": {`

https://developers.openai.com/api/docs/models/gpt-image-1-mini

## `constraints: null,`

Preset-only — provider rejects arbitrary sizes.

## `pricing: {`

https://developers.openai.com/api/docs/models/gpt-image-1-mini

## `"google/gemini-3.1-flash-image-preview": {`

---

Google (multimodal LLMs with native image output)
-----------------------------------------------------------------

python .tools/model_info.py --image gemini-3.1-flash-image
Vercel AI Gateway pricing: $0.50/MTok input, $3.00/MTok output

## `providers: {`

"Nano Banana 2"; ids/prices verified 2026-06-29, see issues/908

## `vercel: {`

Vercel AI Gateway serves the graduated `google/gemini-3.1-flash-image`
and the `-preview` alias at identical rates (feed, 2026-09-02).
Bindings call the graduated id; the canonical key above stays
`-preview` because it is persisted in selections and published
in the catalogue snapshot — renaming it is a separate change.

## `references: { id: "google/gemini-3.1-flash-image", max: 14 },`

input_references advertised by OpenRouter (0–14), 2026-07-01.

## `fal: {`

fal's graduated endpoint is `fal-ai/nano-banana-2`; same $0.08
per 1K image as the `-preview` endpoint (2K ×1.5, 4K ×2).

## `"google/gemini-3-pro-image": {`

python .tools/model_info.py --image gemini-3-pro-image
Vercel AI Gateway pricing: $2.00/MTok input, $12.00/MTok output

## `providers: {`

"Nano Banana Pro"; ids/prices verified 2026-06-29, see issues/908

## `references: { id: "google/gemini-3-pro-image-preview", max: 14 },`

input_references advertised by OpenRouter (0–14), 2026-07-01.

## `"google/gemini-3.1-flash-lite-image": {`

"Nano Banana 2 Lite" — GA 2026-06-30. The cost/speed tier of the 3.1
Flash family: ~half of Nano Banana 2's meter, and 1K-only output
(2K/4K unsupported — the differentiator). Vercel AI Gateway + OpenRouter both
meter it at $0.25/$1.50 (verified 2026-07-01); fal id not verified,
so left out. OpenRouter doesn't advertise input_references for the
Lite (t2i only per its model page), so no `references` (TOOL-DESIGN:
no unverified capability).

## `avg_cost_usd: 0.034,`

Published 1K per-image cost (the card default): $0.034 = 1120 tokens
× $30/1M image-output (Google/Vercel AI Gateway changelog, 2026-07-01). The
budget meter charges this per image, so it must be the real cost.

## `"bfl/flux-2-pro": {`

---

Black Forest Labs (via Vercel AI Gateway)
-----------------------------------------------------------------

https://vercel.com/docs/ai-gateway/capabilities/image-generation/ai-sdk
https://docs.bfl.ml/pricing

## `providers: {`

All three providers meter $0.03 per megapixel (Vercel AI Gateway model page,
OpenRouter endpoint `cost_usd`/megapixel, fal "first megapixel");
represented as flat at the 1MP baseline. The Vercel AI Gateway binding shipped
at $0.06 — a 2x hosted over-billing — corrected 2026-09-02. The
Vercel AI Gateway feed carries no `pricing` for BFL cards, so the page is the
source.

## `references: { id: "black-forest-labs/flux.2-pro", max: 8 },`

input_references advertised by OpenRouter (0–8), 2026-07-01.

## `"bfl/flux-2-max": {`

---

Black Forest Labs — Flux 2 Max
-----------------------------------------------------------------

BFL's top Flux 2 line (2025-12-16). $0.07 per megapixel on all three
(Vercel AI Gateway model page — the feed carries no BFL pricing; OpenRouter
`cost_usd`/megapixel; fal "first megapixel", +$0.03 each additional).
Represented as flat at the 1MP baseline. Verified 2026-09-02.

## `references: { id: "black-forest-labs/flux.2-max", max: 8 },`

OpenRouter `supported_parameters.input_references` 0–8
(2026-09-02). As on Flux 2 Pro.

## `constraints: null,`

The inherited Flux 2 Pro edge envelope was unverified for Max and is withdrawn.
See the 2026-10-13 media qualifications below for the independently sourced
fal endpoint bounds.

## `providers: {`

$0.04 on both providers: Vercel AI Gateway feed `pricing.image` + fal's model
page ("Fixed $0.04 cost per image edit"), verified 2026-09-02.

## `"bytedance/seedream-5.0-pro": {`

---

ByteDance — Seedream 5.0 Pro
-----------------------------------------------------------------

Vercel AI Gateway feed `pricing.image` $0.035 (the model page's rate table shows
$0.04 while its copy says $0.035 — the feed is the billing contract);
OpenRouter `cost_usd` $0.045 at 1K ($0.09 high-res, +$0.003 per
input image, not modelled); fal $0.0675 for ≤1536² area, $0.135 up
to 2048². Represented at the 1024² baseline. Verified 2026-09-02.

## `references: { id: "bytedance-seed/seedream-5-0-pro", max: 14 },`

OpenRouter `supported_parameters.input_references` 0–14
(2026-09-02). Same endpoint as t2i, as on 4.5.

## `constraints: {`

fal: total pixels between 1024x1024 and 2048x2048, aspect ratio
between 1:16 and 16:1 — an area bound, not a per-edge one, so a
512x2048 request is in-envelope and a 2048x2048 one is the ceiling.

## `"bytedance/seedream-5.0-lite": {`

---

ByteDance — Seedream 5.0 Lite
-----------------------------------------------------------------

Universal: $0.035/img on all three (Vercel AI Gateway feed `pricing.image`,
OpenRouter `cost_usd`, fal page payload), verified 2026-09-02. A
2K–4K model: fal scales requests below 2560x1440 up to its floor.

## `references: { id: "bytedance-seed/seedream-5-0-lite", max: 14 },`

OpenRouter `supported_parameters.input_references` 0–14
(2026-09-02).

## `constraints: { min_pixels: 3_686_400, max_pixels: 16_777_216 },`

fal: total pixels between 2560x1440 and 4096x4096 (requests below
the floor are scaled up to it); Vercel AI Gateway and OpenRouter serve 2K/4K
only. An area envelope, so the default is a 2K request.

## `"bytedance/seedream-4.5": {`

---

ByteDance — Seedream 4.5
-----------------------------------------------------------------

$0.04/img on all three providers (re-verified 2026-09-02).

## `references: { id: "bytedance-seed/seedream-4.5", max: 14 },`

i2i verified live 2026-07-01 (OpenRouter /api/v1/images
input_references; same endpoint as t2i). max from
supported_parameters.input_references.

## `"xai/grok-imagine-image-2.0": {`

---

SpaceXAI — Grok Imagine Image 2.0
-----------------------------------------------------------------

Tiered by quality (low/medium) × resolution (1K/2K); the same four
rates on all three providers (Vercel AI Gateway feed
`image_dimension_quality_pricing`, OpenRouter `cost_usd` variants,
fal page). OpenRouter also bills $0.01 per input image (not
modelled). Verified 2026-09-02.

## `references: { id: "x-ai/grok-imagine-image-2.0", max: 3 },`

OpenRouter `supported_parameters.input_references` 0–3
(2026-09-02). OR bills $0.01 per input image on top (not modelled).

## `"meta/muse-image-1.0": {`

---

Meta — Muse Image 1.0
-----------------------------------------------------------------

Meta's agentic image model (2026-08-26): $0.01/img on Vercel AI Gateway (feed
`pricing.image`) and fal (page payload). OpenRouter lists it but
exposes no serving endpoint.
fal exposes aspect ratio only (no size control). Verified 2026-09-02.

## `constraints: null,`

Muse picks output dimensions from the aspect ratio; neither
provider exposes a size envelope, so none is claimed.

## `"recraft/recraft-v4.1": {`

---

Recraft — V4.1
-----------------------------------------------------------------

Universal: $0.035/img raster on every provider (Vercel AI Gateway feed
`pricing.image`, OpenRouter endpoint `cost_usd`, fal page payload),
verified 2026-09-02. Vector styles are $0.08 and a separate route on
fal/OpenRouter (`.../text-to-vector`, `recraft-v4.1-vector`) — not
catalogued; `styles: null` here means the raster route only.
OpenRouter org slug is `recraft`, not `recraft-ai`.

## `references: { id: "recraft/recraft-v4.1", max: 1 },`

OpenRouter `supported_parameters.input_references` 0–1
(2026-09-02).

## `"recraft/recraft-v3": {`

---

Recraft — V3
-----------------------------------------------------------------

$0.04/img raster on every provider (re-verified 2026-09-02; Recraft's
own pricing table agrees).

## Lyria 3 and Lyria 3 Pro — fal serving contracts

The existing `google/lyria-3` and `google/lyria-3-pro` top-level `provider`,
`input` and `output` fields describe their Replicate offering. They are not
universal claims that every provider accepts ten images or emits 48 kHz audio.
The fal bindings retain their independently sourced facts:

- [Lyria 3 API](https://fal.ai/models/fal-ai/lyria3/api) and
  [Lyria 3 Pro API](https://fal.ai/models/fal-ai/lyria3/pro/api) require a prompt
  and accept one optional `image_url`. Their published input schemas also expose
  `enable_safety_checker`; they do not expose separate duration, seed,
  output-count or lyrics fields. Tempo, structure and lyrics may be described in
  the prompt, which does not guarantee exact control.
- Both API pages describe MP3 at **44.1 kHz / 192 kbps**, rather than the
  Replicate-specific 48 kHz fields retained on the card. The standard model is a
  30-second clip; Pro is described as up to approximately three minutes. These
  output descriptions do not establish caller-selectable durations.
- Both schema pages declare an `audio` File object but show a URL string in their
  output examples; the [Pro playground](https://fal.ai/models/fal-ai/lyria3/pro)
  also shows a File object. The bindings record this discrepancy without
  declaring either example a complete behavioral guarantee. Optional `lyrics`
  may contain descriptions and other generated text, not a timed transcript.
- The existing regular fal prices remain unchanged:
  [Lyria 3](https://fal.ai/models/fal-ai/lyria3) publishes **$0.04 per audio**,
  and [Pro](https://fal.ai/models/fal-ai/lyria3/pro) publishes **$0.08 per audio**.
  They are per-output charges, not duration multipliers. Adding these serving
  facts does not change model identities, release dates or other providers.

## `pricing: { type: "per_run_flat", usd: 0.04 },`

Source: replicate.com/google/lyria-3 — "$0.04 per output audio file"

## `pricing: { type: "per_run_flat", usd: 0.08 },`

Source: replicate.com/google/lyria-3-pro — "$0.08 per output audio file"

## ElevenLabs model family and serving contracts

Verified on 2026-11-11 against the native
[model overview](https://elevenlabs.io/docs/overview/models),
[Vercel catalogue](https://ai-gateway.vercel.sh/v1/models),
[OpenRouter complete catalogue](https://openrouter.ai/api/v1/models?output_modalities=all)
and [fal ElevenLabs results](https://fal.ai/api/models?keywords=elevenlabs&size=100).
The cards cover the native model table, the still-available named legacy models,
and every ElevenLabs model in the Vercel and OpenRouter feeds. Native underscore
IDs and the existing `eleven_v3` / `eleven_text_to_sound_v2` identities are retained;
each provider keeps its own exact call ID. Voice design, voice conversion,
transcription and conversational voice agents are separate audio families.

### Compatibility and native contracts

Shared discovery metadata uses the Vercel Gateway `type` and `modalities`
vocabulary. The audio sections organize entries; they do not introduce new
request or event schemas. Native voice design and voice conversion have media
modalities but no invented baseline type. Vercel bindings retain the exact
`type` and `modalities` values from its published feed.

Provider-specific language coverage, character limits, commit strategies,
timestamps and format choices stay in their native binding's qualifications or
authoritative contract. New audio cards do not define a shared `transcription`
capability object, a display-language field or a copied output-format enum.
The two pre-existing cards retain their released v1 direct-provider fields,
with the sourced corrections below.

Request and result schema URLs point directly into the official
[ElevenLabs OpenAPI 3.1 document](https://api.elevenlabs.io/openapi.json),
[OpenRouter OpenAPI 3.1 document](https://openrouter.ai/openapi.json), and fal's
per-model queue OpenAPI documents, for example
[v4](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=elevenlabs%2Ftts%2Feleven-v4).
The JSON Pointer targets were resolved against the actual published documents.
Native schema keywords, enums and dialects are not rewritten as partial custom
parameter metadata. fal's result schema links describe result retrieval, not
the QueueStatus returned by queue submission.

The official native
[transcription](https://elevenlabs.io/docs/api-reference/speech-to-text/v-1-speech-to-text-realtime)
and [dialogue WebSocket](https://elevenlabs.io/docs/api-reference/text-to-dialogue/ttd-websocket)
references publish their AsyncAPI contracts. Streaming messages remain defined
there; the catalogue does not invent a shared event protocol. Voice conversion
is described in the native reference but is absent from the public OpenAPI
document inspected, so no machine-readable schema URL is guessed for that route.

### Native prices and output corrections

The [native API pricing page](https://elevenlabs.io/pricing/api) now publishes USD
prices rather than the old sound-effects credit counts:

- v4, v3 and Multilingual v2: **$0.08 per 1,000 characters**. v4 Turbo, v3
  Conversational, Flash and Turbo: **$0.04 per 1,000 characters**. The native
  `eleven_v3` card's former $0.10 rate is corrected; fal's independent $0.10 rate
  remains unchanged.
- Sound Effects: **$0.12 per minute**, normalized exactly to **$0.002 per second**.
  Music: **$0.15 per minute**, normalized exactly to **$0.0025 per second**.
  These amounts do not establish whole-minute rounding or a minimum charge.
- Scribe v3, v2 and v2 Medical: **$0.20 per input hour**. Scribe v3 Live and v2
  Realtime: **$0.22 per input hour**. Optional keyterms, transcript editing and
  the v3 Live keyterm library add charges. The batch API's percentage surcharge
  descriptions disagree with the price table's hourly add-ons, so only the
  undisputed base rates are recorded. The table does not name legacy Scribe v1;
  its version-specific native price remains unknown.
- Voice Changer: **$0.12 per input minute**. Voice Design is metered by preview
  text characters, but the [voice-design guide](https://elevenlabs.io/docs/eleven-creative/voices/voice-design)
  does not establish a version-specific regular USD rate; none is invented.
- Eleven Realtime: standard connected audio **$0.08/minute**, or **$0.16/minute**
  above the published concurrency allowance, plus token meters. Mini input/output
  is **$0.20/$6 per million tokens**; Max is **$1.80/$9**. Token prices remain
  structured in `token_pricing`; connected-audio rates and the concurrency
  condition remain sourced qualifications. No synthetic request parameter is
  introduced to express session/account concurrency context, and the token
  amounts alone are not the total session price.

The native [TTS](https://elevenlabs.io/docs/api-reference/text-to-speech/convert),
[dialogue](https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert),
[sound-effects](https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert)
and [voice-conversion](https://elevenlabs.io/docs/api-reference/speech-to-speech/convert)
references publish selectable MP3, PCM, WAV, Opus, mu-law and A-law formats.
The existing v3 and Sound Effects v2 cards therefore no longer imply MP3-only
output. Sample rate and bitrate describe the default output, not every selectable
format; some high-quality combinations require particular plans.

HTTP Text to Dialogue accepts up to ten voices and recommends at most 2,000
total text characters for reliable generation. This is separate from the model's
single-speaker character envelope. Conversational variants reference the
[dialogue WebSocket](https://elevenlabs.io/docs/eleven-api/guides/how-to/websockets/realtime-tdd),
whose guide demonstrates MP3 output; the HTTP format list is not silently copied
to it. The [music API](https://elevenlabs.io/docs/api-reference/music/compose)
defaults to 44.1 kHz / 128 kbps for v1 and 48 kHz / 192 kbps for v2 models.
Its 3–600 second `music_length_ms` range applies to prompt-based generation,
while v2 composition plans are chunk-based and enforce section durations.

### Provider-specific prices, limits and identity gaps

- Vercel and OpenRouter publish **$80/M characters** for v4, v3 and Multilingual
  v2, and **$40/M characters** for their lower-latency variants. OpenRouter's
  per-model endpoint metadata, for example
  [v3](https://openrouter.ai/api/v1/models/elevenlabs/eleven-v3/endpoints),
  confirms `pricing.discount: 0` for every added binding. Character units come
  from each model page, not the generic `prompt` field name or a launch banner.
- Vercel's feed records Scribe v2 at exactly **$0.000061112 per input second**;
  retain that decimal rather than replacing it with the rounded $0.22/hour
  display. OpenRouter's Scribe v2 and Medical endpoint metadata records exactly
  **$0.0000611111111111 per input second**. Neither is a per-token price.
- The Vercel feed leaves Scribe v2 Realtime pricing empty, but its
  [model page](https://vercel.com/ai-gateway/models/scribe-v2-realtime) publishes
  **$0.39 per hour of streamed audio**. The page supplies that price; an empty
  feed object does not mean free inference.
- Vercel's Music v2/v2.5 and Sound Effects v2 output-duration meters are
  **$0.0025/s** and **$0.002/s** respectively. Its Realtime Mini/Max bindings add
  **$0.0013334 per connected session second** to separate input, cached-input
  and output token meters. Preserve the exact feed amounts and separate meters.
- fal [v4](https://fal.ai/models/elevenlabs/tts/eleven-v4/api) and
  [v4 Turbo](https://fal.ai/models/elevenlabs/tts/eleven-v4-turbo/api) accept only
  **5,000 text characters** per request. Other providers' 10,000-character
  envelopes must not override these serving limits. fal's old
  [Sound Effects v2 schema](https://fal.ai/models/fal-ai/elevenlabs/sound-effects/v2/api)
  restricts durations to **0.5–22 seconds**, while the native API and fal's v3
  endpoint support up to 30 seconds. Both fal SFX schemas cap text at 450 characters.
- fal [Music v2](https://fal.ai/models/elevenlabs/music/v2) and
  [v2.5](https://fal.ai/models/elevenlabs/music/v2.5) cost **$0.60 per output
  minute, rounded up to the next whole minute**. A 30-second output therefore
  costs $0.60. This explicit rounding is preserved in `published_pricing`.
- fal's named [Scribe v1](https://fal.ai/models/fal-ai/elevenlabs/speech-to-text)
  costs **$0.03/minute**; its
  [Scribe v2](https://fal.ai/models/fal-ai/elevenlabs/speech-to-text/scribe-v2)
  costs **$0.008/minute**, with a 30% surcharge when using keyterms. The v3
  [multi-speaker dialogue endpoint](https://fal.ai/models/fal-ai/elevenlabs/text-to-dialogue/eleven-v3)
  is retained beside single-speaker TTS at its separately verified $0.10/1,000
  characters, with its different input contract qualified.
- fal's unversioned [voice changer](https://fal.ai/models/fal-ai/elevenlabs/voice-changer/api)
  and [music endpoint](https://fal.ai/models/fal-ai/elevenlabs/music/api) do not
  identify an exact native version or expose a model selector. The affected
  versioned cards record identity exclusions rather than guessing a binding.
  Utilities such as audio isolation, alignment and dubbing are not assigned
  invented native model IDs.

OpenRouter's [Models API documentation](https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties)
says the unfiltered endpoint defaults to text-output models. Audio absence
checks use `output_modalities=all`; Sound Effects v2 remains absent, while the
nine listed TTS models and two Scribe models have explicit bindings.

The native model overview contains conflicting Scribe v3 Live keyterm-library
limits: the feature summary says 100,000 terms, but the detailed section and
[dedicated keyterm-library guide](https://elevenlabs.io/docs/eleven-api/guides/how-to/speech-to-text/batch/keyterm-prompting)
specify 10,000. The card uses the more specific 10,000-term contract and qualifies
the conflict. Similarly, the current model reference and November 2 changelog
explicitly support SFX v3 looping, while the developer launch article still says
v2-only. The explicit current reference and changelog are used for looping.
The [voice-changer guide](https://elevenlabs.io/docs/overview/capabilities/voice-changer)
limits input segments to five minutes; this audio limit is recorded separately
from the unrelated character limits in the model overview's TTS table.

### Release provenance

| Models                     | First broad availability | First-party evidence                                                                     |
| -------------------------- | ------------------------ | ---------------------------------------------------------------------------------------- |
| Multilingual v2            | 2023-08-22               | [Announcement](https://elevenlabs.io/blog/eleven-multilingual-v2)                        |
| Turbo v2                   | 2023-11-09               | [Announcement](https://elevenlabs.io/blog/turbo-v2-is-here)                              |
| Turbo v2.5                 | 2024-07-19               | [Announcement](https://elevenlabs.io/blog/introducing-turbo-v25)                         |
| Flash v2 / v2.5            | 2024-12-18               | [Announcement](https://elevenlabs.io/blog/meet-flash)                                    |
| Scribe v1                  | 2025-02-26               | [Announcement](https://elevenlabs.io/blog/meet-scribe)                                   |
| Eleven v3                  | 2025-06-03               | [Public preview](https://elevenlabs.io/blog/eleven-v3)                                   |
| Voice Design v3            | 2025-06-25               | [Announcement](https://elevenlabs.io/blog/voice-design-v3)                               |
| Music v1                   | 2025-08-05               | [Announcement](https://elevenlabs.io/blog/eleven-music-is-here)                          |
| Scribe v2 Realtime         | 2025-11-11               | [Announcement](https://elevenlabs.io/blog/introducing-scribe-v2-realtime)                |
| Scribe v2                  | 2026-01-09               | [Announcement](https://elevenlabs.io/blog/introducing-scribe-v2)                         |
| Eleven v3 Conversational   | 2026-02-09               | [Named agent model addition](https://elevenlabs.io/docs/changelog/2026/2/9)              |
| Music v2                   | 2026-05-26               | [Public product launch](https://elevenlabs.io/blog/introducing-music-v2)                 |
| Music v2.5                 | 2026-09-11               | [Announcement](https://elevenlabs.io/blog/music-v2-5-model)                              |
| Scribe v2 Medical          | 2026-09-22               | [General availability](https://elevenlabs.io/blog/scribe-v2-medical-generally-available) |
| Eleven v4 / v4 Turbo       | 2026-09-28               | [Announcement](https://elevenlabs.io/blog/eleven-v4)                                     |
| Eleven Realtime Mini / Max | 2026-11-02               | [Broad availability](https://elevenlabs.io/docs/changelog/2026/11/2)                     |
| Sound Effects v3           | 2026-11-02               | [Broad availability](https://elevenlabs.io/docs/changelog/2026/11/2)                     |
| Scribe v3 / v3 Live        | 2026-11-10               | [Announcement](https://elevenlabs.io/blog/scribe-v3)                                     |

Music v2's public product launch precedes its
[2026-06-15 API availability](https://elevenlabs.io/docs/changelog/2026/6/15).
Music v2's earlier public product date is used. Realtime and Sound Effects v3
require a different distinction: the
[October 19 changelog](https://elevenlabs.io/docs/changelog/2026/10/19) describes
a gradual Realtime rollout, while the
[November 2 changelog](https://elevenlabs.io/docs/changelog/2026/11/2) explicitly
opens both Realtime models and SFX v3 to every workspace. The earlier Realtime
and SFX announcements do not prove broad access during that rollout, so their
release dates use November 2. Provider onboarding dates and opaque `created`
timestamps are not substituted for model availability.

No exact variant launch day was established for `eleven_multilingual_ttv_v2`,
`eleven_multilingual_sts_v2` or `eleven_english_sts_v2`. Their documented native
endpoints carry `release.date: null` and `basis: "provider_endpoint"`; a generic
Voice Design or Voice Changer product launch does not prove the exact v2 date.
The existing Sound Effects v2 release provenance is preserved.

## `"tripo/rig-v2.5": {`

Follow the documented compatibility table, not its contradictory biped example.

## `"google/veo-3.1": {`

---

Google — Veo 3.1
-----------------------------------------------------------------

## `vercel: {`

Vercel AI Gateway — vercelAiGateway.videoModel(id), image-to-video. The
Vercel AI Gateway meters both audio modes and sells 4K; the matrix is
identical to fal's. Verified against Vercel AI Gateway's own
/v1/models feed (`video_duration_pricing`) on 2026-09-02 — the
previous card claimed "audio-on only, ≤1080p", which the feed
contradicts.

`silent` is catalogued as provider truth but is not yet
reachable on Grida's hosted route: the video wire carries no
audio-mode field, so `generateVideo` prices the card's default
mode ([`editor/lib/ai/server.ts`](https://github.com/gridaco/grida/blob/main/editor/lib/ai/server.ts) in gridaco/grida). `"4k"` IS reachable — the
request path maps a 2160 short edge to that label and today
rejects it for want of a rate.
https://vercel.com/ai-gateway/models/veo-3.1-generate-001

## `fal: {`

fal.ai — image-to-video endpoint `fal-ai/veo3.1/image-to-video`; the
separate text-to-video endpoint `fal-ai/veo3.1` is also catalogued. Rate
matrix is identical to the Vercel AI Gateway's: $0.40/s audio and
$0.20/s silent at 720p/1080p, $0.60/$0.40 at 4K.
https://fal.ai/models/fal-ai/veo3.1/image-to-video

## `openrouter: {`

OpenRouter — async `/api/v1/videos` (job → poll → unsigned url).
Text-to-video + image-to-video; native audio. "from $0.40/s"
(verified 2026-06-29, https://openrouter.ai/google/veo-3.1).

## `"google/veo-3.1-fast": {`

---

Google — Veo 3.1 Fast
-----------------------------------------------------------------

Same envelope as Veo 3.1 (16:9/9:16, 4/6/8s, native audio, ≤4K) at
~2.7x lower cost. Rate matrix is identical on Vercel AI Gateway and fal —
Vercel AI Gateway feed `video_duration_pricing` and fal's stated per-second
rates, verified 2026-09-02.

## `"google/veo-3.1-lite": {`

---

Google — Veo 3.1 Lite
-----------------------------------------------------------------

The budget Veo: 720p/1080p only, 4/6/8s, native audio. Rates
identical on Vercel AI Gateway and fal (verified 2026-09-02). Vercel AI Gateway
supports both text and image input (FAQ verified 2026-09-07); the fal binding
requires an image.

## `"alibaba/wan-3.0": {`

---

Alibaba — Wan 3.0
-----------------------------------------------------------------

Per-second by resolution, audio bundled into the rate (Vercel AI Gateway
feed has no audio axis; fal exposes an `audio` toggle but bills the
same). Identical on Vercel AI Gateway and fal, verified 2026-09-02. 2–30s.

## `"bytedance/seedance-2.0": {`

ByteDance — Seedance 2.0
-----------------------------------------------------------------

## `providers: {`

NO Vercel AI Gateway binding, deliberately. Vercel AI Gateway serves
`bytedance/seedance-2.0` but meters it PER TOKEN
(`video_token_pricing`: $7.00/MTok at 480p/720p, $7.70 at 1080p,
$4.00 at 4K; reduced with video input; "minimum token floors based
on output duration"). `PerSecondPricing` cannot express that, the
hosted route pre-prices rate×duration, and ByteDance publishes no
tokens-per-second figure — so there is no honest per-second rate,
and the per-second Vercel AI Gateway binding this card shipped with was
invented. Withheld until the hosted path can meter post-flight;
hosted requests fail with "not available on the hosted provider".
See gridaco/grida#1019 (Blocker A). Feed checked 2026-09-02.

## `fal: {`

fal — image-to-video. fal also meters tokens underneath
($0.014/1K), but states a per-second price for the two
resolutions it prices: $0.3034/s @720p, $0.682/s @1080p, audio
bundled. Those are fal's own figures, not a conversion of ours.
https://fal.ai/models/bytedance/seedance-2.0/image-to-video

## `openrouter: {`

OpenRouter — async `/api/v1/videos`. Flat $0.06726/s (verified
2026-06-29, https://openrouter.ai/bytedance/seedance-2.0) — far
below Vercel AI Gateway's per-resolution rate (the proprietary-pricing-
diverges finding, #908). No separate silent meter surfaced.

## `"bytedance/seedance-2.5": {`

---

ByteDance — Seedance 2.5
-----------------------------------------------------------------

Newer generation (2026-07-31), NOT a drop-in successor: ~55% more
per token on Vercel AI Gateway ($10.70/MTok at 480p/720p, $11.70 at 1080p
vs 2.0's $7.00/$7.70), ~56–71% more per second on fal, and no 4K.
It buys 4–30s clips, video-editing and extend-video. 2.0 is cheaper
and serves 4K. Vercel AI Gateway bills tokens, so there is no comparable
per-second Vercel AI Gateway meter here. fal states per-second prices, audio bundled.

## `fal: {`

fal's stated rates: $0.2205/s @480p, $0.4730/s @720p, $1.164/s
@1080p (fal meters $0.0214/1K tokens underneath). 2026-09-02.
https://fal.ai/models/bytedance/seedance-2.5/image-to-video

## `"xai/grok-imagine-video-1.5": {`

---

SpaceXAI — Grok Imagine Video 1.5
-----------------------------------------------------------------

Image-to-video only (no t2v, per SpaceXAI docs); native lip-synced audio
bundled into the rate. Per-second by resolution, identical on Vercel AI Gateway
(no markup) and fal: $0.08/s @480p, $0.14/s @720p, $0.25/s @1080p.
Both also bill $0.01 per input image, captured separately from the
output meter.

## `vercel: {`

Vercel AI Gateway — image-to-video; mirrors SpaceXAI's list price (no markup).
Vercel AI Gateway namespaces every SpaceXAI model under `spacexai/`, so the
call id deliberately differs from this card's canonical `xai/` id.
https://vercel.com/changelog/grok-imagine-video-1-5-on-ai-gateway

## `fal: {`

fal.ai — image-to-video endpoint; same per-second rate.
https://fal.ai/models/xai/grok-imagine-video/v1.5/image-to-video

## `pricing: { type: "per_token_input", input: 0.15 },`

VERIFY before prod: models.dev lists no per-1M price for
gemini-embedding-2 yet; using the gemini-embedding-001 family
input rate ($0.15 / 1M) as a conservative stand-in.

## Text labs and Vercel endpoints (2026-10-13)

Text cards identify the lab named by their existing first-party release source:
OpenAI, Anthropic, or Google. Their exact serving IDs are verified against
[Vercel's public model discovery](https://ai-gateway.vercel.sh/v1/models),
which lists all 17 recorded text models. These identifiers record availability,
not a routing preference. Existing model release dates are unchanged. Standard
serving prices, bands and limits are qualified separately below.

## fal input variants (2026-10-13)

Bindings list the text and image variants documented on their exact fal API
pages. Each endpoint includes its own source URL; existing `references` fields
remain unchanged. GPT Image 2's ID is corrected to `openai/gpt-image-2` from
[fal's API example](https://fal.ai/models/openai/gpt-image-2/api); the overview's
hand-written quick start still shows `fal-ai/gpt-image-2`, which disagrees with
the generated API documentation. The generated endpoint-specific API example
is the more specific source. This correction does not change prices.

## Tripo rig check

[Tripo's rig-check documentation](https://developers.tripo3d.ai/en/docs/animations-rig-check)
identifies the operation and lab but does not establish its first public release
day. It carries `basis: provider_endpoint` and `date: null`, as do the rigging
endpoints; a consumer must not substitute its own integration date.

## Media endpoint parameters and limits (2026-10-13)

The recorded fal image, video and 3D variants now include native parameter facts
from their endpoint-specific API pages and public OpenAPI documents. Each
endpoint's `source_url` identifies that variant; a parameter with a different
source carries its own `source_url`. Names such as `image_size.width` denote
native nested fields. An `image_size` preset enum is the published string-option
list, not a complete validator for its string-or-object input.

Model-specific `x-fal` size metadata takes precedence over generic `ImageSize`
component bounds. The generic component alone does not establish a model's
intrinsic envelope. Area and aspect bounds are recorded only where the exact
endpoint publishes them. In particular:

- [Seedream 5.0 Lite's input schema](https://fal.ai/models/bytedance/seedream/v5/lite/text-to-image/api)
  explicitly states a 2560×1440 to 4096×4096 total-area range. Its below-floor
  scaling behavior is separate from that supported output range.
- Seedream edit's ten references and Grok Image edit's five references come from
  their exact endpoint schema descriptions, which are more specific than the
  missing JSON `maxItems` keywords. Nano Banana 2 and Pro's fourteen-reference
  limits come from their respective [Nano Banana 2 edit overview](https://fal.ai/models/fal-ai/nano-banana-2/edit)
  and [Nano Banana Pro edit overview](https://fal.ai/models/fal-ai/nano-banana-pro/edit).
- [Flux Pro's edit overview](https://fal.ai/models/fal-ai/flux-2-pro/edit) publishes
  nine references and 9MP total input. Flux Max's corresponding reference count
  is unspecified. Neither edit schema publishes the generation variant's
  `x-fal` dimension extension, so those generation bounds are not copied to edit.
- Flux and Recraft do not publish a `num_images` parameter in these endpoint
  schemas. Unpublished seed bounds and reference counts remain absent. A missing
  fact does not establish unlimited input or an intrinsic model limit.

### Intrinsic envelope corrections

[BytePlus's Seedance 2.0 documentation](https://docs.byteplus.com/en/docs/modelark/seedance-2-0)
and its [video-generation tutorial](https://docs.byteplus.com/id/docs/modelark/video-generation-tutorial)
establish the 4–15-second duration range and six aspect ratios: 21:9, 16:9, 4:3,
1:1, 3:4 and 9:16. The old five-second minimum and incomplete ratio list are
corrected. The exact fal text and image variants independently agree.

Gemini 3 Pro Image's inherited 1536-pixel edge limit is withdrawn. Its
[fal generation schema](https://fal.ai/models/fal-ai/nano-banana-pro/api) and
[edit schema](https://fal.ai/models/fal-ai/nano-banana-pro/edit/api) document
1K/2K/4K resolution choices. Those tier labels do not establish a universal
per-edge maximum: dimensions also depend on aspect ratio. No replacement
intrinsic envelope is inferred from another model's output-size table.

Flux Max's copied Pro edge envelope is also withdrawn. The
[lab overview](https://docs.bfl.ml/flux_2/flux2_overview) says up to 4MP without
establishing an exact pixel conversion. The
[fal generation schema](https://fal.ai/models/fal-ai/flux-2-max/api) independently
publishes 256–2560 per edge, steps of 16, and 4,194,304 total pixels. These are
provider-endpoint facts, not a conversion of the lab's 4MP statement.

### Variable fal image prices

The existing baseline `usd`, `type` and average-cost fields are unchanged.
Additive fields describe the published variable portions of those schedules:

- [Flux Pro](https://fal.ai/models/fal-ai/flux-2-pro/edit) bills $0.03 for the first
  output megapixel and $0.015 per additional input/output megapixel, rounded up.
  Its examples price 1024×1024 at $0.03 and 1920×1080 at $0.045. The first-unit
  scope is `output`; no precise universal pixels-per-megapixel conversion is
  inferred from those examples.
- [Flux Max](https://fal.ai/models/fal-ai/flux-2-max/edit) bills $0.07 for the first
  processed megapixel and $0.03 for each additional megapixel, including inputs.
  Its first-unit scope is `processed`. No rounding rule is copied from Pro.
- [Nano Banana 2](https://fal.ai/models/fal-ai/nano-banana-2) retains $0.08 per image.
  Published multipliers are 0.75× for 0.5K, 1.5× for 2K and 2× for 4K. Web search
  adds $0.015 and high thinking adds $0.002 when used. The
  [edit page](https://fal.ai/models/fal-ai/nano-banana-2/edit) states the same terms.
- [Nano Banana Pro](https://fal.ai/models/fal-ai/nano-banana-pro) retains $0.15 per
  image; 4K costs 2× and web search adds $0.015 when used. Its
  [edit page](https://fal.ai/models/fal-ai/nano-banana-pro/edit) agrees. No additional
  thinking fee or special 2K multiplier is inferred.

### Native 3D operation facts

Tripo generation, rigging and rig-check variants carry their own native API paths,
version enums and parameter facts. The sources are Tripo's separate
[P text-generation](https://developers.tripo3d.ai/en/docs/generation-text-to-model/p),
[P image-generation](https://developers.tripo3d.ai/en/docs/generation-image-to-model/p),
[P multiview](https://developers.tripo3d.ai/en/docs/generation-multiview-to-model/p),
[standard text-generation](https://developers.tripo3d.ai/en/docs/generation-text-to-model/standard),
[standard image-generation](https://developers.tripo3d.ai/en/docs/generation-image-to-model/standard),
[standard multiview](https://developers.tripo3d.ai/en/docs/generation-multiview-to-model/standard),
[rigging](https://developers.tripo3d.ai/en/docs/animations-rig) and
[rig-check](https://developers.tripo3d.ai/en/docs/animations-rig-check) pages.
Multiview is image input; its native path distinguishes the operation. Its
task-ID, four-slot legacy and named-view input forms do not justify one universal
array cardinality. H3.1's 2,000,000-face detailed bound does not replace its
1,500,000-face standard bound. No new seed limits or undocumented output-format
parameter are invented. The `fast` texture option requires the documented
`v3.5-20260815` texture version.

The fal [Hunyuan image](https://fal.ai/models/fal-ai/hunyuan-3d/v3.1/pro/image-to-3d/api),
[Hunyuan text](https://fal.ai/models/fal-ai/hunyuan-3d/v3.1/pro/text-to-3d/api) and
[TRELLIS.2](https://fal.ai/models/fal-ai/trellis-2/api) endpoints likewise record
their native input types, enums and bounds. Hunyuan's image-dimension prose
describes the reference input; it is not an output-image envelope. TRELLIS.2's
resolution, mesh, texture, sampling, guidance and UV parameters retain their
published units and bounds. These partial parameter maps do not claim to replace
the providers' complete request schemas or cross-field validation rules.

#### Tripo H3.5 Preview

Tripo announced the [public model preview](https://www.tripo3d.ai/ko/blog/tripo-h3-5)
on 2026-11-25. Its [English announcement index](https://www.tripo3d.ai/blog/category/announcements)
confirms the date. The English article shows a December 2 update date. The
API's `v3.5-20261108` identifies the snapshot.

The [H3.5 Preview API](https://developers.tripo3d.ai/en/docs/h35-model) defines
the exact binding, the 2M standard and 5M detailed triangle limits, and
`upscale` (off by default). The 20,000-face recommendation is advisory.
The preview excludes quad and smart low-poly. The single-image route documents
PNG, JPEG and WebP up to 20 MB. The native multiview route accepts named views
with front and at least one other view. Native results document a signed model
URL and a rendered preview, with a generated concept-image field specific to
text. The H3.5 result example uses GLB.

Tripo's [global API price list](https://developers.tripo3d.ai/en/pricing) and
[H3.5 price matrix](https://developers.tripo3d.ai/en/docs/h35-model#pricing-preview-period)
are the current public pay-as-you-go rates for the Preview. The
[billing docs](https://developers.tripo3d.ai/en/docs/billing) give the
$0.01-per-credit conversion. The geometry add-on is 15 credits. Generate Parts
adds 30 credits and requires `texture=false` and `pbr=false`. The preview price
matrix lists `upscale` without an extra fee. Post-Preview rates are unknown.

Fal independently quotes $0.30 without textures, $0.40 for standard, $0.50 for
detailed and $0.60 for extreme textures. These are alternative texture tiers.
Detailed geometry adds $0.15 on each route.
[Fal text](https://fal.ai/models/tripo3d/h3.5/text-to-3d) ·
[Fal image](https://fal.ai/models/tripo3d/h3.5/image-to-3d) ·
[Fal multiview](https://fal.ai/models/tripo3d/h3.5/multiview-to-3d).
The [fal multiview schema](https://fal.ai/models/tripo3d/h3.5/multiview-to-3d/api)
documents a positional array of 2–4 image URLs in front, left, back, right order
with the front required. Fal documents `model_mesh` as GLB or FBX, with
`model_urls` for available variants and a preview render field.

## Published image output calculators and examples (2026-10-13)

The GPT Image 2 and GPT Image 2.5 cards record the calculator in
[OpenAI's image generation guide](https://developers.openai.com/api/docs/guides/image-generation),
including its [published JavaScript](https://developers.openai.com/_astro/GptImageTokenCalculator.react.DukR73TZ.js).
That source supplies the quality coefficients, area constants, ties-to-even
short-axis rounding and final upward token rounding. The examples are estimates
from that calculator, not measured usage or guaranteed whole-request prices.
They exclude text/image inputs, reasoning and partial-image output charges.
Exact output-token examples were verified with the calculator rather than inferred
by dividing a rounded USD price by the token rate.

The GPT Image 2.5 cards also retain all six published size rows from fal's
[Flare](https://fal.ai/models/openai/gpt-image-2.5/flare/text-to-image) and
[Sunburst](https://fal.ai/models/openai/gpt-image-2.5/sunburst/text-to-image)
price tables. Their `1920x1080` row conflicts with the documented requirement that
both dimensions be divisible by 16: 1080 is not. That quoted USD example remains
source-backed, but has no `output_tokens` value. OpenAI's calculator UI rejects
that size; calling only its unvalidated arithmetic function is not evidence of
an admissible request. Example dimensions must therefore be checked against the
model and endpoint constraints before use.

[fal's GPT Image 2 page](https://fal.ai/models/openai/gpt-image-2) bills text and
image tokens, so its binding now records token rates instead of treating the
rounded per-image examples as a fixed tariff. All three fal GPT Image bindings
publish the same six native token rates and say total cost rounds upward to
`$0.0001`, recorded as `rounding_usd`. A rounded example is not an exact total
request maximum. OpenAI's separately published cached-input rates apply to its
Responses image-generation tool, not direct Images API requests; recording a
provider's cache price does not promise a cache hit or cached billing on every API.

The six fal image endpoints' option bounds come from their endpoint-specific
public OpenAPI schemas. Image 2 allows at most four outputs; Image 2.5 allows ten.
Prompt bounds are character counts, not bytes or tokens. The shared generic
`ImageSize` definition permits larger dimensions, but the model-specific size
description and OpenAI guide impose the stricter 3840px edge, pixel-area,
16px-step and aspect constraints recorded on the endpoints. No undocumented
minimum number of reference images is inferred from an array being required.

## Vision tokenization parameters (2026-10-13)

[OpenAI's vision guide](https://developers.openai.com/api/docs/guides/images-vision)
explicitly lists GPT-5.5, GPT-5.6 Sol/Terra/Luna and GPT-6 Astra as 32px patch
models with a 1.2 token multiplier. It also supplies detail-specific resizing
limits and the separate 30,000-patch rejection threshold. Low detail fits within
512px on each side; a 256-patch allowance can be derived from that square, but is
not recorded as an independently published patch budget. The guide does not
qualify GPT-5.5 Pro's patch formula, so that card has no invented formula.

[Claude's vision guide](https://platform.claude.com/docs/en/build-with-claude/vision)
identifies 28px visual-token patches, a 2576px long edge and a 4784 visual-token
ceiling for Claude 4.7 and later. These are processing limits: oversized native
images may be downscaled before tokenization.

[Google's media-resolution guide](https://ai.google.dev/gemini-api/docs/media-resolution)
labels the Gemini 3 family token counts approximate. The cards preserve that
qualification and each resolution's published budget, including the 2240-token
`ultra_high` budget. That maximum is not a fixed billable count for every image.
These parameters describe provider tokenization. Preflight estimates do not
establish final charges.

## Text provider references and regular pricing (2026-10-13)

All 17 text cards retain independent native, Vercel and OpenRouter bindings.
The native model pages establish exact IDs and synchronous limits. Claude's
[pricing table](https://platform.claude.com/docs/en/about-claude/pricing) separates
five-minute and one-hour cache writes. Google's
[Standard pricing](https://ai.google.dev/gemini-api/docs/pricing) excludes optional
cache storage, grounding and alternate service tiers. Native and intermediary
limits and input-length bands intentionally remain distinct; a native reference
is a presentation choice, not a routing preference.

[Vercel's model feed](https://ai-gateway.vercel.sh/v1/models) supplies serving
limits and supported capabilities. Prices were checked against each model's
public page for regular-rate qualification. The
[Gemini 3.7 Flash](https://vercel.com/ai-gateway/models/gemini-3.7-flash) and
[Gemini 3.8 Flash](https://vercel.com/ai-gateway/models/gemini-3.8-flash) pages
publish explicit list tiers of $1.50 input, $7.50 output and $0.15 cached input
per million tokens. These replace discounted feed values; they are not inferred
by reversing a percentage. OpenRouter's corresponding model pages independently
publish the same list rates. Standard/global pricing excludes regional premiums,
optional tools and alternate service tiers.

[OpenRouter's model feed](https://openrouter.ai/api/v1/models) supplies its exact
IDs, modalities, limits and capabilities. Each model page qualifies the rates;
provider input-length boundaries are preserved exactly. The
[GPT-5.6 Sol endpoint listing](https://openrouter.ai/api/v1/models/openai/gpt-5.6-sol/endpoints)
independently establishes the recorded Standard rates and tiers. Time-based
cache-storage rates are not per-token cache-write prices.

The native [GPT-5.6 Sol page](https://developers.openai.com/api/docs/models/gpt-5.6-sol)
and [OpenAI pricing](https://developers.openai.com/api/docs/pricing) qualify the
visible native rate as promotional without publishing a regular replacement.
That binding therefore omits pricing; unknown does not mean free. Its Vercel and
OpenRouter prices remain independently sourced. No discount schedule is tracked.
GPT-5.5 Pro has no invented native cache discount or unverified native
long-context price; intermediary bands remain separate provider facts.

## TRELLIS.2 distribution (2026-10-13)

Microsoft's [official repository](https://github.com/microsoft/TRELLIS.2) links
the [TRELLIS.2-4B weights](https://huggingface.co/microsoft/TRELLIS.2-4B).
The [code license](https://github.com/microsoft/TRELLIS.2/blob/main/LICENSE)
and the weight model card both identify MIT; these are recorded separately.
The Hugging Face model metadata reports `gated: false`, so the published weight
access is recorded as public. Dependency licenses remain separate from these
artifact licenses. Distribution links do not establish a hosted inference API,
free inference or permission for every possible use.

## Provider coverage and non-text differences (2026-10-13)

All existing cards are retained. Provider coverage was checked against
[OpenRouter discovery](https://openrouter.ai/api/v1/models) and its image, video
and embedding feeds, [Vercel discovery](https://ai-gateway.vercel.sh/v1/models),
and fal's endpoint catalogue. Exact aliases matter: OpenRouter's Muse and Lyria
preview IDs differ from canonical card IDs. `not_listed` records absence from
those inspected public listings, not a promise that a provider will never offer
an equivalent endpoint. fal coverage is restricted to media.

Native references now identify actual lab APIs, including BytePlus for ByteDance,
Google Developer API, Meta, BFL, Recraft, xAI and Alibaba. Open weights do not
invent a lab-hosted API. Native and reseller prices retain their own meters:

- OpenRouter GPT Image 2 uses separate text-input, image-input and image-output
  token meters. Its 2.5 endpoints now list transparency; its Image 2 endpoint
  lists only `auto` and `opaque`.
- Seedance video-token SKUs replace an inaccurate OpenRouter per-second estimate.
  Input-video, resolution and audio variants remain distinct. BytePlus's current
  [pricing page](https://docs.byteplus.com/en/docs/ModelArk/model-pricing)
  publishes Seedream Pro's 2.61-million-pixel threshold; older indexed material
  differs. The dated native model ID is retained.
- Google's [regular embedding prices](https://ai.google.dev/gemini-api/docs/pricing)
  distinguish text, image, audio and video inputs. A provider that only publishes
  some meters does not inherit the others by assumption.
- [BFL pricing](https://bfl.ai/pricing) distinguishes first versus additional/input
  megapixels, ceiling rounding, pixel units and capped input sizes. Its flat
  FLUX 1.1 image price is not fal's megapixel price. Native xAI input-image charges
  and Alibaba's documented International-region regular rates remain qualified.

fal Tripo P2, native Tencent Hunyuan and native Bria retain verified endpoints
without an invented regular USD price. Bria's hosted checkpoint is not pinned by
its API reference. OpenRouter Muse's image-specific endpoint metadata is empty;
its general endpoint token meters do not establish image parameter parity.
These gaps are explicit qualifications, not zero-price defaults or passed paid
behavior tests. Real-ESRGAN's official code link is distribution metadata, not
an invented native hosted provider.

## Grida public service bindings (2026-10-13)

Grida bindings cover its existing 40 models and the rig-check operation; the
other 21 retained model cards do not claim Grida availability. Public
[model discovery](https://gateway.grida.ai/v1/models),
[endpoint discovery](https://gateway.grida.ai/v1/endpoints), and
[operation schemas](https://gateway.grida.ai/schemas/operations.json) establish
service identities and contracts. Discovery requires authentication. Synchronous
image, asynchronous video and specialized operation interfaces stay explicit;
these bindings do not imply another provider's parameter compatibility.

`published_pricing` records advertised USD per named quantity, including bands,
conditions and rounding. Provider-specific normalized quantities are not raw
image counts or guaranteed per-request totals. Source unit identifiers are
preserved. Grida's Gemini 3.7/3.8 Flash bindings omit prices: the inspected
discovery does not independently establish a regular, non-promotional schedule.
Another provider's regular rates are not evidence of Grida's advertised rates.
Other recorded service rates match the inspected discovery.
This catalogue describes public service facts without supplier selection or
private financial policy.

## GPT-6 Sol, Luna and GPT-6.1 Sol (2026-10-13)

OpenAI's [Sol and Luna announcement](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
and [DevDay announcement](https://openai.com/index/devday-2026-recap/) establish
their September 22 and September 29 releases. The native model pages for
[Sol](https://developers.openai.com/api/docs/models/gpt-6-sol),
[Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) and
[6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol) establish
standard regular prices, cache meters and reasoning/API differences. The new
prices are regular rates, not the preceding generation's promotion.

All three support tools in Responses. Native Chat Completions supports tools
only with explicit `none` reasoning for Sol and Luna, and does not support tools
for 6.1 Sol. A model-level `tools: true` is therefore not a promise about every
API interface. Native endpoint records describe Responses; qualifications retain
the Chat Completions restrictions.

[Vercel discovery](https://ai-gateway.vercel.sh/v1/models) preserves the native
long-context boundary of 272001 input tokens, while
[OpenRouter discovery](https://openrouter.ai/api/v1/models) reports its override
at 272000. Provider bindings preserve that difference. Cache writes and reads
are separate meters; 6.1 Sol's cached-input rate is half Sol's.

OpenAI's [vision guide](https://developers.openai.com/api/docs/guides/images-vision)
confirms image formats but does not name these three models in its multiplier
and detail-sizing tables. Their image-input capability is recorded, but no
image-tokenization formula is copied from Astra or GPT-5.6.

## Gemini Nano Banana 2.1 (2026-10-13)

The [native model specification](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1)
records October 6 availability, 14 reference images, 1K/2K/4K outputs and the
image-token table. Unlike Nano Banana 2, 512px output is not offered.
[Google pricing](https://ai.google.dev/gemini-api/docs/pricing) separates input,
text/thinking output, image output and search grounding.

[fal's editing page](https://fal.ai/models/google/nano-banana-2.1/edit) publishes
token rates for both generation and editing. Its small-prompt image examples are
not flat charges: prompt and input tokens repeat for each generated image,
thinking adds text-output tokens, and search results add input tokens. The
[generation schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=google/nano-banana-2.1)
and [editing schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=google/nano-banana-2.1/edit)
retain exact controls. fal lists `seed`, while native Google Cloud declares it
unsupported; no deterministic behavior or parameter portability is inferred.

[Vercel discovery](https://ai-gateway.vercel.sh/v1/models) lists resolution-based
output-image price examples and text-token rates. No image-token rate is inferred
from Google's price. [OpenRouter discovery](https://openrouter.ai/api/v1/models)
publishes separate image-output token pricing and different context/output
limits, which remain provider-specific. None of the four new cards claims Grida
availability before the public service offers them. No paid inference was used
to establish these facts.

## Gemini Nano Banana 3 (2026-12-09)

The [Google Cloud model specification](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3)
dates the model release to December 8, 2026 and documents the native token limits,
resolutions and input modalities. The
[Gemini Developer API pricing page](https://aistudio.google.com/docs/pricing#gemini-nano-banana-3)
publishes separate Standard input, text/thinking output, image output and grounding
rates. Its SVG output uses the same text and image token rates.

The [Google raster layering guide](https://docs.cloud.google.com/gemini/platform/models/capabilities/transparent-images#decompose-an-image-into-raster-layers)
documents prompt-directed back-to-front decomposition into aligned raster layers.
The [Google SVG guide](https://docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering)
documents a single-turn operation with a self-contained SVG, a flattened PNG
preview and a preview-only fallback. Its image references are PNG, JPEG or WebP.

fal publishes the same token rates on its
[generation](https://fal.ai/models/google/nano-banana-3),
[editing](https://fal.ai/models/google/nano-banana-3/edit),
[raster decomposition](https://fal.ai/models/google/nano-banana-3/layer-decomposition)
and [SVG layering](https://fal.ai/models/google/nano-banana-3/svg-layering)
listings. The [edit OpenAPI schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=google/nano-banana-3/edit)
leaves the maximum reference count unspecified. The
[raster OpenAPI schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=google/nano-banana-3/layer-decomposition)
specifies a requested 3–6 layers, with four by default. The
[SVG OpenAPI schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=google/nano-banana-3/svg-layering)
requires an SVG artifact and makes the PNG preview optional. Google's preview-only
fallback belongs to its native contract.

[OpenRouter's image listing](https://openrouter.ai/api/v1/images/models) specifies
one output image and up to 14 references for the dedicated image API. The
[Vercel listing](https://ai-gateway.vercel.sh/v1/models) classifies the binding as
language with text/image input and output, and publishes image prices by
resolution. Both entries keep their own documented interfaces and limits.

Grida's [model discovery](https://gateway.grida.ai/v1/models/google/gemini-nano-banana-3)
and [operation schemas](https://gateway.grida.ai/schemas/operations.json) were verified
on December 10, 2026. The binding covers image generation, multi-reference editing,
[raster decomposition](https://gateway.grida.ai/v1/endpoints/image.google.gemini-nano-banana-3.layer-decomposition),
and [SVG layering](https://gateway.grida.ai/v1/endpoints/image.google.gemini-nano-banana-3.svg-layering).
All four operations publish a rate of USD 0.001 per measured usage mill. The raster
result schema leaves layer positions and compositing order unspecified.

Grida's Media cost column shows a USD 0.045 estimate for one 1K generation and a
USD 0.05 estimate for one 1K edit with two PNG references. Both reflect a single
reviewed request per scenario, rounded up to the nearest half cent.
[Grida model catalogue](https://grida.co/ai/models?q=Nano%20Banana%203)

## Grida provider discovery — 2026-10-14

Authenticated [Grida model discovery](https://gateway.grida.ai/v1/models),
[operation schemas](https://gateway.grida.ai/schemas/operations.json) and the
[public API reference](https://gateway.grida.ai/llms.txt) were checked together.
They confirm Grida bindings for GPT-6 Sol, GPT-6 Luna, GPT-6.1 Sol and Gemini Nano
Banana 2.1. The three text bindings are text-only on Grida; native image-input
capabilities remain recorded separately. Nano Banana 2.1 exposes generation and
reference editing through distinct schema-linked operations.

Grida discovery also publishes separate cache-write price components for
GPT-5.6 Sol/Terra/Luna and GPT-6 Astra, and regular token schedules for Gemini
3.7 Flash and 3.8 Flash. These replace the earlier Grida price qualifications.
All prices here are the advertised USD schedule, with exact billing meters and
input-length bands; no inference cost is reconstructed from an example output.
This verifies public discovery and contract metadata, not exhaustive inference
behavior. Other providers' records, model release dates and intrinsic facts are
unchanged.

## GPT-6 Luna Decisions

`openai/gpt-6-luna-decisions` is a decision offering, separate from
`openai/gpt-6-luna` text generation. OpenAI's
[changelog](https://developers.openai.com/api/docs/changelog) dates the public beta
of `gpt-6-luna` through `/v1/decisions` to 2026-10-06; this is a
`provider_endpoint` release, not a second underlying model launch.

The [native guide](https://developers.openai.com/api/docs/guides/decisions)
establishes predicate/choice/score semantics and input-only pricing at $0.10/M.
It explicitly excludes cache-read, cache-write and output charges while retaining
regional premiums and long-context input multipliers. The linked
[Standard pricing table](https://developers.openai.com/api/docs/pricing) gives
GPT-6 Luna's doubled input rate above 272000 tokens. No chat cache/output rates,
tools, generation limits or reasoning parameters are copied into the decision
card. Probability estimates are not application-specific calibration guarantees;
thresholds require the consumer's own labeled examples.

The native image documents conflict: the
[API reference](https://developers.openai.com/api/reference/resources/decisions/methods/create)
accepts both inline and hosted HTTP(S) images, while the guide accepts only inline
images. Both agree on inline images, user-message input and no file IDs. The
binding leaves `image_input_forms` unrecorded and retains this qualification
instead of claiming a resolved complete transport contract. The exact reference
establishes typed boolean/string choices and 2–255 choices; score-level limits
are omitted where the native reference does not establish them.

[Vercel's compatible endpoint](https://vercel.com/docs/ai-gateway/sdks-and-apis/openai-decisions)
requires inline images, accepts 1–255 choices and 2–10 score levels, and rejects
boolean/string spelling collisions. Refused questions retain their positions and
are normally input-billed. Its public
[endpoint discovery](https://ai-gateway.vercel.sh/v1/models/openai/gpt-6-luna-decisions/endpoints)
records a 1050000-token context, $0.10/M input, zero completion cost and no implicit
caching, but no decision-specific long-context bands. Generic text-only and
reasoning metadata conflict with the exact Decisions contract; the latter defines
serving capabilities. Native price bands are not substituted for missing provider
bands.

[OpenRouter's model page](https://openrouter.ai/openai/gpt-6-luna-decisions)
records $0.10/M input, zero output/cache-read rates, 1050000 context tokens and up
to 200 questions. Its [alpha interface](https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-request)
uses `state`, named question objects, `criteria` and `noul`, rather than OpenAI's
wire envelope. Its [multimodal guide](https://openrouter.ai/docs/guides/community/multimodal-decisions)
establishes data URLs in top-level state-array image parts, no fetched remote
URLs and 128 images for this exact model. Cache-write prices and long-context
bands are omitted without independent decision-specific evidence. A binding does
not establish native OpenAI SDK compatibility.

Grida's [model discovery](https://gateway.grida.ai/v1/models),
[Decisions schema](https://gateway.grida.ai/schemas/decisions.json) and
[public API reference](https://gateway.grida.ai/llms.txt) establish its separate
`openai/gpt-6-luna-decisions` offering. It accepts the native question-array
envelope with predicate, choice and score questions, string or user-message
input, and inline PNG/JPEG/WebP images. Its subset allows 32 questions, eight
images, 2–255 choices and 2–10 score levels; it rejects boolean/string spelling
collisions and preserves per-question refusals. Published pricing is input-only
USD 0.10 per million tokens, with no output or cache charges. The binding records
that public contract without borrowing another provider's limits or price bands.
Model release provenance, intrinsic facts and other providers' bindings are
unchanged.

## Video endpoint and provider qualifications (2026-10-15)

### Seedance 2.5 and Grok Imagine Video 1.5 text variants

The existing image variants and their published service contracts are retained.
The fal text variants are separate exact endpoints with their own parameters and
published billing facts: [Seedance 2.5](https://fal.ai/models/bytedance/seedance-2.5/text-to-video/api)
and [Grok 1.5](https://fal.ai/models/xai/grok-imagine-video/v1.5/text-to-video/api).

Seedance's [detailed text page](https://fal.ai/models/bytedance/seedance-2.5/text-to-video)
defines output tokens as width × height × duration × 24 / 1024. At 480p and 720p,
the rate is USD 0.0214 per 1,000 output tokens. Its per-second examples are
approximations rather than a billing meter, and its summary calls the 1080p
token rate approximate. The exact-priced component is therefore limited to the
two resolutions whose rate is stated without qualification. The OpenAPI schema
includes 1080p even though the detailed page's older input table lists only
480p and 720p; endpoint parameters follow the exact OpenAPI schema. Defaults
and adaptive output options are not inferred as fixed billable output sizes.

The same detailed fal page publishes these output dimensions for explicit
framing. The formula uses 24 frames/second and divides pixel-frames by 1024;
multiply the resulting output-token count by USD 0.0214/1,000 for these tiers.
Do not infer a fixed dimension for `auto` or extrapolate this table to 1080p.

| Aspect ratio | 480p width × height | 720p width × height |
| ------------ | ------------------- | ------------------- |
| `21:9`       | 992 × 432           | 1470 × 630          |
| `16:9`       | 864 × 496           | 1280 × 720          |
| `4:3`        | 752 × 560           | 1112 × 834          |
| `1:1`        | 640 × 640           | 960 × 960           |
| `3:4`        | 560 × 752           | 834 × 1112          |
| `9:16`       | 496 × 864           | 720 × 1280          |

Grok text generation has no input-image charge. Its independently sourced
output-second rates are USD 0.08 at 480p, 0.14 at 720p and 0.25 at 1080p on
the [text endpoint page](https://fal.ai/models/xai/grok-imagine-video/v1.5/text-to-video).
The existing image endpoint's image surcharge is not copied to text generation.

### MiniMax H3 and fal H3 Max

MiniMax H3's model release is grounded in the [July 31 vendor announcement](https://www.minimax.io/blog/minimax-h3).
H3 Max is a distinct fal post-trained variant, grounded in fal's
[August 27 announcement](https://blog.fal.ai/introducing-h3-max-by-fal/).
The `minimax/h3-max` namespace on fal is its exact serving endpoint namespace,
not evidence that the variant's developer is MiniMax. The public catalogue
identity is `fal/h3-max`, with fal as its native reference.

MiniMax [native API contracts](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)
support H3 at 4–15 seconds, 768P/2K and H3 Max at 5–15 seconds, 480P/768P.
Their [native pricing](https://platform.minimax.io/docs/pricing/overview)
is independent of fal's prices. Native reference video and extra image charges
are explicitly qualified rather than treated as included output pricing.

The exact fal [H3 text](https://fal.ai/models/minimax/h3/text-to-video/api)
and [image](https://fal.ai/models/minimax/h3/image-to-video/api) schemas instead
accept integer 5–15-second durations and 480P/768P/2K/4K. The first and last
images are optional independently, and the output canvas follows the supplied
frame. The actual frame endpoint is `minimax/h3/image-to-video`.

fal's [H3 Max text schema](https://fal.ai/models/minimax/h3-max/text-to-video/api)
accepts fractional duration 0.92–15 seconds and warns that outputs can run
about 0.7 seconds longer. This warning does not establish an exact output
duration maximum, charged-duration rounding rule or requested-duration meter.
Its prompt expansion values are examples, not a schema enum. The regular
fal rates are explicitly stated on the [model page](https://fal.ai/models/minimax/h3-max/text-to-video):
USD 0.05/0.08/0.16 per output second at 480P/768P/1080P. Temporary discounted
rates are excluded from the catalogue.

The [official H3 repository](https://github.com/MiniMax-AI/MiniMax-H3)
and [weight repository](https://huggingface.co/MiniMaxAI/MiniMax-H3) are retained
as distribution facts. Their [Community License](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE)
has specific use and territorial restrictions; public download availability
does not imply unrestricted use or grant hosted API rights.

### FLUX 3 Video

The [BFL August 4 announcement](https://bfl.ai/blog/flux-3-video) establishes
the first broad release of FLUX 3 Video, independently of later FLUX 3 Image
and Action variants. The native call ID remains `flux-3-video`; modes are
request parameters, not invented separate native endpoint IDs.

[BFL pricing](https://docs.bfl.ai/quick_start/pricing) records output-second
prices by mode and resolution, with native 2K/4K rates distinct from the
[OpenRouter discovery SKUs](https://openrouter.ai/api/v1/videos/models).
Both records retain their provider's facts rather than flattening them into
one supposedly universal price. fal's [text](https://fal.ai/models/blackforestlabs/flux-3/text-to-video)
and [image](https://fal.ai/models/blackforestlabs/flux-3/image-to-video) routes
serve only 720p/1080p, priced at USD 0.17/0.29 per output second.

[Vercel discovery](https://ai-gateway.vercel.sh/v1/models) lists `bfl/flux-3-video`
with capability metadata but an empty pricing object. The binding is recorded
without inventing a unit or price. Vercel's supported resolution spellings,
`hd` and `fhd`, retain their original form.

### Gemini Omni 1.1 Flash

The stable model's release comes from Google's [August 27 announcement](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash/).
The [native model page](https://ai.google.dev/gemini-api/docs/models/gemini-omni-flash)
and [standard pricing](https://ai.google.dev/gemini-api/docs/pricing)
identify `gemini-omni-1.1-flash` and token billing: USD 1.50/9.00/17.50 per
million input/text-output/video-output tokens. Google's 5,792 video-output
tokens per second at 720p are not a formula for every resolution.

The exact versioned fal [text](https://fal.ai/models/google/gemini-omni-flash/v1.1/text-to-video)
and [image](https://fal.ai/models/google/gemini-omni-flash/v1.1/image-to-video)
endpoints use output-second pricing instead: USD 0.03/0.10/0.15/0.30 at
360p/720p/1080p/4k. Their schemas accept integer durations 3–10 seconds.
The stable variant is absent from OpenRouter video discovery and Vercel model
discovery; Vercel's separately listed preview is not represented as stable 1.1.

## Recraft Remove Background (2026-12-16)

[Recraft](https://www.recraft.ai/docs/api-reference/tools/remove-background) publishes this unversioned operation. Keep
`recraft-ai/recraft-remove-background` as the existing [Replicate identity](https://replicate.com/recraft-ai/recraft-remove-background).
The [dated OpenRouter alias](https://openrouter.ai/api/v1/images/models/recraft/remove-background-20261203/endpoints) resolves to the same
[OpenRouter endpoint](https://openrouter.ai/api/v1/images/models/recraft/remove-background/endpoints). Neither the alias nor a reseller listing dates
the original release. The [Replicate endpoint history](https://replicate.com/recraft-ai/recraft-remove-background/versions) still has no
verified release day in this catalogue.

The legacy cost estimate remains separate from regular prices. Recraft charges
per request, [fal](https://fal.ai/models/recraft/remove-background) per image, and [OpenRouter](https://openrouter.ai/api/v1/images/models/recraft/remove-background/endpoints) and
[Replicate](https://replicate.com/recraft-ai/recraft-remove-background/api) per output image. Only Recraft and [fal](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=recraft%2Fremove-background) explicitly
document SVG output for SVG input. Recraft’s schema links describe JSON.
The [same operation](https://www.recraft.ai/docs/api-reference/openapi.json#/paths/~1v1~1images~1removeBackground/post)
also documents multipart file upload.

## Image endpoint qualifications (2026-10-15)

[Muse Image](https://fal.ai/models/meta/muse-image/text-to-image/api) uses ratios
at its fixed approximate pixel count; a ratio is not an exact size contract.
[Qwen Image 3.0](https://fal.ai/models/alibaba/qwen-image-3/text-to-image/api)
retains its published endpoint ID and generic title. The generation and
[editing API](https://fal.ai/models/alibaba/qwen-image-3/edit/api) About sections
name Qwen Image 3 Pro; the earlier Standard identification was unsupported.
Equivalence with the separate native Standard endpoint or its prices is not
claimed. The native binding retains its own regional CNY qualification without
a USD conversion. fal's regular 1K/2K rates do not document the precise
custom-size price breakpoint; no breakpoint is inferred.
[Ideogram 4.5 generation](https://fal.ai/models/ideogram/v4.5/api) and
[editing](https://fal.ai/models/ideogram/v4.5/edit/api) have distinct dimension
and source-image contracts. The exact launch day remains unknown, using
undated provider-endpoint provenance; native price parity is not inferred.
[Reve 2.1's fal tutorial](https://fal.ai/learn/tools/how-to-use-reve-2-1)
establishes a regular USD 0.25/generated-image price, but the exact endpoint
request/result schemas are unavailable in the public OpenAPI feed. Endpoint
identities are recorded without inventing edit fields or a result envelope.
Missing prices remain unknown, never zero. Current provider coverage follows
exact discovery identities, not similar predecessor names.

## Grida media discovery — 2026-10-15

Authenticated [Grida model discovery](https://gateway.grida.ai/v1/models) and
[public operation schemas](https://gateway.grida.ai/schemas/operations.json)
confirm generation and editing bindings for Qwen Image 3.0, Muse Image 1.0 and
Ideogram 4.5; text-to-video and image-to-video bindings for MiniMax H3, FLUX 3
Video and Gemini Omni 1.1 Flash; and additional text-to-video operations for
Seedance 2.5 and Grok Imagine Video 1.5. Existing operations are retained.

The bindings preserve each advertised operation ID, interface, request/result
schema URL and USD price component from that discovery. These are public Grida
service contracts, not claims of parameter or pricing parity with another
provider. Reference limits, dimension rules and supported video options are
defined by the linked operation-specific schemas. No native model release
dates or other providers' listed prices change.

## November 2026 family additions

### `openai/gpt-6.1-terra`

OpenAI's October 26 changelog establishes broad availability of the exact model.
The native model page supplies the 1,050,000-token context, 128,000-token output
limit, a separate 922,000-token maximum input, supported reasoning efforts and Standard token rates. Thirty-minute cache
writes are a separate meter. The request-wide long-context boundary is strictly
more than 272,000 input tokens on OpenAI and Vercel; OpenRouter's feed instead
starts its override at 272,000. Each binding retains its own boundary.

- https://developers.openai.com/api/docs/changelog
- https://developers.openai.com/api/docs/models/gpt-6.1-terra
- https://vercel.com/ai-gateway/models/gpt-6.1-terra
- https://ai-gateway.vercel.sh/v1/models
- https://openrouter.ai/api/v1/models

Tool calling on the native API requires Responses. Image input is supported, but
the image-tokenization tables do not identify this exact model; no multiplier is
borrowed from Sol or a previous Terra model.
https://developers.openai.com/api/docs/guides/images-vision

### `google/gemini-4-argon`

The October 13 changelog establishes general availability, following an earlier
restricted rollout. Native Standard regular rates are $4 input, $20 output and
$0.20 implicit-cache reads per million tokens. The native pricing page explicitly
publishes those regular rates. Vercel's model-page backing-model records independently
publish `inputListCostTiers`, `outputListCostTiers` and
`cachedInputListCostTiers` with those amounts and `priceType: "list"` for its
Google and Vertex offerings. The catalogue records these list amounts rather than
the introductory rates in current model feeds. No rate is reconstructed from a
discount percentage. OpenRouter's verified binding remains without a regular
price because its feed does not separately establish one.

- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/gemini-api/docs/pricing
- https://vercel.com/ai-gateway/models/gemini-4-argon
- https://openrouter.ai/api/v1/models

The native input, thinking and output share a 1,048,576-token window. Default
synchronous output is 65,536; larger generations use continuation hops or
background execution. The native card records that default output ceiling, while
provider discovery limits retain their published values with this qualification.
The media-resolution table explicitly covers Gemini 4 and Gemini 3 and marks its
image-token counts as approximate. Explicit caching is not supported.

- https://ai.google.dev/gemini-api/docs/models/gemini-4-argon
- https://ai.google.dev/gemini-api/docs/latest-model
- https://ai.google.dev/gemini-api/docs/media-resolution

### `openai/gpt-image-2.6-flare` and `openai/gpt-image-2.6-sunburst`

The November 4 API changelog establishes release of both variants. Native token
rates remain distinct for text input, image input and image output. fal separately
publishes its text-output meter and rounds total cost upward to $0.0001.

- https://developers.openai.com/api/docs/changelog
- https://developers.openai.com/api/docs/models/gpt-image-2.6-flare
- https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst
- https://fal.ai/models/openai/gpt-image-2.6/flare/text-to-image
- https://fal.ai/models/openai/gpt-image-2.6/sunburst/text-to-image

The current official output calculator uses the same base grid axes as GPT Image
2.5, then multiplies the **already-ceiled** base token count by 4.2 for `low`, 3.3
for `medium`, and 1 for the other qualities. Its final JavaScript `Math.round`
step rounds positive half ties upward. This second step is recorded explicitly;
copying the 2.5 formula alone would understate low and medium output tokens. Square
examples are reproduced from the published calculator, not inferred from rounded
image-price examples. The calculator estimates raster output only; it excludes
text/image input and partial-image charges.

- https://developers.openai.com/api/docs/guides/image-generation
- https://developers.openai.com/api/reference/resources/images/methods/generate
- https://developers.openai.com/_astro/GptImageTokenCalculator.react.SM_UvXcs.js

Provider format differences are intentional. The native guide and exact API
references document GIF on generation and editing, with 2–16 frames. Native GIF
output requires access to the selected model's GIF preview; documentation alone
does not establish account eligibility. GIF cannot be combined with masks,
streaming, partial images or custom output compression. The guide documents
20–2,000 ms frame durations rounded to 10 ms; the API reference separately
explains encoded-delay behavior. All frames/outputs share the request pixel
budget. fal generation permits GIF and SVG, whereas its edit schema lists GIF
but no SVG, also with 2–16 frames. OpenRouter lists PNG/JPEG/WebP only. Each
binding preserves its own documented surface without inferring access or parity.
SVG includes separately billed authoring-model tokens, not just raster token
rates. Transparent backgrounds require PNG or WebP.

- https://developers.openai.com/api/reference/resources/images/methods/edit

- https://fal.ai/models/openai/gpt-image-2.6/flare/text-to-image/api
- https://fal.ai/models/openai/gpt-image-2.6/flare/edit/api
- https://fal.ai/models/openai/gpt-image-2.6/sunburst/text-to-image/api
- https://fal.ai/models/openai/gpt-image-2.6/sunburst/edit/api
- https://openrouter.ai/api/v1/images/models/openai/gpt-image-2.6-flare/endpoints
- https://openrouter.ai/api/v1/images/models/openai/gpt-image-2.6-sunburst/endpoints

### `bfl/flux-3-image`

The earlier FLUX 3 announcement describes image access as forthcoming, not broad
availability. A durable native launch date is not established by the current
pricing page. The recorded October 5 date therefore uses `provider_endpoint`
basis and Vercel's explicitly dated listing; it does not claim the model first
became broadly available on that day.

- https://bfl.ai/pricing
- https://bfl.ai/blog/flux-3
- https://vercel.com/ai-gateway/models/flux-3-image

Native, Vercel and OpenRouter publish per-image resolution tiers. The native price
includes reference images and prompts at no extra charge. fal's page and billing
metadata instead name a $0.048 megapixel unit; that source does not establish
quantity rounding or all resolution-tier rates. The edit page explicitly states
one flat price per image regardless of reference count, establishing that
references add no separate charge. This does not establish identical prices
across resolutions, and missing rates are not silently replaced with BFL's flat
per-image tiers. fal's exact API schema
lists `768sq`, `1k`, `1.5k`, `2k`, `4k`; its narrative table instead lists `512sq`
and omits `1.5k`. The exact endpoint schema supplies the fal parameter list.

- https://bfl.ai/pricing?category=flux+3+image
- https://ai-gateway.vercel.sh/v1/models
- https://openrouter.ai/api/v1/images/models/black-forest-labs/flux-3-image/endpoints
- https://fal.ai/models/blackforestlabs/flux-3/text-to-image
- https://fal.ai/models/blackforestlabs/flux-3/text-to-image/api
- https://fal.ai/models/blackforestlabs/flux-3/edit-image
- https://fal.ai/models/blackforestlabs/flux-3/edit-image/api

## Grida family-model discovery — 2026-11-06

Authenticated [Grida model discovery](https://gateway.grida.ai/v1/models) and
[public operation schemas](https://gateway.grida.ai/schemas/operations.json)
confirm GPT-6.1 Terra, Gemini 4 Argon, Claude Opus 5.5, Claude Sonnet 5.5 and
Claude Haiku 5.5, plus generation and editing for GPT Image 2.6 Flare,
GPT Image 2.6 Sunburst and FLUX 3 Image.

Each binding preserves Grida's advertised capabilities, limits, operation IDs,
request/result schema URLs and USD price components. GPT-6.1 Terra is text-only
on this service; tool calling is available through Responses, not Chat
Completions. GPT Image 2.6 supports GIF generation with 2–16 frames; editing
returns static images. FLUX 3 Image is offered at `1k` with one output per
request. The linked schemas and [API reference](https://gateway.grida.ai/llms.txt)
provide the exact request restrictions. These are Grida's published service
contracts, not claims of parameter or pricing parity with another provider.
Native release dates and other providers' facts remain unchanged.

## Gemini Omni 1.2 Flash — 2026-11-06

`google/gemini-omni-1.2-flash` launched broadly on November 5, 2026. The
announcement establishes the exact model's release, while the native model page
establishes 3–15-second output at 360p, 720p, 1080p and 4K. First/last-frame
interpolation remains limited to 3–10 seconds; the maximum generation duration
does not apply to every conditioning mode. Existing Omni 1.1 facts are preserved.

- https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/
- https://aistudio.google.com/docs/models/gemini-omni-flash

Native Standard rates are $1.50 input, $9 text output and $12 video output per
million tokens. The published video token counts per second are 1,931 at 360p,
5,792 at 720p, 8,688 at 1080p with upsampling and 17,376 at 4K with upsampling.
These facts are not a universal per-second invoice rate: input and text/thinking
output remain separately metered. Native and provider output limits are not
inferred from one another.

- https://aistudio.google.com/docs/pricing

fal independently publishes regular output-second prices of $0.0273 at 360p,
$0.0819 at 720p, $0.1229 at 1080p and $0.2457 at 4K, including native audio.
Its image endpoint states that input images are not billed. Both exact endpoint
schemas accept integer durations 3–15, but an end frame caps duration at 10
seconds. The optional end-frame restriction is recorded as a qualification
because endpoint parameter bounds alone do not express conditional limits.
Video editing and other native conversational features are not inferred from
these two generation endpoints.

- https://fal.ai/models/google/gemini-omni-flash/v1.2/text-to-video
- https://fal.ai/models/google/gemini-omni-flash/v1.2/text-to-video/api
- https://fal.ai/models/google/gemini-omni-flash/v1.2/image-to-video
- https://fal.ai/models/google/gemini-omni-flash/v1.2/image-to-video/api

OpenRouter's video discovery and model page independently publish with-audio
output-second prices of $0.023172, $0.069504, $0.104256 and $0.208512 for 360p,
720p, 1080p and 4K respectively. The page reports no pricing discount. Its
input/text-output token prices are not substituted for video output prices.
Vercel lists the exact 1.2 identity and video-output modality, but the checked
discovery and model page do not establish a video-output price; its binding
therefore has no recorded video price. These bindings establish endpoint
availability, not parameter parity across providers.

- https://openrouter.ai/api/v1/videos/models
- https://openrouter.ai/google/gemini-omni-1.2-flash
- https://ai-gateway.vercel.sh/v1/models
- https://vercel.com/ai-gateway/models/gemini-omni-1.2-flash

## Grida Gemini Omni 1.2 Flash discovery — 2026-11-06

[Grida model discovery](https://gateway.grida.ai/v1/models) and its
[public operation schemas](https://gateway.grida.ai/schemas/operations.json)
confirm `google/gemini-omni-1.2-flash` with separate text-to-video and
image-to-video operations through the videos interface. Both accept integer
durations 3–15 seconds at 360p, 720p, 1080p and 4K. The image operation accepts
a first frame; an end frame, video editing and conversational extension are not
part of these published Grida operations.

The binding preserves each operation ID, request/result schema URL and advertised
USD price component from discovery. Provider-normalized billing units are not
relabelled as video seconds; the selected operation schema and the
[API reference](https://gateway.grida.ai/llms.txt) define the request contract.
Native model facts and other providers' bindings remain unchanged.

## Grida Claude Fable 5.2 discovery — 2026-11-10

[Grida model discovery](https://gateway.grida.ai/v1/models) and the
[public API reference](https://gateway.grida.ai/llms.txt) confirm
`anthropic/claude-fable-5.2` through Chat Completions and Responses, with text
and image input, tools, reasoning and structured output. The published limits
are 1,000,000 context tokens and 128,000 output tokens, including reasoning.

The binding preserves discovery's USD-per-token components: $0.000008 uncached
input, $0.0000002 cached input and $0.00004 output. Each component has a one-token
quantity and no quantity rounding. Explicit cache controls are not offered.
Adaptive thinking remains always on, with high as the default effort; sampling,
assistant-prefill and forced tool selection are outside the advertised contract.
The public reference discloses the model's 30-day retention requirement.
Native model facts and the other provider bindings remain unchanged.

## `"google/gemini-4-carbon": {`

Google's November 10, 2026 changelog establishes broad GA for the exact
`gemini-4-carbon` model. The October 28 announcement describes restricted
Fairwind access, which is not the catalogue's broad-public release date.
https://aistudio.google.com/docs/changelog
https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/

Regular Standard global rates are independently published as $4 input,
$20 output (including thinking) and $0.20 cached input per million tokens.
Google states those regular values directly; Vercel's model page separately
publishes `inputListCostTiers`, `outputListCostTiers` and
`cachedInputListCostTiers` with `priceType: "list"`, amounts 4, 20 and 0.2,
and a single unbounded band starting at zero for each meter. OpenRouter's
provider rows explicitly show the same regular rates alongside discounted
prices. No regular price is inferred by reversing a promotion. The card
excludes introductory prices, alternate service tiers, regional premiums
and optional grounding charges. Implicit caching has no sourced per-token
write charge; the unresolved OpenRouter write field remains qualified.
https://aistudio.google.com/docs/pricing
https://vercel.com/ai-gateway/models/gemini-4-carbon
https://openrouter.ai/google/gemini-4-carbon
https://openrouter.ai/api/v1/models

The unified window is 1,048,576 input, thinking and output tokens. Native
foreground hops permit 65,536 tokens with streaming and 32,768 without it.
Long decode uses background execution or continuation, reprocessing earlier
output as input on later hops; the reported 1M provider ceiling is not a
single synchronous-call guarantee. The intrinsic/native output field
records the 65,536-token streaming-hop limit, while provider bindings
preserve their own discovery limits and these qualifications.
https://aistudio.google.com/docs/models/gemini-4-carbon
https://aistudio.google.com/docs/long-decode
https://ai-gateway.vercel.sh/v1/models

Thinking supports low, medium and high, defaulting to medium. Sampling
controls are ignored. Eligible prompts use implicit caching; explicit
cache creation is unsupported. Text, images, video, audio and PDF input
produce text; Vercel's listed modalities are independently narrower.
The Gemini 4/3 media-resolution table supplies approximate image budgets
of 280/560/1120/2240 tokens, with 1120 as the unspecified default. The image
formats come from Google's image-understanding guide. Paid-service data
terms do not establish zero retention.
https://aistudio.google.com/docs/whats-new-gemini-4-carbon
https://aistudio.google.com/docs/media-resolution
https://aistudio.google.com/docs/image-understanding
https://aistudio.google.com/docs/terms

## Grida Gemini 4 Carbon discovery — 2026-11-11

[Grida model discovery](https://gateway.grida.ai/v1/models) and the
[public API reference](https://gateway.grida.ai/llms.txt) confirm
`google/gemini-4-carbon` through Chat Completions and Responses, with text and
image input, tools, reasoning and structured output. Grida publishes a
1,000,000-token context window and a 32,768-token output cap, including thinking.
The same synchronous output cap applies with and without streaming.

The binding preserves discovery's regular USD-per-token components: $0.000004
uncached input, $0.0000002 cached input and $0.00002 output. Each component has a
one-token quantity and no quantity rounding. Low, medium and high reasoning
are supported, with medium as the upstream default. Explicit cache controls,
sampling controls, file/audio/video inputs and continuation are outside this
published Grida offering. Native model facts and other provider bindings remain
unchanged.

## Grida ElevenLabs speech discovery — 2026-11-12

[Grida model discovery](https://gateway.grida.ai/v1/models),
[endpoint discovery](https://gateway.grida.ai/v1/endpoints),
[operation schemas](https://gateway.grida.ai/schemas/operations.json) and the
[public API reference](https://gateway.grida.ai/llms.txt) confirm `eleven_v4`,
`eleven_v4_turbo` and `eleven_text_to_sound_v3` as asynchronous audio operations.
Their exact operation IDs and request/result schema links are recorded on the
Grida bindings. Completed jobs return MP3 audio references.

Grida publishes USD 0.00008 per input character for v4, USD 0.00004 per input
character for v4 Turbo, and USD 0.002 per generated second for SFX v3. Each
published component uses one-unit quantities with no additional quantity
rounding. TTS and sound-effects settings retain their distinct request schemas;
these Grida bindings do not imply support for every native voice, format or
operation.

## `google/gemini-4-hydrogen`

Google's November 12, 2026 announcement establishes broad public availability of
the exact model in the Gemini API and AI Studio. The native model accepts text,
images, audio, video and PDF and returns text.
https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
https://aistudio.google.com/docs/models/gemini-4-hydrogen

Regular paid Standard prices are independently sourced for Google, Vercel and
OpenRouter: $1.50 input, $7.50 output and $0.075 implicit-cache read per million
tokens. Native output includes thinking. Vercel's exact Google and Google Vertex
endpoint records publish those decimal per-token rates with no discount; the
page's rounded $0.08 cache display is not the evidence for $0.075. OpenRouter's
Standard provider rows independently publish the exact rates. Optional tools,
alternate service tiers and regional premiums are outside these token schedules.
https://aistudio.google.com/docs/pricing
https://ai-gateway.vercel.sh/v1/models/google/gemini-4-hydrogen/endpoints
https://openrouter.ai/google/gemini-4-hydrogen

The native 1,048,576-token window includes input, thinking and output. The
intrinsic/native output field records the 65,536-token foreground segment limit
for streaming and non-streaming. Longer output requires background execution or
continuation. Vercel's 1,000,000-token output ceiling and OpenRouter's 943,718-token
ceiling remain provider discovery facts, not synchronous-call guarantees.
https://aistudio.google.com/docs/long-decode
https://ai-gateway.vercel.sh/v1/models
https://openrouter.ai/api/v1/models

Native thinking supports low, medium, high and xhigh, defaulting to high. MINIMAL
and thinking_budget are invalid, and custom sampling controls are ignored.
OpenRouter instead lists mandatory reasoning with medium as its provider default;
Vercel discovery lists the four efforts without establishing omitted-effort
mapping for every compatible API. Current native caching is implicit only with a
4,096-token threshold. OpenRouter's cache-write amount lacks a verified current
operation/TTL/unit and is left unpriced; omission is not a zero price. Forward
cache-control documentation does not establish current cache-write behavior.
https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen
https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen
https://ai-gateway.vercel.sh/v1/models/google/gemini-4-hydrogen/endpoints
https://openrouter.ai/api/v1/models

Google's media-resolution table explicitly covers Gemini 4 and Gemini 3, with
Hydrogen examples. Image budgets are approximate: unspecified/high 1,120, low 280,
medium 560 and ultra_high 2,240. This maximum comes from the allocation table, not
the model page's default resolution. Image MIME types are sourced separately.
https://aistudio.google.com/docs/media-resolution
https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen

## Grida Gemini 4 Hydrogen discovery — 2026-11-13

[Grida model discovery](https://gateway.grida.ai/v1/models) and the
[public API reference](https://gateway.grida.ai/llms.txt) list
`google/gemini-4-hydrogen` through Chat Completions and Responses with text and
image input, tools, reasoning and structured output. The published combined
input/output window is 1,000,000 tokens; output includes thinking, defaults to
32,768 tokens and is capped at 65,536 with or without streaming.

The public binding records regular USD-per-token components of $0.0000015
ordinary input, $0.000000075 cached input and $0.0000075 output, each with
one-token quantities and no additional quantity rounding. Explicit effort accepts
low, medium, high and xhigh. Omitting effort leaves the upstream setting
unspecified; shared effort names do not promise a particular native thinking
level. Sampling controls, explicit caches, grounding, file/audio/video input,
background generation and continuation are outside this service contract.
Native model facts and other provider bindings remain unchanged.

## Gemini Decision 1 — 2026-11-15

Google's [changelog](https://aistudio.google.com/docs/changelog) dates the first
public release of `gemini-decision-1` and the Decisions API to 2026-11-11. The
[model page](https://aistudio.google.com/docs/models/gemini-decision-1) describes
a specialized multimodal model, without naming an underlying model. The card
therefore omits `underlying_model`; no Gemini chat parent or self-reference is
inferred. It adds facts under the existing schema 2 contract, with no new shared
execution specification.

The [native guide](https://aistudio.google.com/docs/decisions-api) uses `input`
as a string, `Content` or `Content[]`, and named question/answer maps with
`noul`, `choice` and `score`. The 262,144-token context includes shared input
and all questions; it permits 1–1,000 questions, 2–255 choice options and 2–255
score levels. The native content blocks include text, images, audio, video and
PDF. Raw base64 data, Files API URIs, native resolution values
`low`/`medium`/`high`/`ultra_high`, MIME restrictions and media size limits remain
qualified rather than translated into OpenAI image fields or a new enum. Only
the representable string input form is listed; this is not a text-only claim.
The guide defers media counts to the Interactions API, so no guessed numeric
image cap is recorded. Safety blocking is request-level HTTP 400, not a sourced
partial-refusal guarantee. Confidence semantics remain native to each interface;
applications must choose thresholds using their own labeled examples.

Google's [Standard paid pricing](https://aistudio.google.com/docs/pricing)
charges $0.10/M input tokens across supported modalities. Shared input is
counted once, and each question contributes instructions, criteria and formatting
tokens. The source labels output pricing inapplicable because output usage is
zero, and caching unavailable. The native binding records its input rate only;
inapplicable output/cache rates are not invented. Batch, Flex and Priority are
unsupported; [project-tier quotas](https://aistudio.google.com/docs/rate-limits)
are not intrinsic model limits.

[Vercel's model-specific announcement](https://vercel.com/changelog/gemini-decision-1-now-available-on-ai-gateway)
confirms its Decisions and TypeSafe-compatible text/image interfaces and additional
PDF/audio/video input through AI SDK 7. The card's listed `decisions` endpoint
records the [OpenAI-compatible facade](https://vercel.com/docs/ai-gateway/sdks-and-apis/openai-decisions):
question arrays, `predicate`, user messages, inline image data URLs, 1–255 choices
and 2–10 score levels. Its published refusal shape is not a guarantee that native
Google safety errors become per-question refusals. The model page's AI SDK
`state`/named-question/`boolean` example is another client interface, not that
facade's REST request. The [endpoint feed](https://ai-gateway.vercel.sh/v1/models/google/gemini-decision-1/endpoints)
independently publishes context 262144 and regular input/completion rates of
$0.10/$0 per million, with discount zero and implicit caching disabled. Generic
reasoning/sampling/max-token and generation/tool price metadata is not copied
into the decision contract.

[OpenRouter's model page](https://openrouter.ai/google/gemini-decision-1) and
[Google AI Studio endpoint](https://openrouter.ai/api/v1/models/google/gemini-decision-1/endpoints)
now establish availability, despite the general model feed omitting this alpha
model. Its independent published regular input/completion rates are $0.10/$0
per million with discount zero; context is 262144. Its
[alpha API](https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-request)
uses `state` and named questions, distinct from Google's `input` and OpenAI's
array envelope. The [multimodal guide](https://openrouter.ai/docs/guides/community/multimodal-decisions)
explicitly describes its Google adapter's top-level image, audio, video and file
parts, including public HTTPS media URLs and PDF/CSV/Office/OpenDocument files.
Image detail `low`/`high` is forwarded and `auto` is dropped. Unpublished media
counts, cache prices, question counts and context bands remain omitted. Generic
tool-choice, web-search and positive max-completion metadata do not establish
those features or charges for this decision offering.

## Grida Gemini Decision 1 discovery — 2026-11-15

[Grida model discovery](https://gateway.grida.ai/v1/models), the
[Decisions schema](https://gateway.grida.ai/schemas/decisions.json) and the
[public API reference](https://gateway.grida.ai/llms.txt) were verified together
on 2026-11-15. They list `google/gemini-decision-1` through `POST /v1/decisions`
with a 262,144-token context, predicate/choice/score question arrays, string or
user-message input, and checked inline PNG/JPEG/WebP images. The public subset
permits 32 questions, eight images, 2–255 choices and 2–10 score levels; it
rejects boolean/string spelling collisions and defines ordered answers and
per-question refusals.

The binding records the advertised input-only price of USD 0.10 per million
measured input tokens, with one-token quantities and no additional quantity
rounding. No output or cache price component is published. This is a token
price, not a fixed image price. The linked contract defines this service's
OpenAI-compatible subset; Google's native named-map/`noul`/`Content` contract
and safety behavior remain independent. Model release provenance and all other
provider facts are unchanged.

## GPT-6.2 Astra and Sol (2026-11-18)

OpenAI's [launch announcement](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
and [API changelog](https://developers.openai.com/api/docs/changelog) establish
public API availability on November 17, 2026. The native model pages for
[Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra) and
[Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) publish a
1,050,000-token context window, a 922,000-token input limit and a 128,000-token
output limit. Both support Chat Completions and Responses, with tool calling
through Responses. OpenAI's [model selector](https://developers.openai.com/api/docs/models)
lists `low`, `medium`, `high`, `xhigh` and `max` for both. The model pages
reject `none`; Vercel's generic reasoning metadata lists it, so the provider
bindings leave Vercel's accepted effort values unspecified.

[OpenAI Standard pricing](https://developers.openai.com/api/docs/pricing), the
Vercel [Astra](https://ai-gateway.vercel.sh/v1/models/openai/gpt-6.2-astra/endpoints)
and [Sol](https://ai-gateway.vercel.sh/v1/models/openai/gpt-6.2-sol/endpoints)
endpoints, and the OpenRouter
[Astra](https://openrouter.ai/api/v1/models/openai/gpt-6.2-astra/endpoints)
and [Sol](https://openrouter.ai/api/v1/models/openai/gpt-6.2-sol/endpoints)
endpoints independently establish regular token rates. The cards record
Standard global synchronous token prices, including OpenAI's 30-minute cache
write rate. The long-context band starts at 272001 input tokens on OpenAI and
Vercel. OpenRouter publishes its override from 272000 prompt tokens. Each band
applies to the full request; cache reads and writes keep their own meters.

Both models accept image input. OpenAI's
[vision guide](https://developers.openai.com/api/docs/guides/images-vision)
lists image formats but leaves these exact models out of its detail sizing and
image-token multiplier tables, so no tokenization formula is recorded.

## Grida GPT-6.2 Astra and Sol bindings (2026-11-18)

Grida's public [model discovery](https://gateway.grida.ai/v1/models) and
[text API reference](https://gateway.grida.ai/llms.txt) list both models with
text input on Chat Completions and Responses. The text contract places
function calling on Responses and lists the reasoning settings supported
by this service.

The Grida bindings mirror the regular published USD token schedules. They
keep separate input, output, cache-read and cache-write components. The
long-context band starts at 272,001 original input tokens and applies to
the whole request. The native OpenAI, OpenRouter and Vercel facts are
recorded separately above.

## `microsoft/mai-image-2.7` and `microsoft/mai-image-2.7-flash`

Microsoft's November 17 announcement and model card date public availability
of the generation and editing offerings. Microsoft had offered an editing-only
preview of the flagship through Arena, Artificial Analysis and MAI Playground
on October 27. The data summary's October 23 date does not establish public
access to the generation and editing offering.
[November launch](https://microsoft.ai/news/introducing-mai-image-2-7/),
[model card](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf),
[October editing preview](https://microsoft.ai/news/mai-image-2-7-debut/),
[data summary](https://microsoft.ai/pdf/MAI-Image-2.7-Data-Summary.pdf).

The flagship's model card sets a total limit of 4,194,304 pixels. That is
equivalent to a 2048 × 2048 square, with larger individual dimensions allowed
within the pixel budget. Microsoft announces transparent backgrounds for both
models. The Foundry guide specifically confirms native transparency for
flagship generation. The launch quotes approximate Foundry costs of $35 per
1,000 images for 2.7 and $10 per 1,000 images for Flash. Exact native token
rates remain unverified.
[Model card](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf),
[launch](https://microsoft.ai/news/introducing-mai-image-2-7/),
[Foundry API guide](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image),
[Azure price list](https://azure.microsoft.com/en-us/pricing/details/ai-foundry-models/microsoft/).

Vercel's API announcement specifies five references and the playground lists
four uploads. The catalogue records the API limit. Vercel lists the separate
image-input meter under expanded provider input pricing. OpenRouter's endpoint
metadata supplies all three token meters and the limits for `POST /api/v1/images`.
[Vercel API announcement](https://vercel.com/changelog/mai-image-2-7-and-mai-image-2-7-flash-now-available-on-ai-gateway),
[Vercel 2.7 pricing](https://vercel.com/ai-gateway/models/microsoft/mai-image-2.7),
[Vercel Flash pricing](https://vercel.com/ai-gateway/models/microsoft/mai-image-2.7-flash),
[OpenRouter Image API](https://openrouter.ai/collections/image-models/),
[OpenRouter 2.7 metadata](https://openrouter.ai/api/v1/images/models/microsoft/mai-image-2.7/endpoints),
[OpenRouter Flash metadata](https://openrouter.ai/api/v1/images/models/microsoft/mai-image-2.7-flash/endpoints).

The fal flagship edit overview says two input images. Each edit endpoint's
OpenAPI schema specifies one to five, so the bindings record the schema limit.
The flagship edit page names all three token rates. Flash's generation page
names the $2.50 per million image-input rate and its edit page's combined
image-token example agrees with that rate. fal rounds the total request charge
up to $0.0001.
[fal 2.7 edit pricing](https://fal.ai/models/microsoft/mai-image-2.7/edit),
[fal Flash generation pricing](https://fal.ai/models/microsoft/mai-image-2.7/flash/text-to-image),
[fal Flash edit pricing](https://fal.ai/models/microsoft/mai-image-2.7/flash/edit),
[fal 2.7 edit schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=microsoft%2Fmai-image-2.7%2Fedit),
[fal Flash edit schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=microsoft%2Fmai-image-2.7%2Fflash%2Fedit).

Grida Gateway lists both variants for image generation and edits. The
registered schemas specify one 1024 × 1024 PNG output and one equally sized
PNG or JPEG reference on edits. Published rates come from model discovery.
Verified 2026-11-19.
[Grida model catalogue](https://gateway.grida.ai/v1/models),
[Grida operation schemas](https://gateway.grida.ai/schemas/operations.json).

## Grida Gateway text Fast mode

Grida Gateway's public model list and individual model details confirm 12
separately callable Fast IDs on 2026-11-20. Both Chat Completions and Responses
accept the exact `-fast` IDs with text input. The published capabilities and
limits describe the Grida API. Each offering records the rates that apply when
Fast serves the request. GPT offerings include their published long-context
bands. The API guide describes billing for a verified Standard completion.
[Model discovery](https://gateway.grida.ai/v1/models),
[Fast mode API reference](https://gateway.grida.ai/llms.txt#fast-mode).

## GPT Transcribe, MAI-Transcribe 2 and Gemini 3.5 Transcribe

OpenAI's API changelog dates exact `gpt-transcribe` to July 28, 2026. The
model page sets the native rate per minute of input audio. The file API
reference shows token usage in its example response and defines both duration
and token variants of `usage`. The card records the published duration price
and links the response schema without imposing a single usage response shape.
[OpenAI changelog](https://developers.openai.com/api/docs/changelog),
[model and pricing](https://developers.openai.com/api/docs/models/gpt-transcribe),
[file API reference](https://developers.openai.com/api/reference/resources/audio/subresources/transcriptions/methods/create).

Grida Gateway's public API lists `openai/gpt-transcribe` for recorded audio,
verified on 2026-11-20. Its multipart endpoint takes one mono PCM16 WAV at
16 kHz, up to 300 seconds within a 10 MiB request, and returns the final text
as JSON. Grida publishes a regular price of USD 0.000075 per started second.
[Grida model details](https://gateway.grida.ai/v1/models/openai/gpt-transcribe) ·
[Grida operation schemas](https://gateway.grida.ai/schemas/operations.json).

Microsoft announced the public preview of MAI-Transcribe 2 on September 3, 2026. Azure Speech selects it through `enhancedMode.model` with the exact value
`MAI-Transcribe-2`. Azure's advertised initial rate is time-limited. The native
binding leaves the regular rate unrecorded. Vercel and OpenRouter list the same
rate and describe pass-through model pricing. Neither source establishes a
separate regular rate for its MAI-Transcribe 2 binding.
[Microsoft announcement](https://microsoft.ai/news/mai-transcribe-2-is-the-fastest-most-accurate-and-cheapest-speech-recognition-model-in-the-world/),
[Azure Speech request guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe),
[Azure Speech pricing](https://azure.microsoft.com/en-us/pricing/details/speech/),
[Vercel model pricing](https://vercel.com/ai-gateway/models/microsoft/mai-transcribe-2),
[Vercel pricing policy](https://vercel.com/docs/ai-gateway/pricing),
[OpenRouter model pricing](https://openrouter.ai/collections/speech-to-text-models),
[OpenRouter pricing policy](https://openrouter.ai/pricing).

Google's Developer API changelog dates the exact recorded-audio
`gemini-3.5-transcribe` ID to August 26, 2026. Google Cloud documents its own
later GA rollout and a distinct GenerateContent contract. The two APIs publish
audio input and text output token rates. Minute-based figures in their pricing
pages are estimates based on assumed token counts.
[Gemini API changelog](https://aistudio.google.com/docs/changelog#08-26-2026),
[Gemini API pricing](https://aistudio.google.com/docs/pricing#gemini-3.5-transcribe),
[Google Cloud model reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe),
[Google Cloud pricing](https://cloud.google.com/model-garden/pricing).

## `google/gemini-4-neon`

Google announced paid Gemini API availability for the exact model on November 18, 2026. The Developer API is the reference binding. It accepts text, images, video,
audio and PDF and returns text. Its 1,048,576-token window is shared across input,
thinking and output. The 65,536-token output limit includes thinking and applies
per foreground segment with or without streaming. Longer generation uses
continuation or background execution within the shared window.
[Google launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/),
[model specification](https://aistudio.google.com/docs/models/gemini-4-neon),
[long decode](https://aistudio.google.com/docs/long-decode).

As verified on November 20, 2026, Google, Vercel and OpenRouter independently
publish regular Standard rates of $3 input, $15 output and $0.15 cached input per
million tokens. Google bills thinking at the output rate and uses implicit caching
on eligible prompts of at least 4,096 tokens. Search and Maps grounding have
separate charges. Google Cloud has a separate regional and service-tier schedule
with future cache-write pricing. OpenRouter exposes a cache-write amount, but its
applicable operation, TTL and billing basis for Neon remain unverified, so the
card records only cache reads.
[Google pricing](https://aistudio.google.com/docs/pricing#gemini-4-neon),
[Google migration guide](https://aistudio.google.com/docs/whats-new-gemini-4-neon),
[Google Cloud pricing](https://cloud.google.com/model-garden/pricing),
[Vercel endpoint discovery](https://ai-gateway.vercel.sh/v1/models/google/gemini-4-neon/endpoints),
[OpenRouter endpoint discovery](https://openrouter.ai/api/v1/models/google/gemini-4-neon/endpoints).

Vercel advertises a 1,000,000-token output ceiling in discovery. Its synchronous
limit and default reasoning effort remain unverified. OpenRouter advertises
943,718 max completion tokens in model discovery and on its Standard Google
Vertex route. Its Standard Google AI Studio route advertises 65,536. All three
providers list low, medium, high and xhigh reasoning. Google defaults to high and
OpenRouter lists mandatory reasoning with a medium default.
[Google migration guide](https://aistudio.google.com/docs/whats-new-gemini-4-neon),
[Vercel model discovery](https://ai-gateway.vercel.sh/v1/models),
[Vercel endpoint discovery](https://ai-gateway.vercel.sh/v1/models/google/gemini-4-neon/endpoints),
[OpenRouter model discovery](https://openrouter.ai/api/v1/models),
[OpenRouter endpoint discovery](https://openrouter.ai/api/v1/models/google/gemini-4-neon/endpoints).

Image token budgets are approximate and follow Google's Gemini 4
media-resolution table. Per-image `ultra_high` reaches 2,240 tokens. Google
lists the accepted image MIME types separately.
[Media resolution](https://aistudio.google.com/docs/media-resolution#token-counts),
[image formats](https://aistudio.google.com/docs/image-understanding#supported-formats).

### Grida Gemini 4 Neon discovery — 2026-11-21

Grida lists `google/gemini-4-neon` for Chat Completions and Responses. Both
interfaces accept text and image input with reasoning and streaming and return
text. Function tools and JSON output modes are unavailable. The shared context
window is 1,000,000 tokens. The 65,536-token output cap includes thinking and
the default output allowance is 32,768 tokens. Explicit reasoning effort accepts
`low`, `medium`, `high` and `xhigh`.
[Grida model details](https://gateway.grida.ai/v1/models/google/gemini-4-neon),
[Grida API reference](https://gateway.grida.ai/llms.txt).

Grida publishes regular rates of $3 input, $0.15 cached input and $15 output
per million tokens. The binding records these as exact USD-per-token rates.
Each component uses one-token quantities with no additional rounding.
[Grida model discovery](https://gateway.grida.ai/v1/models),
[Grida model details](https://gateway.grida.ai/v1/models/google/gemini-4-neon).

## GPT-6.3 Astra (2026-12-12)

The [OpenAI API changelog](https://developers.openai.com/api/docs/changelog)
dates the public API release to December 11, 2026. The
[native model reference](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
publishes a 1,050,000-token context window, a 922,000-token maximum input and a
128,000-token maximum output. The
[vision guide](https://developers.openai.com/api/docs/guides/images-vision#image-input-requirements)
documents the accepted image formats and limits GIF input to non-animated files.

The native Responses contract adds
[audio input](https://developers.openai.com/api/docs/guides/audio-understanding),
tool-mediated [video understanding](https://developers.openai.com/api/docs/guides/tools-video-understanding)
and beta [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning).
Audio uses about 600 context tokens per minute, with 1,200 billed input tokens
per minute after OpenAI's audio multiplier. Video understanding bills the
frames and audio read by the tool. The native model produces text.

[OpenAI's regular pricing table](https://developers.openai.com/api/docs/pricing.md)
and Vercel's exact
[Standard](https://ai-gateway.vercel.sh/v1/models/openai/gpt-6.3-astra/endpoints)
and [Fast](https://ai-gateway.vercel.sh/v1/models/openai/gpt-6.3-astra-fast/endpoints)
endpoints place the whole-request long-context band at 272,001 input tokens.
[OpenRouter's endpoints](https://openrouter.ai/api/v1/models/openai/gpt-6.3-astra/endpoints)
publish their override at 272,000 prompt tokens. The structured native rates
use 30-minute cache writes. OpenAI separately lists 12-hour writes at $20 and
$40 per million tokens for short and long Standard requests, and $40 and $80
for short and long Fast requests.

[ChatGPT Learn](https://learn.chatgpt.com/docs/models) documents the
`gpt-6.3-astra` Codex selector for eligible signed-in accounts. The
[Codex CLI 0.177.3 bundle](https://github.com/openai/codex/blob/58a34cdec07973026e933ce8ee6d436df11d22b9/codex-rs/models-manager/models.json#L3-L177)
marks it picker-visible and records Fast as `priority`.

Grida Gateway confirmed the Standard and Fast IDs on December 12, 2026. Both
accept text input on Chat Completions and Responses, with function tools in
Responses. Each route publishes a separate 922,000-token input limit, a
1,050,000-token combined context limit, and a 128,000-token output limit.
Grida applies its long-context band to the entire request from 272,001 total
input tokens. The Fast offering records the rates for requests served Fast.
[Standard discovery](https://gateway.grida.ai/v1/models/openai/gpt-6.3-astra) ·
[Fast discovery](https://gateway.grida.ai/v1/models/openai/gpt-6.3-astra-fast) ·
[Grida Gateway reference](https://gateway.grida.ai/llms.txt#fast-mode).

On December 23, 2026, Grida Gateway [Standard discovery](https://gateway.grida.ai/v1/models/openai/gpt-6.3-astra)
listed audio input for [Responses](https://gateway.grida.ai/llms.txt#audio-questions-through-responses).
The [audio request](https://gateway.grida.ai/schemas/text.json#/$defs/AstraAudioRequest)
pairs one inline mono 16 kHz PCM16 WAV of up to 30 seconds with a text question.
The answer is text. Audio counts once toward Standard input tokens.
Chat Completions and [Fast](https://gateway.grida.ai/v1/models/openai/gpt-6.3-astra-fast) remain text-only.

## Google Lyria 4 (2026-12-16)

[Google’s release notes](https://aistudio.google.com/docs/changelog#12-15-2026) establish general availability on
December 15. [Duration](https://aistudio.google.com/docs/music-generation) is prompt-guided. Streaming buffers the song until
completion on both APIs. Edits can replace sections, extend either end, change
style or revise lyrics. A downloaded track alone cannot resume an edit.

- [Interactions](https://aistudio.google.com/docs/music-generation) returns text and base64 audio in model output steps.
  WAV uses an audio response format with `mime_type` set to `audio/wav`.
  Chaining with `previous_interaction_id` requires storage. Turns last 55 days,
  but references to Files API uploads can break after 48 hours.
- [generateContent](https://aistudio.google.com/docs/music-generation?generate-content=true) returns candidate parts. For WAV, set
  `generationConfig.responseFormat.audio.mimeType` to `AUDIO_WAV`. Editing
  requires the complete audio part including its encrypted `thought_signature`
  (up to about 5 MB).

[Google](https://aistudio.google.com/docs/music-generation#billing) and [OpenRouter](https://openrouter.ai/api/v1/models/google/lyria-4/endpoints) charge per request. OpenRouter’s
zero token rates coexist with a positive request price. [Replicate](https://replicate.com/google/lyria-4)
charges per output audio file and [returns audio alone](https://replicate.com/google/lyria-4/readme).

## Gemini Decision 2 (2026-12-16)

[Google released Decision 2 alongside Decision 1](https://aistudio.google.com/docs/changelog#12-15-2026) on
December 15. The [dedicated model](https://aistudio.google.com/docs/models/gemini-decision-2) has no documented parent.
[Google’s migration guide](https://aistudio.google.com/docs/decisions-api#calibration-migration) removes the former
0.01–0.99 bounds for yes/no probabilities and replaces peak probability with
spread-aware confidence for scores.

The [Developer API](https://aistudio.google.com/api-reference/decisions/create-decision) uses `POST /v1beta/decisions`. Its
[input-only price](https://aistudio.google.com/docs/pricing#gemini-decision-2) covers shared input and questions.
[Cloud Preview](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions) has distinct endpoints. Its [regional and Priority
rates](https://cloud.google.com/model-garden/pricing) depend on location and request headers outside the JSON body.

Use the [Vercel Decisions contract](https://vercel.com/docs/ai-gateway/sdks-and-apis/openai-decisions) and [OpenRouter v1 schemas](https://openrouter.ai/openapi.json#/components/schemas/DecisionsV1Request)
for the respective interfaces. Generic [Vercel](https://ai-gateway.vercel.sh/v1/models/google/gemini-decision-2/endpoints) reasoning metadata and
[OpenRouter](https://openrouter.ai/api/v1/models/google/gemini-decision-2/endpoints) web search and completion metadata do not establish
support for those operations on Decisions.

## Grida Gemini Decision 2 discovery (2026-12-16)

On December 16, [Grida discovery](https://gateway.grida.ai/v1/models) listed
[`google/gemini-decision-2`](https://gateway.grida.ai/v1/models/google/gemini-decision-2)
with a 262,144-token context, up to 32 questions and eight inline images.
The only published rate is 0.0001 mills per input token, or USD 0.0000001
per token (USD 0.10 per million). The unit is one token with no rounding.

The [Decisions schema](https://gateway.grida.ai/schemas/decisions.json) and
[API reference](https://gateway.grida.ai/llms.txt) describe `POST /v1/decisions`
with string or user-message input and ordered predicate, choice and score
questions. A choice accepts strings and booleans but rejects a boolean and its
string spelling together. Individual answers can be refusals.

## FLUX 3.1 Video (2026-12-16)

The [BFL release index](https://bfl.ai/blog) dates the [API launch](https://bfl.ai/blog/flux-3-1-video) to December 9.
Quality and Fast share [one native request schema](https://api.bfl.ai/openapi.json#/components/schemas/Flux31VideoInputs).
The [poll result](https://api.bfl.ai/openapi.json#/paths/~1v1~1get_result) differs from the submission
acknowledgment. [BFL list prices](https://bfl.ai/pricing) round partial output seconds up.
[Reference billing](https://docs.bfl.ai/quick_start/pricing) applies even with only image references.

[fal’s list prices](https://fal.ai/flux-3.1-video) apply separately to [six queue endpoints](https://api.fal.ai/v1/models?q=flux-3.1&limit=100).
The reference routes use the required text prompt plus a mixed set of media.
Each result link describes the completed video. [OpenRouter](https://openrouter.ai/black-forest-labs/flux-3-1-video) uses
`quality` and [separate output and reference SKUs](https://openrouter.ai/api/v1/videos/models). Rounding is
provider-specific. Only BFL’s components specify ceiling to a whole second.

For [Vercel](https://vercel.com/ai-gateway/models/bfl/flux-3.1-video), the list rows distinguish video input but lack the
selectors to resolve all [supported operations](https://ai-gateway.vercel.sh/v1/models/bfl/flux-3.1-video/endpoints) by mode. Keep those
rows in qualifications. The live endpoint rates alone do not establish
regular prices.

## Grida FLUX 3.1 Video (2026-12-17)

[Grida discovery](https://gateway.grida.ai/v1/models/bfl/flux-3.1-video)
lists six operations on `POST /v1/videos`. Quality and Fast each support a
prompt alone, an opening frame in `image`, or a prompt with one to eight
`inputReferences`. The reference operations use the catalogue's `text` input
category. Their [request schemas](https://gateway.grida.ai/schemas/operations.json)
require references and accept images, video and audio. A single image in
`inputReferences` selects reference pricing even when the same image could
serve as an opening frame.

The [published rates](https://gateway.grida.ai/v1/models) apply to measured
provider units. Each endpoint records the rate selected by its mode and
input form. The six estimates cover one five-second 720p video each.
The schemas also accept 1080p, 1440p and 2160p, with durations from 5 to
20 whole seconds. Actual charges depend on measured usage.

## `image.models["meta/muse-image-2.0"]` and `video.models["meta/muse-video-2.0"]`

Use December 16, 2026 for broad availability of both models. The developer post displays
December 15 and describes API availability. The December 16 Newsroom announcement and
Meta AI Research launch agree on the broad rollout, and fal independently dates its
public launch to December 16. There is no corroborating dated record for an earlier
broad API rollout. [Meta for Developers](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2) ·
[Meta Newsroom](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/) ·
[Meta AI Research](https://research.meta.ai/blog/muse-video2-and-image2) ·
[fal launch](https://fal.ai/learn/devs/muse-image-2-and-muse-video-2)

For Muse Image 2, the native pixel bounds apply to the validation area, calculated
from rounded-up dimensions. Successful responses can carry the exact requested
dimensions. For Vercel, the model-list image price is the published tariff, while
the general endpoint feed reports a zero in its image price field.
[Meta sizing](https://dev.meta.ai/docs/muse-image#size) ·
[Vercel model list](https://ai-gateway.vercel.sh/v1/models) ·
[Vercel endpoint feed](https://ai-gateway.vercel.sh/v1/models/meta/muse-image-2.0/endpoints)

Muse Video 2 video-input billing covers both references used for editing and the
previous clip used for continuation on Meta. The applicable per-second quantity
can differ by provider. fal processes the last 30 seconds of a longer continuation
input and sums processed input seconds for an edit with several clips. The native
reference budget depends on the output duration and the mix of references.
[Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits) ·
[Meta request reference](https://dev.meta.ai/docs/api-reference/videos/schemas#create-video-request) ·
[fal continuation](https://fal.ai/models/meta/muse-video-2/continue-video/llms.txt) ·
[fal editing](https://fal.ai/models/meta/muse-video-2/video-to-video/llms.txt)

## `text.catalog["meta/muse-ember-1.1"]`

Use December 8, 2026 for broad availability. The developer post displays December 7,
and its dated introductory access window begins December 8. Meta AI Research gives
December 8 with explicit same-day availability for the exact API ID, and Google
Cloud records December 8 for its own preview. The card records the regular published
token rates. OpenCode advertises the temporary `muse-ember-1.1-free` offer, outside
the Standard bindings covered here.
[Meta AI Research](https://research.meta.ai/blog/muse-ember-1-1) ·
[Meta for Developers](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1) ·
[Google Cloud model card](https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1) ·
[OpenCode Zen](https://opencode.ai/docs/zen/)

## `text.catalog["meta/muse-wonder-1.0"]` and `text.catalog["meta/muse-spark-1.3"]`

The native model references publish the context limit. Spark's GitHub agent
example configures 131,072 output tokens, with the same count published as a
binding limit by OpenCode for Wonder and Spark. The native Model API output
limit remains unspecified for both cards. Cloudflare's own Spark cache-read
rate is $0.16 per million tokens. Its pricing table gives no explanation for
the difference from Meta's $0.15 rate.
[Meta Muse Wonder](https://dev.meta.ai/docs/muse-wonder) ·
[Meta Muse Spark](https://dev.meta.ai/docs/muse-spark) ·
[Meta Spark example](https://dev.meta.ai/docs/cookbook/github-agent) ·
[OpenCode model list](https://opencode.ai/zen/v1/models) ·
[Cloudflare Muse Spark 1.3](https://developers.cloudflare.com/ai/models/meta/muse-spark-1.3/) ·
[Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits)

## Gemini Omni 1.2 Flash on fal (2026-12-18)

fal lists six endpoints for `google/gemini-omni-flash/v1.2`. Each link on the
card points to the submit input and the final result for the same endpoint.
The queue submission response is a job status. The final result provides
one video file reference.

fal lists 3–15-second generation with a 720p default, including when a first
frame is supplied. An optional last frame caps the input duration at 10
seconds. The reference endpoint accepts up to ten images and up to three
videos of up to 15 seconds each. Those are fal's published constraints.
Google's Gemini API separately describes six reference images, reference
videos up to three seconds, and a lower video count for longer generations.

- https://fal.ai/models/google/gemini-omni-flash/v1.2/image-to-video/api
- https://fal.ai/models/google/gemini-omni-flash/v1.2/reference-to-video/api
- https://aistudio.google.com/docs/omni

Text, image, references, edit and extend each publish resolution-specific
video-second prices of USD 0.0273, 0.0819, 0.1229 and 0.2457 for 360p, 720p,
1080p and 4K. Edit uses the edited video length. Extend uses only the
new continuation length. The USD 1.50 per million input tokens published
for text, image, edit and extend is a separate rate. The image and extend
pages also describe the source media as unbilled, so those pages do not
establish how their broad token wording applies to the source. The reference
page describes separate input and text/thought output token charges without
stating exact prices. The card records the established rates without treating
the output video component as the complete cost.

- https://fal.ai/models/google/gemini-omni-flash/v1.2/text-to-video
- https://fal.ai/models/google/gemini-omni-flash/v1.2/image-to-video
- https://fal.ai/models/google/gemini-omni-flash/v1.2/reference-to-video
- https://fal.ai/models/google/gemini-omni-flash/v1.2/edit
- https://fal.ai/models/google/gemini-omni-flash/v1.2/extend

For upscaling, the request schema declares a source video and a target
resolution. The overview mentions a text instruction, but the request
schema declares no prompt field. fal publishes rates for particular
source/target pairs, including 1080p to 4K, which Google Cloud expressly
excludes from its own standalone upscale contract. The two services'
statements are kept separate. The fal request has no source-resolution
field, so the pair-dependent rates are recorded in sourced qualifications.

- https://fal.ai/models/google/gemini-omni-flash/v1.2/upscale
- https://fal.ai/models/google/gemini-omni-flash/v1.2/upscale/api
- https://docs.cloud.google.com/gemini/platform/models/video/upscale-videos
