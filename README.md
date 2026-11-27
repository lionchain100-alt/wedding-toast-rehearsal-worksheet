# Wedding-toast rehearsal worksheet

A small offline Python tool and printable planning sheet for speakers. The tool counts words in a local UTF-8 file and estimates duration at a chosen rate. It sends no requests, saves no inputs and needs only Python 3's standard library. The worksheet can also be used without Python.

## Use

Read [worksheet.md](worksheet.md), write private notes locally, then run:

```sh
python rehearse.py my-private-draft.txt --rate 130 --pauses 15
```

For a 260-word draft, 130 words/minute plus 15 seconds of pauses gives 135 seconds. This is arithmetic, not a recommended universal speaking speed. Time an actual read before deciding what fits. Token counting is a rough English-oriented heuristic; initials, punctuation, other scripts and spoken numbers can differ. This is not a teleprompter or a speech-quality score.

## Writing before timing

Choose one scene, explain what it shows, welcome the partner and end with a wish. Remove private messages, past relationships and details that someone else would not consent to sharing. Rehearsal should improve clarity, not make a sensitive story acceptable. Vows have different commitments and ceremony requirements.

If you want a structured drafting prompt after the worksheet, the [WeddingSpeechKit best man speech generator](https://weddingspeechkit.com/best-man-speech-generator) offers a free preview; a complete draft is an optional one-time paid unlock. No purchase or account on that service is needed to use this repository.

## Provenance and privacy

Published by the WeddingSpeechKit team. AI assisted drafting; the code and examples were reviewed and checked locally. This repository was created separately as an original public resource. It contains no application source, customer data, real wedding submissions, credentials or telemetry. The worksheet's example is fictional. Do not open issues containing personal speech drafts.

Code and worksheet: MIT license. No promise of a particular audience response, exact speech duration or search ranking.
