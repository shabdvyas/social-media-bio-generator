# Social Media Bio Generator

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Offline](https://img.shields.io/badge/offline-no%20API%20keys-brightgreen)

Write a clean, platform-ready bio for Instagram, X, TikTok, LinkedIn or YouTube — fully offline, no logins, no API keys.

## Features

- Four tones: `professional`, `funny`, `minimal`, `creator`
- Respects each platform's real character limit (Instagram 150, X 160, TikTok 80, LinkedIn 220)
- Generates several options so you can pick your favourite
- Auto-trims bios that run over the limit

## How to Run

```bash
python3 social_media_bio_generator.py --name "Shabd Vyas" --role "AI Engineer" --interests "AI,animation,football" --tone professional
python3 social_media_bio_generator.py --platform tiktok --tone funny --count 5
```

## Example output

```
--- Option 1 (74/150 chars) ---
AI Engineer | Ai | Animation | Football
Building in public, one post at a time.
```

## Author

**Shabd Vyas** — Junior AI Engineer
