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
| `SOCIAL_MEDIA_PUBLISHING_GUIDE.md` | Titles, captions, hashtags and brand voice |
| `episodes/<date>-<slug>/upload.md` | The approved text for each video |

## Steps

Find videos → check for duplicates → prepare packages → show the review → **stop for approval** → publish → confirm → update the log.

## Protection against duplicates

- Every video has an ID (`PDR-001`), a file fingerprint, and a visual fingerprint that can recognize a re-compressed copy.
- The script refuses to register the same video twice, to mark a post `PUBLISHED` without a confirmed link or ID, and to change a `PUBLISHED` entry without a written correction.
- `check` compares the log with the public YouTube feed and TikTok's public video count. It cannot see private, draft or scheduled posts, or Instagram.
- The script protects the log. The approval step is an instruction that Claude follows, not a technical lock on the platforms.

## Connections

Checked on 2026-12-25. Check again each time.

| Connection | State | Reaches |
|---|---|---|
| Buffer | **Connected to the director's Claude account.** Not tested: its tools were not loaded in the session that built this, so use a new session. Which channels are linked inside Buffer: needs confirmation | TikTok, Instagram and YouTube, once each channel is linked inside Buffer |
| Higgsfield's TikTok posting | Tool available, **no TikTok account linked** | TikTok only. The director presses the final button in its form |
| Instagram, YouTube directly | No connection. Use Buffer | - |

Before the first post: link the TikTok, Instagram and YouTube accounts inside Buffer, then start a new session so its tools load. Passwords and keys never go in the chat or this public repository.

### Known limits

From search summaries of Buffer's own pages. Not yet tested with our account.

| Topic | What we know |
|---|---|
| Made for Kids (YouTube) | Can be set, but **the default is off**. Always send it |
| AI label | Can be set for YouTube and TikTok. **Instagram: not confirmed.** It may have to be turned on in the app |
| Cover image | Buffer's help says a separate cover cannot be uploaded; a frame from the video is chosen. Its developer pages mention a thumbnail link. **Test first.** Otherwise add the cover in each app |
| Pinned comment | Buffer offers a first comment on Instagram (paid plans), with a reported bug. Otherwise the director adds it by hand |
| Video upload | By public link, or a newer direct upload. A public link means anyone with the link can open the file, so it is made only after approval |
| Plan limits and price | Needs confirmation |

## Video files

Videos are not stored in this public repository, and cloud sessions are temporary. If a new session does not have the file, the director attaches the saved MP4 and the fingerprint confirms it is the approved one. A copy that an app re-compressed will have a different file fingerprint, so Claude will ask before using it.

## Sources

[Buffer YouTube fields](https://developers.buffer.com/types/YoutubePostMetadataInput.html), [TikTok fields](https://developers.buffer.com/types/TiktokPostMetadata.html), [changelog](https://developers.buffer.com/changelog.html), [roadmap](https://developers.buffer.com/roadmap), [sharing videos](https://support.buffer.com/articles/sharing-videos-through-buffer-LOe2p2rnAI), [media uploads](https://buffer.com/resources/api-media-uploads/), [Claude Code skills](https://code.claude.com/docs/en/skills)
