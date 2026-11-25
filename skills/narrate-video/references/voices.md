# TTS Voice Reference

## Provider overview

- `azure` is the default provider. Its voice depends on the narration language.
- `gemini` uses `gemini-3.1-flash-tts-preview` and AI Studio's prebuilt voice library. Gemini voices are style-based rather than language-specific.
- `elevenlabs` uses Eleven v4 and accepts Voice Library IDs and existing cloned voice IDs.

## Azure: default voices

Select by the actual narration language. Each optional setting in `~/.narrate_video.env` overrides only its own row. An explicit per-video voice takes precedence over both.

| Narration | Default Azure voice | Optional setting |
|-----------|---------------------|------------------|
| English | `en-US-Jimmie:DragonHDFlashLatestNeural` | `VOICE_EN_NAME` |
| Chinese, mixed Chinese/English, or other | `zh-CN-YunyangNeural` | `VOICE_NAME` |

The non-English default is a selection policy, not a guarantee of support for other languages; for unsupported text, explain the limitation before synthesis rather than silently translating or substituting voices.

## Azure: optional voices for explicit language-specific requests

These alternatives do not replace the default selection rule above.

| Language | Voice Name |
|----------|------------|
| Japanese | `ja-JP-MasaruMultilingualNeural` |
| Korean | `ko-KR-HyunsuMultilingualNeural` |
| French | `fr-FR-VivienneMultilingualNeural` |
| German | `de-DE-FlorianMultilingualNeural` |
| Spanish | `es-ES-XimenaMultilingualNeural` |

For an explicit request for another unlisted language, prefer Azure `MultilingualNeural` voices first, then the best available `Neural` voice.

## Gemini: recommended voices by style

These are the same `voiceName` values exposed in Google AI Studio's Gemini TTS voice library.

| Use case | Voice Name | Style |
|----------|------------|-------|
| Neutral product demo | `Kore` | Firm |
| Friendly walkthrough | `Achird` | Friendly |
| Upbeat promo | `Puck` | Upbeat |
| Calm explainer | `Umbriel` | Easy-going |
| Warm narration | `Sulafat` | Warm |
| Breezy social clip | `Aoede` | Breezy |
| Mature documentary tone | `Gacrux` | Mature |
| Clear instructional read | `Iapetus` | Clear |

Other commonly useful Gemini voices: `Charon`, `Fenrir`, `Leda`, `Orus`, `Autonoe`, `Enceladus`, `Despina`, `Erinome`, `Achernar`, `Pulcherrima`, `Vindemiatrix`, `Sadachbia`, `Sadaltager`.

## ElevenLabs: Mandarin and custom voices

The template uses [Eleven v4](https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech) (`eleven_v4`) with the single-speaker [Create speech API](https://elevenlabs.io/docs/api-reference/text-to-speech/convert). The default voice is [Adam Li](https://elevenlabs.io/app/voice-library?voiceId=hZTuv9Zqrq4yHYrEmF1r) (`hZTuv9Zqrq4yHYrEmF1r`), a deep, steady narrator featured on ElevenLabs' [Mandarin page](https://elevenlabs.io/text-to-speech/mandarin-chinese). The model and voice are separate choices.

To use another voice, go to **My Voices → ⋯ → Copy voice ID**. Set `ELEVENLABS_VOICE_ID` in `~/.narrate_video.env` for repeat use, or set it directly in the copied narration script for one video. The ID must be accessible to the API key's workspace. This works for an existing authorized Instant or Professional Voice Clone; the skill does not create clones or upload samples. For a Professional Voice Clone, check that it is ready for v4 in My Voices.

[Voice Library voices](https://elevenlabs.io/docs/eleven-creative/voices/voice-library), including Adam Li, require a paid plan for API use. If the voice is unavailable, report the error and let the user choose an accessible ID rather than substituting a different voice.

## Timing estimates for segment planning

Use these rates to estimate whether a segment will fit inside its window. These are planning estimates, not guarantees.

| Language | Approx Rate | Unit |
|----------|-------------|------|
| English | ~150 | words/min |
| Chinese (Mandarin) | ~250 | chars/min |
| Japanese | ~350 | chars/min |
| Korean | ~300 | chars/min |
| French | ~150 | words/min |
| German | ~140 | words/min |
| Spanish | ~160 | words/min |

```
speech_rate_per_second = speech_rate_per_minute / 60
max_units = time_window_seconds * speech_rate_per_second * 0.8
```

Examples:
- English: a 10-second window fits about `10 * 2.5 * 0.8 = 20` words.
- Chinese: a 10-second window fits about `10 * 4.2 * 0.8 = 33` characters.
