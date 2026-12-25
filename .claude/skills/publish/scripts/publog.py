#!/usr/bin/env python3
"""Reads and updates PUBLISHING_LOG.md. It never uploads or publishes anything.

  publog.py status
  publog.py scan [tiktok|instagram|youtube|all]
  publog.py check
  publog.py add --episode DIR --file MP4 --title T [--song S] [--created YYYY-MM-DD]
  publog.py shorts YOUTUBE_VIDEO_ID        checks that YouTube shows it as a Short
  publog.py set VIDEO_ID PLATFORM STATUS [--url U] [--id I] [--at TIME] [--verified] [--note N] [--correction]
                [--visibility public|unlisted|private] [--youtube-id ID]
"""
import argparse, datetime, hashlib, json, os, pathlib, re, subprocess, sys, urllib.error, urllib.request

ROOT = pathlib.Path(os.environ.get("PUBLOG_ROOT") or pathlib.Path(__file__).resolve().parents[4])
LOG = ROOT / "PUBLISHING_LOG.md"
YT = "YOUTUBE_SHORTS"  # every YouTube upload is a Short
PLATFORMS = ["TikTok", "Instagram", YT]
YTF = ["YouTube video ID", "YouTube URL", "YouTube upload date", "YouTube visibility", "Shorts verification"]
STATUSES = ["NOT_PUBLISHED", "PENDING_APPROVAL", "SCHEDULED", "PUBLISHED", "FAILED", "NEEDS_VERIFICATION"]
HANDLE = "patitasdelrancho"
YT_FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=UCsGGFFjZgJSVPsSBaUNL1oA"
PHEAD = "| Platform | Status | Published or scheduled for | Post URL | Post ID | Last verified | Notes |"
HIST = "## History"


def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
def die(m): sys.exit("STOP: " + m)
def cell(s): return re.sub(r"\s+", " ", str(s)).replace("|", "/").strip() or "-"
def row(*c): return "| " + " | ".join(cell(x) for x in c) + " |"
def cells(line): return [c.strip() for c in line.strip().strip("|").split("|")]


def platform(name):
    if name.lower() in ("youtube", "shorts", "youtube_shorts"): return YT
    for p in PLATFORMS:
        if p.lower() == name.lower(): return p
    die(f"unknown platform '{name}'. Use tiktok, instagram or youtube.")


def load():
    if not LOG.exists(): die("PUBLISHING_LOG.md is missing. Restore it from git before publishing.")
    text = LOG.read_text(encoding="utf-8")
    if text.count("\n" + HIST) != 1: die("the log has no single History section. Fix it before publishing.")
    videos = {}
    for m in re.finditer(r"^## (PDR-\d{3}): ([^\n]+)\n(.*?)(?=^## )", text, re.M | re.S):
        v = {"id": m[1], "title": m[2].strip(), "fields": {}, "p": {}}
        for line in m[3].splitlines():
            if not line.startswith("|"): continue
            c = cells(line)
            if c[0] in PLATFORMS:
                if len(c) != 7 or c[1] not in STATUSES: die(f"cannot read the {c[0]} row of {m[1]}.")
                v["p"][c[0]] = c
            elif len(c) == 2: v["fields"][c[0]] = c[1].strip("`")
        if set(v["p"]) != set(PLATFORMS): die(f"{m[1]} does not have one row per platform.")
        if m[1] in videos: die(f"{m[1]} appears twice.")
        videos[m[1]] = v
    return text, videos


def save(text):
    tmp = LOG.with_suffix(".tmp"); tmp.write_text(text, encoding="utf-8"); tmp.replace(LOG)


def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height", "-of", "json", str(f)], capture_output=True, text=True)
    if r.returncode: return None
    d = json.loads(r.stdout); s = {x["codec_type"]: x for x in d.get("streams", [])}
    return {"dur": float(d["format"].get("duration", 0)), "v": s.get("video"), "a": s.get("audio")}


def look(f, dur):
    """Visual fingerprint: 8 small frames. Survives re-compression, unlike the file fingerprint."""
    out = ""
    for i in range(8):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur*(i+.5)/8:.2f}", "-i", str(f), "-frames:v", "1", "-vf", "scale=8:8,format=gray", "-f", "rawvideo", "-"], capture_output=True)
        b = r.stdout
        if len(b) != 64: return None
        a = sum(b) / 64
        out += f"{int(''.join('1' if x > a else '0' for x in b), 2):016x}"
    return out


def same_look(a, b):
    if not a or not b or len(a) != len(b): return False
    return bin(int(a, 16) ^ int(b, 16)).count("1") <= 160  # of 512. Measured: cuts of one film 5-105, different films 228+


