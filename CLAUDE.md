# Kids Shows: video generator

This project makes original animated sing-along videos for young children.
Treat a bare idea ("a video about brushing teeth") as a request for an episode.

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
- The user wants 2 to 4 minute episodes. The song workflow supports only 60 or
  120 seconds, so aim for 120 and offer 60 when credits are short. Never promise
  a longer video without a tested way to make it.
- Scenes are 10-second clips, 6 or 12 per video. Put the 2 to 4 second beats
  inside each clip's prompt.
- Songs are 100 BPM (the user asked for 60 to 110), and the characters do not lip-sync.
- Pick models from the installed Higgsfield skills and the live
  `higgsfield model list`, not the older model named in
  `ai-kids-cartoon-videos`.

## Making an episode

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
9. Packaging: title, thumbnail concept and prompt, description, 15 tags,
   playlist, category.

## Style Block (word for word in every scene prompt)

> Bright, glossy, high-quality 3D children's cartoon animation. Soft rounded
> shapes, expressive oversized eyes, appealing character proportions, vibrant
> primary and candy colors, clean outlines, smooth materials, soft studio
> lighting, colorful environments, beautiful composition, gentle shadows,
> polished animation, friendly expressions, and uncluttered backgrounds.

## Character Library

The series has a growing, reusable cast. Everything is under `CharacterLibrary/`:

- `MasterCharacterIndex/index.md`: the catalog. Read it before any character work.
- `CharacterProfiles/<ID>-<name>.md`: ID, name, type, category, personality,
  appearance, exact palette, proportions, face, clothing, voice, relationships,
  reference images and the exact prompt.
- `ReferenceSheets/<ID>-<name>/`: approved reference images.
- `MainCharacters/`, `SupportingCharacters/`, `Friends/`, `Family/`,
  `AnimalCompanions/`, `Villains/`, `BackgroundCharacters/`: a short pointer
  file for each character in that category.

IDs are three digits, in order of approval (001, 002...). Pass every appearing
character's reference images into each scene. Never redesign or overwrite an
approved character without the user's permission; save an approved outfit change
as a variant. Say a character is saved only after its files are committed and
pushed.

## Other files

- `episodes/<date>-<slug>/`: lyrics, storyboard, prompts, job IDs and upload
  text.
- `output/`: clips, audio and finished videos. Git ignores it and cloud sessions
  are temporary, so send finished videos to the user in the same session.

## Always

- Original characters, names, songs and melodies only. Nothing that imitates an
  existing kids brand.
- Gentle, wholesome and safe throughout: nothing scary, and no unsafe behaviour
  a child might copy.
- Remind the user to mark uploads "Made for Kids".
