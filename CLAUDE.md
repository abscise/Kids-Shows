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

- Generate through the `higgsfield` CLI. Ignore the connector (MCP) setup steps
  in `ai-kids-cartoon-videos`.
- Length is 60 or 120 seconds, the only lengths the song workflow supports (not
  2 to 4 minutes). Default to 60.
- Scenes are 10-second clips, 6 or 12 per video. Put the 2 to 4 second beats
  inside each clip's prompt.
- Songs are 100 or 112 BPM, and the characters do not lip-sync.
- Pick models from the installed Higgsfield skills and the live
  `higgsfield model list`, not the older model named in
  `ai-kids-cartoon-videos`.

## Making an episode

1. Check `higgsfield account status`. If signed out, the user has to sign in.
2. Pitch ideas, or go straight on if the user gave one. Reuse a character from
   `characters/` when it fits.
3. For a new character, make the character sheet and get the user's OK.
4. Write the lyrics and storyboard. Show them with the estimated credit cost,
   and get the user's OK before generating the song and scenes.
5. Generate the song, then the first scene. Check that scene against the
   character sheet before generating the rest.
6. Assemble, review the finished video, and send it to the user.
7. Provide the title, description, tags, playlist and thumbnail.

## Files

- `characters/<name>/`: approved sheet plus `character.md` (name, palette,
  outfit, personality, exact prompt).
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