def problems(f):
    i = probe(f)
    if not i: return ["the file cannot be read"], None
    bad = []
    if not i["v"] or (i["v"]["width"], i["v"]["height"]) != (1080, 1920): bad.append("not 1080x1920")
    if not i["v"] or i["v"]["codec_name"] != "h264": bad.append("not H.264")
    if not i["a"]: bad.append("no audio")
    return bad, i


def package(ep):
    """Problems with the publishing package in an episode folder."""
    d = ROOT / ep; bad = []; up = d / "upload.md"
    if not up.exists(): bad.append("no upload.md")
    else:
        m = re.search(r"\*\*Status:\*\*\s*(.*)", up.read_text(encoding="utf-8"))
        if not m or not m[1].startswith("Approved by the director"): bad.append("title and caption not approved")
    if not list(d.glob("cover.*")): bad.append("no cover")
    return bad


def shorts_eligible(i):
    """YouTube's rule for new uploads: vertical or square, up to 3 minutes."""
    if not i or not i["v"]: return "Not eligible: unreadable"
    w, h, d = i["v"]["width"], i["v"]["height"], i["dur"]
    return f"Eligible ({w}x{h}, {d:.1f} s)" if h >= w and d <= 180 else f"NOT ELIGIBLE ({w}x{h}, {d:.1f} s)"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None


