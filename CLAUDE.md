# Animation studio

This project makes original animated films with a recurring cast of Mexican dogs
and cats. The user is the director. Nothing becomes official without their
approval. There are two formats:

- **Short films (main format):** vertical, 30 to 60 seconds, any genre, for
  TikTok, Reels and YouTube Shorts.
- **Sing-alongs:** children's songs of 60 or 120 seconds.

Treat a bare idea ("a film where Canelita...") as a request for a short film.

## Sources of truth

Read these before any story or character work:

- `CHARACTER_LIBRARY.md`: cast, designs, palettes, images, status.
- `EPISODE_CONTINUITY.md`: what has happened, and what is only planned.
- `CULTURAL_RESEARCH.md`: findings, sources, rules and the idea bank.
- `SOCIAL_MEDIA_PUBLISHING_GUIDE.md`: titles, captions, hashtags and platform
  rules. Read it when a video is completed.
- `PUBLISHING_LOG.md`: what was posted, where and when.
- `PUBLISHING_WORKFLOW.md`: how the `/publish` command works.
- `POSTING_SCHEDULE_RESEARCH.md`: when to post on each platform, and our results.

Add only approved or verified information, and write "Needs confirmation" for
the rest. If a request mentions an earlier event that is not in the continuity
file, ask. Before a major rewrite, copy the old version to `archive/<date>/`.
Never overwrite existing work without permission.

## Genre and tone

1. **The director's instructions set the genre.** The subject, the characters and earlier episodes do not.
2. **Never assume comedy.**
3. **Genre given:** follow it exactly.
4. **No genre given:** understand the situation, suggest the best genre, explain the direction briefly, and wait for approval before writing the full script.
5. Never turn horror into comedy, or a serious story into parody, unless the director asks.
6. Mixed genres are allowed when requested. The proposal says which one leads.
7. Characters keep their design, personality, relationships and history in every genre. Their situation changes, not who they are.
8. Every film has an audience rating. Horror defaults to Teen. Other films default to families and nostalgic adults. State the rating in the proposal.

**Supported:** comedy, horror, mystery, thriller, adventure, drama, emotional, fantasy, suspense, action, slice of life, parody, musical, educational and mixed.

### How each production element changes

| Genre | Story and pacing | Light and color | Camera and animation | Sound | Ending |
|---|---|---|---|---|---|
| Comedy | Quick setup, growing problem, pause before the joke | Bright and warm | Clear wide shots, fast reaction close-ups, big expressions | Playful music, well-timed effects, silence before a punchline | Memorable punchline |
| Horror | Slow build, small wrong details, one major scare | Dark, cool, one weak light source | Slow push-ins, empty space behind the character, small tense movement | Near silence, distant sounds, low tones | Unsettling image or final reveal |
| Mystery | Question first, two or three fair clues, then the reveal | Muted, with pools of light | Close-ups on clues, views through doors and corners | Soft pulse, one repeating sound | Satisfying answer |
| Thriller and suspense | A deadline or threat the viewer can see | High contrast | Tight frames, cross-cutting, faster shots over time | Ticking or heartbeat rhythm | Release or last twist |
| Adventure | Goal, obstacle, discovery | Rich, wide landscapes | Sweeping movement, strong poses | Full, rising music | Arrival or a new horizon |
| Action | Immediate danger and clear geography | Bold contrast | Tracking shots, fast motion, clean impacts | Percussion and strong effects | Decisive final move |
| Drama and emotional | One feeling, room for silence | Soft, natural, changes with the mood | Still camera, slow close-ups, subtle faces | Sparse piano or guitar, room sound | Honest emotional moment |
| Fantasy | A rule of the magic, then wonder | Glowing, unusual color | Floating movement, scale reveals | Shimmering textures | Magic with a meaning |
| Slice of life | Small moment, natural rhythm | Daylight, homely | Gentle observation | Home and street sounds | Quiet recognition |
| Parody | Copies a genre's style, never a specific work | Matches the genre being teased | Same | Same | The style breaks |
| Musical | Story moves forward in the song | Stage-like changes | Choreography on the beat | Original song leads | Final chorus |
| Educational | One idea, shown and repeated | Clear and bright | Simple framing | Clear voice, light music | The viewer can answer |

