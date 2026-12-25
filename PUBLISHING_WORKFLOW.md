# Publishing Workflow

How the `/publish` command works. The director decides when it starts and approves everything that goes public.

## Commands

| Command | What it does |
|---|---|
| `/publish now` or `/publish now all` | Finds finished, unpublished videos and prepares a review for all platforms |
| `/publish now tiktok` | The same, TikTok only |
| `/publish now instagram` | The same, Instagram Reels only |
| `/publish now youtube` | The same, YouTube Shorts only |
| `/publish status` | Shows the status of every video, with links |
| `/publish check` | Looks for duplicates and disagreements |

**Two keys are needed for every post:** the command, and then the director's approval of the exact review.

## Files

| File | Purpose |
|---|---|
| `.claude/skills/publish/SKILL.md` | The command. Only the director can start it (`disable-model-invocation: true`) |
| `.claude/skills/publish/scripts/publog.py` | Reads and updates the log. It cannot publish |
| `PUBLISHING_LOG.md` | Permanent history |
| `POSTING_SCHEDULE_RESEARCH.md` | When to post on each platform, the evidence, and our own results |
| `SOCIAL_MEDIA_PUBLISHING_GUIDE.md` | Titles, captions, hashtags and brand voice |
| `episodes/<date>-<slug>/upload.md` | The approved text for each video |

## Steps

Find videos → check for duplicates → prepare packages → review posting times → show the review → **stop for approval** → publish → confirm → update the log.

## Protection against duplicates

- Every video has an ID (`PDR-001`), a file fingerprint, and a visual fingerprint that can recognize a re-compressed copy.
- The script refuses to register the same video twice, to mark a post `PUBLISHED` without a confirmed link or ID, and to change a `PUBLISHED` entry without a written correction.
- `check` compares the log with the public YouTube feed and TikTok's public video count. It cannot see private, draft or scheduled posts, or Instagram.
- The script protects the log. The approval step is an instruction that Claude follows, not a technical lock on the platforms.

## YouTube Shorts

Every YouTube upload is a Short, recorded as `YOUTUBE_SHORTS`.

- **Before:** `scan` checks that the video is vertical and no longer than 3 minutes. Buffer receives it with type `short`.
- **After it is live:** `publog.py shorts <video id>` opens the video's `/shorts/` address. YouTube keeps Shorts there and sends regular videos to the normal page. This was tested with real Shorts and regular videos on 2026-12-25. It is how the site behaves today, not an official tool.
- The script refuses to record a YouTube post as published unless this check passes. Private videos cannot be checked, so they stay `NEEDS_VERIFICATION`.

## Connections

Checked on 2026-12-25. Check again each time.

| Connection | State | Reaches |
|---|---|---|
| Buffer | **Connected.** TikTok, Instagram (business account) and YouTube channels are linked and active. No posts in Buffer yet. Scheduling works. No post has gone live yet | TikTok, Instagram and YouTube |
| Higgsfield's TikTok posting | Tool available, **no TikTok account linked** | TikTok only. The director presses the final button in its form |
| Instagram, YouTube directly | No connection. Use Buffer | - |

Uploading a file from a cloud session needs `uploads.buffer.com` in the environment's allowed hosts. Passwords and keys never go in the chat or this public repository.

### Known limits

From Buffer's own tool descriptions, read on 2026-12-25. Scheduling was tested on 2026-12-25. No post has gone live yet.

| Topic | What we know |
|---|---|
| Made for Kids (YouTube) | Can be set. **Always send it**: Buffer's documentation says the default is off |
| AI label | Can be set on all three platforms. **Always send it** |
| Cover image | No separate cover file. TikTok and Instagram: choose a frame from the video. YouTube: no choice in Buffer. Our covers must be added in each app, where the app allows it |
| Pinned comment | Instagram only, as a first comment, on paid plans. Otherwise the director adds it by hand |
| Visibility | YouTube: public, private or unlisted. TikTok and Instagram: no setting in Buffer |
| Timing | Now, or at an exact time. **Always state it**: with no choice, Buffer adds the post to its queue and publishes it later |
| Video upload | Direct upload up to 100 MB, only after approval |
| Current plan | 3 channels and 10 scheduled posts |

## Video files

Videos are not stored in this public repository, and cloud sessions are temporary. If a new session does not have the file, the director attaches the saved MP4 and the fingerprint confirms it is the approved one. A copy that an app re-compressed will have a different file fingerprint, so Claude will ask before using it.

## Sources

[Buffer YouTube fields](https://developers.buffer.com/types/YoutubePostMetadataInput.html), [TikTok fields](https://developers.buffer.com/types/TiktokPostMetadata.html), [changelog](https://developers.buffer.com/changelog.html), [roadmap](https://developers.buffer.com/roadmap), [sharing videos](https://support.buffer.com/articles/sharing-videos-through-buffer-LOe2p2rnAI), [media uploads](https://buffer.com/resources/api-media-uploads/), [Claude Code skills](https://code.claude.com/docs/en/skills)