def shorts_check(yid):
    """SHORT, NOT_A_SHORT or UNKNOWN. YouTube serves Shorts at /shorts/ID and redirects regular videos to /watch."""
    if not re.fullmatch(r"[\w-]{11}", yid): return "UNKNOWN", "not a YouTube video ID"
    try: fetch(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={yid}")
    except Exception as x: return "UNKNOWN", f"YouTube does not show a public video with this ID ({x})"
    q = urllib.request.Request(f"https://www.youtube.com/shorts/{yid}", headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.build_opener(NoRedirect).open(q, timeout=25) as h: return ("SHORT", "opens as a Short") if h.status == 200 else ("UNKNOWN", f"answer {h.status}")
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307, 308) and "/watch" in (e.headers.get("Location") or ""): return "NOT_A_SHORT", "YouTube opens it as a regular video"
        return "UNKNOWN", f"answer {e.code}"
    except Exception as x: return "UNKNOWN", str(x)


def cmd_shorts(a): print(*shorts_check(a.youtube_id), sep=": ")


def cmd_status(_):
    _, vs = load()
    print("| Video | TikTok | Instagram | YouTube |\n|---|---|---|---|")
    for v in vs.values():
        c = []
        for p in PLATFORMS:
            s, url = v["p"][p][1], v["p"][p][3]
            c.append(f"[{s}]({url})" if url.startswith("http") else s)
        print(row(f"{v['title']} ({v['id']})", *c))
    for v in vs.values():
        for p in PLATFORMS:
            if v["p"][p][1] in ("FAILED", "NEEDS_VERIFICATION", "PENDING_APPROVAL"): print(f"- {v['id']} {p}: {v['p'][p][6]}")


def cmd_scan(a):
    _, vs = load()
    want = PLATFORMS if a.platform in (None, "all") else [platform(a.platform)]
    for v in vs.values():
        f = ROOT / v["fields"]["File"]; ep = v["fields"]["Episode folder"]; bad = package(ep)
        if not f.exists(): bad.append(f"video file is not here ({v['fields']['File']}); ask the director to attach it")
        elif sha(f) != v["fields"]["File fingerprint (SHA-256)"]: bad.append("video file differs from the approved one")
        else:
            b, i = problems(f); bad += b
            if YT in want: print(f"{v['id']} Shorts rule: {shorts_eligible(i)}")
        print(f"{v['id']} {v['title']}: " + ("READY FILES" if not bad else "BLOCKED: " + "; ".join(bad)))
        for p in want:
            s = v["p"][p][1]
            act = {"NOT_PUBLISHED": "prepare", "FAILED": "check the platform first, then prepare a retry", "PENDING_APPROVAL": "show the review again",
                   "PUBLISHED": "exclude, already published", "SCHEDULED": "exclude, already scheduled", "NEEDS_VERIFICATION": "ask the director first"}[s]
            if p == YT and f.exists() and "prepare" in act and not shorts_eligible(probe(f)).startswith("Eligible"): act = "blocked: not eligible as a Short"
            if bad and "prepare" in act: act = "blocked, see above"
            print(f"  {p}: {s} -> {act}")
    known = {v["fields"]["Episode folder"].rstrip("/") for v in vs.values()}
    for d in sorted((ROOT / "episodes").glob("*/")):
        rel = str(d.relative_to(ROOT))
        if rel not in known: print(f"NOT IN LOG: {rel} (package: {'; '.join(package(rel)) or 'complete'}). Find its final MP4, then use add.")


def fetch(u):
    r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(r, timeout=25) as h: return h.read().decode("utf-8", "replace")


def cmd_check(_):
    _, vs = load(); L = list(vs.values()); issues = 0
    def flag(m):
        nonlocal issues; issues += 1; print("ISSUE: " + m)
    for i, v in enumerate(L):
        for w in L[i+1:]:
            if v["fields"]["File fingerprint (SHA-256)"] == w["fields"]["File fingerprint (SHA-256)"]: flag(f"{v['id']} and {w['id']} are the same file")
            elif same_look(v["fields"].get("Visual fingerprint"), w["fields"].get("Visual fingerprint")): flag(f"{v['id']} and {w['id']} look like the same video")
    seen = {}
    for v in L:
        for p in PLATFORMS:
            c = v["p"][p]
            if c[1] == "PUBLISHED" and c[3] == "-" and c[4] == "-": flag(f"{v['id']} {p} says PUBLISHED without a URL or ID")
            if c[1] == "NEEDS_VERIFICATION": flag(f"{v['id']} {p} needs verification: {c[6]}")
            for x in (c[3], c[4]):
                if x != "-":
                    if (p, x) in seen and seen[p, x] != v["id"]: flag(f"{p} post {x} is listed for {seen[p, x]} and {v['id']}")
                    seen[p, x] = v["id"]
    n = lambda p: sum(v["p"][p][1] == "PUBLISHED" for v in L)
    try:
        e = re.findall(r"<yt:videoId>(.*?)</yt:videoId>.*?<title>(.*?)</title>", fetch(YT_FEED), re.S)
        print(f"YouTube public feed: {len(e)} video(s) (it shows at most the latest 15); log: {n(YT)} published")
        known = {v["p"][YT][3] for v in L} | {v["fields"].get(YTF[0], "") for v in L}
        for i, t in e:
            if not any(i in k for k in known): flag(f"YouTube has '{t}' (https://www.youtube.com/watch?v={i}) that is not in the log")
        if len(e) < min(n(YT), 15): flag("YouTube shows fewer videos than the log")
    except Exception as x: print(f"YouTube public feed: UNKNOWN ({x})")
    try:
        m = re.search(r'"videoCount":"?(\d+)', fetch(f"https://www.tiktok.com/@{HANDLE}"))
        if not m: print("TikTok public profile: UNKNOWN (no count on the page)")
        else:
            print(f"TikTok public profile: {m[1]} video(s); log: {n('TikTok')} published")
            if int(m[1]) != n("TikTok"): flag("TikTok's video count and the log disagree")
    except Exception as x: print(f"TikTok public profile: UNKNOWN ({x})")
    print("Instagram: UNKNOWN (cannot be read from here without a connection)")
    print("Private, draft and scheduled posts are not visible to these checks. Check Buffer's history too when it is connected.")
    print(f"{issues} issue(s) found.")


def cmd_add(a):
    text, vs = load(); f = ROOT / a.file; ep = a.episode.rstrip("/")
    if not f.is_file(): die(f"{a.file} does not exist.")
    if not (ROOT / ep).is_dir(): die(f"{ep} does not exist.")
    bad, i = problems(f)
    if bad: die("not a finished video: " + "; ".join(bad))
    h, l = sha(f), look(f, i["dur"])
    for v in vs.values():
        if v["fields"]["File fingerprint (SHA-256)"] == h: die(f"already in the log as {v['id']}.")
        if same_look(v["fields"].get("Visual fingerprint"), l): die(f"looks like the same video as {v['id']}. Ask the director.")
        if v["fields"]["Episode folder"].rstrip("/") == ep: die(f"{ep} is already {v['id']}.")
    vid = f"PDR-{max([int(k[4:]) for k in vs] or [0]) + 1:03d}"
    s = [f"## {vid}: {cell(a.title)}", "", "| Field | Value |", "|---|---|", row("Song", a.song or "None"), row("Episode folder", f"`{ep}`"), row("File", f"`{a.file}`"),
         row("Created", a.created or datetime.date.today()), row("Duration", f"{i['dur']:.1f} seconds"), row("File fingerprint (SHA-256)", f"`{h}`"), row("Visual fingerprint", f"`{l or '-'}`"),
         row(YTF[0], ""), row(YTF[1], ""), row(YTF[2], ""), row(YTF[3], ""), row(YTF[4], shorts_eligible(i) + ". Not verified: not on YouTube yet"),
         "", PHEAD, "|---|---|---|---|---|---|---|"] + [row(p, "NOT_PUBLISHED", "", "", "", "", "") for p in PLATFORMS]
    text = text.replace("\n" + HIST, "\n" + "\n".join(s) + "\n\n" + HIST, 1)
    save(text.rstrip("\n") + "\n" + row(now(), vid, "All", "Added to the log", "") + "\n"); print(f"Added {vid}: {a.title}")


def cmd_set(a):
    text, vs = load(); p = platform(a.platform)
    if a.video not in vs: die(f"{a.video} is not in the log.")
    if a.status not in STATUSES: die("status must be one of " + ", ".join(STATUSES))
    c = vs[a.video]["p"][p]; old = c[1]; new = list(c)
    url, pid = a.url or (c[3] if c[3] != "-" else ""), a.id or (c[4] if c[4] != "-" else "")
    if a.url and not a.url.startswith("https://"): die("the post URL must start with https://")
    if a.status == "PUBLISHED" and not (a.verified and (url or pid or a.youtube_id)): die("PUBLISHED needs --verified and a post URL or ID confirmed by the platform.")
    if a.status == "SCHEDULED" and not (pid and a.at): die("SCHEDULED needs the post ID and --at.")
    yt = {}
    if p == YT and a.visibility: yt[YTF[3]] = a.visibility
    if p == YT and a.status == "PUBLISHED":
        if not (a.youtube_id and a.visibility): die("a Short needs --youtube-id and --visibility.")
        res, why = shorts_check(a.youtube_id)
        if res != "SHORT": die(f"{res}: {why}. Do not call it a published Short. Use NEEDS_VERIFICATION and tell the director.")
        url = url or f"https://www.youtube.com/shorts/{a.youtube_id}"
        yt.update({YTF[0]: a.youtube_id, YTF[1]: url, YTF[2]: a.at or now(), YTF[4]: f"VERIFIED as a Short on {now()}"})
    if a.status in ("FAILED", "NEEDS_VERIFICATION") and not a.note: die(f"{a.status} needs --note with the reason.")
    if old == "PUBLISHED" and (a.status != "PUBLISHED" or (a.url and a.url != c[3] != "-") or (a.id and a.id != c[4] != "-")) and not (a.correction and a.note):
        die("this is already PUBLISHED. Changing it needs the director's word, then --correction and --note.")
    if old == "SCHEDULED" and a.status in ("NOT_PUBLISHED", "PENDING_APPROVAL") and not (a.correction and a.note): die("this is SCHEDULED. Confirm it was cancelled, then use --correction and --note.")
    new[1:] = [a.status, a.at or (now() if a.status == "PUBLISHED" and c[2] == "-" else c[2]), url, pid, now() if a.verified else c[5], a.note or ("" if a.status != old else c[6])]
    head, tail = text.split(f"## {a.video}: ", 1); body, rest = tail.split("\n## ", 1)
    lines = [row(*new) if l.startswith("|") and cells(l)[0] == p else l for l in body.split("\n")]
    lines = [row(cells(l)[0], yt[cells(l)[0]]) if l.startswith("|") and cells(l)[0] in yt else l for l in lines]
    text = head + f"## {a.video}: " + "\n".join(lines) + "\n## " + rest
    save(text.rstrip("\n") + "\n" + row(now(), a.video, p, f"{old} -> {a.status}", " ".join(x for x in (a.url, a.id, a.note) if x)) + "\n")
    print(f"{a.video} {p}: {old} -> {a.status}")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest="c", required=True)
sp.add_parser("status").set_defaults(f=cmd_status); sp.add_parser("check").set_defaults(f=cmd_check)
q = sp.add_parser("scan"); q.add_argument("platform", nargs="?"); q.set_defaults(f=cmd_scan)
q = sp.add_parser("add"); [q.add_argument("--" + x, required=x in ("episode", "file", "title")) for x in ("episode", "file", "title", "song", "created")]; q.set_defaults(f=cmd_add)
q = sp.add_parser("set"); [q.add_argument(x) for x in ("video", "platform", "status")]; [q.add_argument("--" + x) for x in ("url", "id", "at", "note", "youtube-id")]
q.add_argument("--visibility", choices=["public", "unlisted", "private"])
[q.add_argument("--" + x, action="store_true") for x in ("verified", "correction")]; q.set_defaults(f=cmd_set)
q = sp.add_parser("shorts"); q.add_argument("youtube_id"); q.set_defaults(f=cmd_shorts)
if __name__ == "__main__":
    a = ap.parse_args(); a.f(a)
