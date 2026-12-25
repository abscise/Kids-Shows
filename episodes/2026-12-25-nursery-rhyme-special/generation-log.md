# Generation log

Credit limit approved by the director: 500. Pictures cost 2 credits each.

| Picture | Higgsfield job | Note |
|---|---|---|
| place | `58e7f6a9-f03c-491a-bf2c-fc9d4688bf0d` | Good |
| shot 7 v1 | `0c43b593-5178-400c-a4d0-c5ec6e0ac638` | Wrong animals |
| shot 5 v1 | `0c300498-a194-479f-9fcb-c50e2063abbd` | Too far away, coat too pale |
| shot 5 v2 | `f46fd397-9885-49a8-a6d0-ff7e12ac9d86` | Checked |
| shot 6 | `336809ea-5297-466a-9066-cd3851fa2560` | Checked |
| shot 9 | `52c57486-a923-466f-8525-8bb8aa04eb28` | Good |
| shot 10 | `beaf5f84-90bd-4056-b192-11f6eb37b44d` | Good |
| shot 11 | `b09f6ee5-1647-41f2-b69e-75a71275e048` | Checked |
| shot 13 v1 | `e73c2cd8-65bd-4617-816a-13089c971b8e` | Pets too small, Nopalito too tall |
| shot 13 v2 | `16a2b432-1eb3-47a0-a714-9a7ee57b6743` | Wrong poncho and vest |
| shot 14 v1 | `74b4137d-7fa5-4c27-a7ff-7a292479718f` | Sleeping dogs turned into cats |
| shot 14 v2 | `8572a09f-c56b-4157-82a1-08beea23699b` | Checked |
| shot 13 v3 | `fcf5bed6-64b1-4c78-a4ce-eafb1adcfc0f` | Good, cropped closer |
| shot 7 v2 | `d4442075-0dda-4807-a918-47a889e144d9` | Two Canelitas; the extra one was painted out by hand |
| shot 7 v3 | `47e8a5e9-b4d3-4673-a960-214b2045221e` | Edit had no effect, not used |

Spent on pictures: 30 credits. The versions to use are in `previews/`, approved by the director on 2026-12-25.

The chorus picture shows a second, empty basket on the stage. The clips must have only one basket.

## Clips

Happy Wan, 1080p, 4 credits per second, with the matching piece of the song as audio reference.

| Clip | Higgsfield job | Song | Credits | Note |
|---|---|---|---|---|
| shot 5 v1 | `34d1a914-f962-4b8c-b907-57984d799f2b` | 21.52 to 24.52 s | 12 | Lip-sync and claps good. Rejected: a single raised toe looks like a rude gesture |
| shot 5 v2 | `0d77ae9c-a5d6-4a12-b135-97fd1b29bb76` | 21.52 to 24.52 s | 12 | Good. Start the clip at 0.137 s so the claps land on the words. Approved |
| shot 7 v1 | `47ccfd9f-19f2-4677-b266-23984488322b` | 27.60 to 35.60 s | 32 | Good: four correct pets, one basket |
| shot 1 v1 | `1a1fada1-5791-487c-803a-9c57f68d54c3` | 0.00 to 6.00 s | 24 | Good |
| shot 2 v1 | `f0c6e965-7b96-41e7-b20f-9ed80b626d4c` | 5.58 to 11.58 s | 24 | Good |
| shot 3 v1 | `ece12120-26a7-4fad-9b5c-f235b84b8deb` | 10.63 to 17.63 s | 28 | Good |
| shot 4 v1 | `aa643c75-d536-4c3d-8195-206744ee1af1` | 16.83 to 21.83 s | 20 | Good |
| shot 6 v1 | `fe681c31-9e46-42d4-9145-9ef954403653` | 24.45 to 28.45 s | 16 | Good |
| shot 8 v1 | `28d89d50-504d-4701-a994-1aae93b741d1` | 35.06 to 44.06 s | 36 | Rejected: claps come on "wake up" instead of "clap, clap" |
| shot 9 v1 | `7e9a3075-4570-4ca3-b338-724910567c7c` | 43.28 to 48.28 s | 20 | Good |
| shot 10 v1 | `232e6a2e-1e8e-4564-bfc2-82b8ad6660b1` | 47.37 to 53.37 s | 24 | Rejected: Piloncito vanishes from the basket at the end |
| shot 11 v1 | `a80bf51e-0e7a-418e-b1aa-a4ce508bee43` | 53.24 to 61.24 s | 32 | Good |
| shot 12 v1 | `374ec72f-f394-47d2-a2ba-2398e91b30d2` | 60.28 to 70.28 s | 40 | Good |
| shot 13 v1 | `834f3957-8445-4ff9-92fb-38148161841c` | 69.60 to 77.60 s | 32 | Good. Runs 0.27 s late, corrected in editing |
| shot 14 v1 | `cb088f53-2fbf-4e06-8b17-b15f705a58a7` | 76.40 to 82.40 s | 24 | Good. Runs 0.13 s early, corrected in editing |
| shot 10 v2 | `6e37dcfd-eafc-40e4-8507-df1b801eabfa` | 47.37 to 53.37 s | 24 | Good |
| shot 8 v2 | `54862ea8-0fb9-47ca-ad51-8e29c93281e5` | 36.24 to 43.24 s | 28 | Good: claps land on the words |
| shot 9 picture v2 | `08f2262a-7646-4215-bb85-49ee09c9816d` | Concha changed at the director's request | 2 | Good, `previews/shot-09-v2.jpg` |
| shot 9 v2 | `16db544e-f7d0-4317-a699-55d768dd7e22` | 43.28 to 48.28 s | 20 | Good. Replaces v1, whose concha looked like a brain |

Rule for every clip: no counting on toes. Paws stay open and round, with no pointing, no fists and no single raised toe.

## Assembly

`production/edit.py` builds the film from the clips and the song: `python3 edit.py OUT.mp4 -0.06`. Total spent: 480 of 500 credits.
