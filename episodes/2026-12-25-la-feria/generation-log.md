# La Feria: generation log

Pictures by Nano Banana Pro, 2K, 9:16. Drafts until the director approves them.

| Picture | Higgsfield job | Note |
|---|---|---|
| place-fair | `6c8d0d1f-6a03-48e7-b7b2-9b217f1185d0` | Good |
| place-coaster | `b8f5a3a7-e2d8-40ef-a0c7-ac71c24bb780` | Has invented lettering on the car. Never show it as is. |
| prev-A | `28223240-3014-4bfa-a467-f7d3b98cc023` | Good |
| prev-B | `8d87020c-4b37-4407-948a-11672ae043f5` | Needs a redo: the track rises behind them, so they seem to go down |
| prev-C | `0f5059c6-0335-4b5f-9362-166ce0537fc1` | Good |
| prev-D | `b8c39992-fd92-4969-aab6-e6cf10bfcc3a` | Needs a redo: wrong bandana color and no room for the circle |
| prev-E | `1c25ba00-89aa-4172-aea2-5a2e7821771a` | Second version. The first left out the bandana and rebozo |
| prev-B v2 | `489a060c-4c3a-4b7a-9914-d10315efab75` | Used for clip B |
| prev-D v2 | `c6edc93d-0f9c-42e7-90bd-82e3d7c3c472` | Used for the rejected first clip D |
| prev-D v3 | `eecd2361-fb4d-4c25-8b37-56a3029cb6be` | Not used. The puppy came out too small |

## Clips

Wan 3.0, 720p, 9:16, with its own voices and effects.

| Clip | Job | Result |
|---|---|---|
| A, 8 s | `31dc59c0-a4e6-4fc9-848f-dbb13c168ca8` | Used |
| B, 8 s | `d74762a8-8af0-4980-ba6f-807213ab0353` | Used. She says "Rule number three" instead of "two", so those words are cut out |
| C, 10 s | `9ba13214-6c37-422a-aaaa-93d67819ee44` | Used |
| D, 7 s | `7a64e239-9666-46ac-bb62-b3efd2831ea5` | Rejected. A full circle, but the pets look like ordinary real dogs |
| D3, 7 s | `67b77f3a-0827-4c5d-bfaa-29b034f262be` | Used from 0.6 to 5.3 s. Correct pets, but she curves back toward the car instead of closing the circle |
| E, 7 s | `3b3a03a8-ae15-49a7-98ce-cd582a10d604` | Used. The bar was already down, so clip F was added |
| F, 3 s | `d89363b2-ae37-4826-bcf3-702cdc73bdd1` | Used. Close-up of the bar coming down |

## Finished cut 1

- 39.6 s, 1080x1920, 30 fps, H.264 and AAC, -14 LUFS. Clips enlarged from 720p.
- Music and three effects are original, made in code (`production/music.py`). The edit is `production/edit.py`.
- Changes from the script: "Rule number two" removed, no complete circle, bar close-up added, "tall" captioned as "high".
- Lessons: pass a finished frame of the same film as the look reference. A wide view from above made the pets look like real dogs.

## Finished cut 2 (final, approved by the director 2026-12-25)

The director noticed lines being cut off by the next one.

- Clip A ended in the middle of "Por favor". New close-up, clip G, 4 s: `8ca660c2-6126-4755-a8ad-9650a8cbaeea`.
- Added 0.45 s after "respira", 0.2 s after "take care of you" and 0.15 s after "mareas". The pause after "respira" has room tone (`production/room.py`).
- 41.6 s. Same format and loudness as cut 1.
- Build: `G=0.8,4,6.5,1.62,3.65 STEP=2.4 python3 edit.py clip-D3.mp4 5.3`
- Lesson: ask for the line to end at least one second before the clip does, and check that the sound fades before the last frame.