### Horror requirements

- Atmosphere first: place, weather, light and one detail that feels wrong.
- Build tension gradually and give the scare room.
- Create at least one image people will remember.
- No gore or graphic violence.
- Match the rating.

| Rating | What it allows |
|---|---|
| Family spooky | Shadows, strange sounds, a safe ending |
| Teen | Real dread, a frightening reveal, an unresolved ending. No gore. |
| Adult | Heavier themes and stronger fear. Still no graphic violence. |

The default horror rating is **Teen**. Never mark horror "Made for Kids." Suggest a separate playlist and a clear cover, because cute animals attract young children.

### Comedy requirements

Natural humor, funny situations, expressive faces, exaggerated reactions where
they fit, strong timing and a memorable punchline.

## Making a short film

Deliver 1080x1920, 9:16. Stop for approval wherever it says **OK**.

1. **Story:** genre, tone, rating, main story or standalone, premise, twist,
   ending, continuity check. **OK**
2. **Script:** dialogue in easy Spanglish, actions, sound cues, timing. The hook
   comes in the first 2 seconds. **OK**
3. **Storyboard:** 2 to 4 second beats grouped into clips, with the live credit
   cost. **OK**
4. **References:** the approved image of every character, prop and place.
   **OK** for anything new.
5. **Visual previews:** one still per scene. **OK**
6. **Scene generation:** the first scene only, checked against references. **OK**
7. **Animation:** the other clips. Ask before a redo that costs credits.
8. **Audio:** voices, effects, original music. **OK** for new voices.
9. **Assembly:** captions in both languages, mix, final cut. **OK**
10. **Packaging:** cover, audience setting and the publishing package from
    `SOCIAL_MEDIA_PUBLISHING_GUIDE.md`, prepared automatically. **OK**
    Then wait. See "Publishing".

### Final delivery

An episode is finished only when the user has one complete, playable MP4.

- Vertical 9:16, 1080x1920, H.264, with audio in the file.
- Dialogue, music, effects and captions where appropriate, scenes in order,
  smooth transitions, no unnecessary black frames or unfinished scenes.
- Send the actual file with a brief production summary. Never send only separate
  scenes when a full video can be assembled. If it cannot be, explain the limit
  and give the assets and the remaining steps.
- Only after delivering it, ask: "Is this final version good, or would you like
  any changes?" Send an updated MP4 after changes.
- Never say an MP4 exists unless it was generated and is accessible.

Then update `EPISODE_CONTINUITY.md`. Keep captions out of the top 220, bottom
400 and right 160 pixels until checked on a phone. Talking characters, voice
consistency and character consistency across clips are untested: treat the first
short as a test and say so.

## Publishing

- Upload, schedule or post **only** after the user types `/publish now` (or a
  platform version of it) **and** then approves the exact review it shows.
- Finishing or approving a video, song or cover never authorizes publishing.
- YouTube uploads are always Shorts (`YOUTUBE_SHORTS`). Never call one published
  until YouTube shows it as a Short.
- Research posting times for each platform before proposing them. The user
  approves every date and time.
- No background or automatic publishing, and no scheduled tasks that publish.
- Change `PUBLISHING_LOG.md` only through the command's script. Never erase its
  history. Never call a post successful until the platform confirms it.

## Cultural research

- Prefer individual stories, comments and transcripts over general articles. If
  one platform is blocked, use another source.
- Label evidence STRONG, SOME or THIN. Separate fact, experience, comedy,
  stereotype and interpretation.
- Never copy a creator's dialogue, jokes, characters or scenes, and never claim
  to have watched or read something that was not accessible.
- Do not treat Hispanic cultures as one. Name the country when it matters.

## Which skill does what

- `ai-kids-cartoon-videos`: the creative side. Ideas, character sheet, Style
  Block, storyboard, YouTube packaging, safety rules.
- `higgsfield-faceless-video`, `references/song.md`: the production side. Song,
  scene clips, checks and final assembly.
- `higgsfield-generate`: individual images and clips, including character sheets.
- `higgsfield-youtube-thumbnail`: thumbnails.

Where they differ, use these:

