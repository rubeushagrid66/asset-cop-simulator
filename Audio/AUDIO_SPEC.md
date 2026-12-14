# Audio spec (shopping list)

Status: Ready (spec only). Audio is recorded or licensed, not generated here. Deliver WAV (48 kHz, 16-bit) + OGG (q6). Loudness targets: music -18 LUFS, sfx -14 LUFS, voice -16 LUFS. Every file needs a licence line in `Audio/LICENSES.md` (template at bottom). No unlicensed or "free for non-commercial" material. Upload to Roblox only after Muse confirms the Roblox audio privacy rules.

## Music layers (stems, same tempo/key, loop-clean)
| id | Layer | BPM / key | Length | Use |
|---|---|---|---|---|
| music-patrol-base-v1 | Light jazz-funk, bass + drums | 104, C major | 64 bars | always on, patrol |
| music-patrol-melody-v1 | Whistle/glockenspiel hook | 104, C | 64 bars | fades in when a mission is active |
| music-pursuit-v1 | Driving percussion + brass stabs | 128, A minor | 32 bars | pursuit only |
| music-hq-v1 | Calm marimba, no drums | 90, F | 32 bars | HQ interior |
| music-night-v1 | Soft pads + vibes | 84, D minor | 32 bars | night / rain |
| music-rankup-v1 | 3 s fanfare sting | 120 | 3 s | rank up |
| music-daily-v1 | 2 s cheerful sting | 120 | 2 s | daily reward |

## Sirens (Audio/Sirens)
siren-wail-v1 (loop 4 s), siren-yelp-v1 (loop 2 s), siren-horn-v1 (one-shot 0.6 s), siren-radio-chirp-v1 (0.3 s). Toy-like, not realistic; no copyrighted dispatch codes.

## Foley (Audio/Foley)
Door open/close, coin pickup, XP tick (rising 3 notes), UI click, UI back, UI deny, handcuff click, net launch, ticket-pad tear, bike bell, scooter motor loop, patrol-car engine loop, boat motor loop, helicopter rotor loop, footsteps (pavement, grass, wood), rain loop, bird ambience (day), crickets (night), crowd murmur (plaza), donut-shop bell, bank vault clunk, cat meow (Mochi), dog bark (Biscuit), balloon pop.

## Voice (Audio/Voice)
Voice stays OFF for players. Optional one-shot NPC barks only if Muse enables them: "Thank you, Officer!", "Help!", "Stop right there!", "Good job!". Use a licensed voice actor with a written release; no AI-cloned real voices.

## Licence note template (one per file)
```
file: siren-wail-v1.ogg
source: <vendor / recording session>
licence: <name + URL>  commercial use in Roblox: yes/no
attribution required: yes/no  text: <...>
purchased/recorded on: <date>  by: <name>
```