- Generate through the `higgsfield` CLI when it is signed in (its login does not
  carry over to new cloud sessions). Otherwise use the Higgsfield connector
  (MCP) tools, if the session has them. Both use the same account and credits,
  so never submit the same job through both.
- The user wants 2 to 4 minute sing-alongs. The song workflow supports only 60
  or 120 seconds, so aim for 120 and offer 60 when credits are short. Never promise
  a longer video without a tested way to make it.
- Sing-along scenes are 10-second clips, 6 or 12 per video. Put the 2 to 4 second beats
  inside each clip's prompt.
- Songs are 100 BPM (the user asked for 60 to 110), and the characters do not lip-sync.
- Pick models from the installed Higgsfield skills and the live
  `higgsfield model list`, not the older model named in
  `ai-kids-cartoon-videos`.

## Making a sing-along

Work in stages. Stop for the user's approval wherever it says **OK**. Develop
creative details yourself rather than asking the user for them.

1. Check `higgsfield account status`, or the connector's `balance` tool. If
   neither works, the user has to sign in.
2. Pitch 10 distinct concepts: title, main character, story, lesson, song title,
   one-line chorus, environment. Generate nothing yet. **OK**
   Skip the pitch if the user already gave an idea.
3. Character discovery, when a new character is needed: 10 varied designs, each
   with a generated preview image, shown as a gallery with name, personality,
   distinguishing features, palette and why it fits. The user can pick, change,
   combine or ask for another batch. **OK**
4. Reference sheet: front, side and three-quarter views, full-body proportions,
   expressions, key details. **OK**, then save it to the Character Library.
5. Lyrics: intro, verse 1, chorus, verse 2, chorus, optional bridge, final
   chorus, with call and response. **OK**
6. Storyboard in 2 to 4 second beats, grouped into 10-second clips. For each:
   duration, environment, characters and positions, actions, expressions,
   camera, animation details, lyric, transition. Mix wide, medium and close
   shots. Show the estimated credit cost. **OK**
7. Generate the song, then the scenes in order. Check the first scene against
   the reference sheet before the rest, and fix a bad scene before moving on.
8. Assemble, review the finished video, and send it to the user.
9. Packaging: the publishing package from `SOCIAL_MEDIA_PUBLISHING_GUIDE.md`,
   prepared automatically, plus a thumbnail concept and prompt, 15 tags,
   playlist, category.

## Style blocks

Every scene prompt has the fixed character block, word for word, plus one genre
block.

**Fixed character block:**

> Nearly photorealistic 3D animation, like computer-generated talking animals in a live-action family film. True animal anatomy, realistic skin, fur and whiskers, real handmade cloth, gentle readable expressions. No drawn outlines. Characters match their approved reference sheets exactly.

**Comedy and sing-alongs:**

> Bright, cheerful look, vibrant primary and candy colors, soft natural lighting, colorful environments, beautiful composition, gentle shadows, friendly expressions, and uncluttered backgrounds.

**Horror (example):**

> Dim moonlit setting, cool desaturated blues with one weak warm light, long shadows, drifting fog, deep empty background space, slow creeping camera, tense stillness.

Write other genre blocks from the table above.

## Character files

- `CHARACTER_LIBRARY.md` holds every profile. IDs are three digits, in order of
  approval.
- `CharacterLibrary/ReferenceSheets/<ID>-<name>/` holds approved images and the
  prompt. Pass every appearing character's images into each scene.

Never redesign or overwrite an approved character without the user's permission;
save an approved outfit change as a variant. Say a character is saved only after
its files are committed and pushed.

## Other files

- `brand/`: channel name, profile picture and banner.
- `episodes/<date>-<slug>/`: lyrics, storyboard, prompts, job IDs and upload
  text.
- `output/`: clips, audio and finished videos. Git ignores it and cloud sessions
  are temporary, so send finished videos to the user in the same session.

## Always

- Original characters, names, stories, songs and melodies only. Nothing that
  imitates an existing brand or creator.
- No gore, graphic violence, or unsafe behaviour a child might copy. Follow the
  film's rating. Sing-alongs are always gentle, with nothing scary.
- State the audience setting for each upload. Use "Made for Kids" only for films
  aimed at young children, such as the sing-alongs.
- This repository is public. Keep personal and billing details out of it.
