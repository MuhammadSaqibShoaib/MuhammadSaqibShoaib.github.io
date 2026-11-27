"""Build the static site from tools/site_data.py.

Usage:  python tools/build.py
Writes index.html and work/<slug>.html in the repo root.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_data import EDUCATION, EXPERIENCE, FILTERS, LOGOS, PROFILE, PROJECTS, SKILLS, STATS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
e = html.escape
P = PROFILE


def head(title, desc, prefix, image):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}" />
<meta property="og:title" content="{e(title)}" />
<meta property="og:description" content="{e(desc)}" />
<meta property="og:image" content="{P['site_url']}{image}" />
<meta property="og:type" content="website" />
<meta name="theme-color" content="#0b0d12" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{prefix}assets/css/site.css" />
</head>
"""


def nav(prefix):
    return f"""<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="{prefix}index.html">Muhammad Saqib</a>
    <nav class="nav-links" aria-label="Main">
      <a href="{prefix}index.html#work">Work</a>
      <a href="{prefix}index.html#experience">Experience</a>
      <a href="{prefix}index.html#contact">Contact</a>
      <a class="btn btn-sm" href="{prefix}{P['resume']}" target="_blank" rel="noopener">Resume</a>
    </nav>
  </div>
</header>
"""


def contact_buttons(prefix, primary=True):
    cls = "btn btn-primary" if primary else "btn"
    return f"""<div class="actions">
  <a class="{cls}" href="mailto:{P['email']}">Email me</a>
  <a class="btn" href="https://wa.me/{P['whatsapp']}" target="_blank" rel="noopener">WhatsApp</a>
  <a class="btn" href="{P['linkedin']}" target="_blank" rel="noopener">LinkedIn</a>
  <a class="btn" href="{prefix}{P['resume']}" target="_blank" rel="noopener">Resume (PDF)</a>
</div>"""


def footer(prefix):
    return f"""<footer class="footer">
  <div class="wrap footer-inner">
    <span>© 2026 {e(P['name'])}</span>
    <span><a href="mailto:{P['email']}">{e(P['email'])}</a> · <a href="{P['github']}" target="_blank" rel="noopener">GitHub</a> · <a href="{P['linkedin']}" target="_blank" rel="noopener">LinkedIn</a></span>
  </div>
</footer>
<script src="{prefix}assets/js/site.js" defer></script>
</body>
</html>
"""


def img(slug, name, prefix, alt, small=False, eager=False):
    s = "-sm" if small else ""
    loading = "eager" if eager else "lazy"
    return (f'<img src="{prefix}assets/img/{slug}/{name}{s}.webp" alt="{e(alt)}" width="{640 if small else 1280}" '
            f'height="{480 if small else 960}" loading="{loading}" decoding="async" />')


def card(p):
    badge = '<span class="badge">Solo</span>' if p.get("solo") else ""
    play = '<span class="play" aria-hidden="true"></span>' if p.get("video") else ""
    return f"""<a class="card" href="work/{p['slug']}.html" data-tags="{' '.join(p['tags'])}">
  <div class="card-media">{img(p['slug'], 'cover', '', p['title'] + ' cover', small=True)}{play}{badge}</div>
  <div class="card-body">
    <h3>{e(p['title'])}</h3>
    <p>{e(p['tagline'])}</p>
    <span class="meta">{e(p['platforms'])}</span>
  </div>
</a>"""


def build_index():
    featured = PROJECTS[0]
    side = PROJECTS[1:3]
    stats = "".join(f'<div class="stat"><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in STATS)
    filters = "".join(
        f'<button class="chip{" is-active" if k == "all" else ""}" data-filter="{k}" type="button">{e(v)}</button>'
        for k, v in FILTERS)
    cards = "\n".join(card(p) for p in PROJECTS)
    exp = "".join(
        f'<li><span class="when">{e(w)}</span><div><strong>{e(t)}</strong><span class="org">{e(o)}</span>'
        + (f'<p>{e(d)}</p>' if d else "") + "</div></li>" for w, t, o, d in EXPERIENCE)
    w, deg, school = EDUCATION
    skills = "".join(f'<div class="skill"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in SKILLS)
    logos = "".join(f'<img src="{n}.svg" alt="{n.replace("-", " ")}" loading="lazy" />' for n in LOGOS)

    side_html = "".join(
        f'<a class="reel-side" href="work/{p["slug"]}.html">{img(p["slug"], "cover", "", p["title"], small=True, eager=True)}'
        f'<span>{e(p["title"])}</span></a>' for p in side)

    page = head(f"{P['name']} | {P['title']}",
                "Unity game developer with 4+ years and 10+ shipped mobile, multiplayer and casual games. Case studies with gameplay videos.",
                "", "assets/img/golden-mend/cover.webp")
    page += '<body>\n' + nav("")
    page += f"""<main>
<section class="hero wrap">
  <div class="hero-text">
    <p class="eyebrow">{e(P['location'])}</p>
    <h1>{e(P['name'])}</h1>
    <p class="role">{e(P['title'])}</p>
    <p class="sub">{e(P['subtitle'])}</p>
    <p class="lead">{e(P['intro'])}</p>
    {contact_buttons('')}
  </div>
  <div class="reel">
    <a class="reel-main" href="work/{featured['slug']}.html">
      {img(featured['slug'], 'cover', '', featured['title'], eager=True)}
      <span class="play play-lg" aria-hidden="true"></span>
      <span class="reel-label"><strong>{e(featured['title'])}</strong> {e(featured['tagline'])}</span>
    </a>
    <div class="reel-row">{side_html}</div>
  </div>
</section>

<section class="wrap stats">{stats}</section>

<section id="work" class="wrap section">
  <div class="section-head">
    <h2>Case studies</h2>
    <p>Each one shows what I built, how, and the results. Most include a gameplay video.</p>
  </div>
  <div class="filters" role="group" aria-label="Filter projects">{filters}</div>
  <div class="grid">
{cards}
  </div>
</section>

<section class="wrap section logos-section" aria-label="Tools I use">
  <div class="logos">{logos}</div>
</section>

<section id="skills" class="wrap section">
  <div class="section-head"><h2>What I work with</h2></div>
  <div class="skills">{skills}</div>
</section>

<section id="experience" class="wrap section">
  <div class="section-head"><h2>Experience</h2></div>
  <ol class="timeline">{exp}</ol>
  <p class="edu"><span class="when">{e(w)}</span> <strong>{e(deg)}</strong> · {e(school)}</p>
</section>

<section id="contact" class="wrap section contact">
  <h2>Let's build your game</h2>
  <p>Open to Unity and game developer roles, on-site in Lahore or remote. The fastest way to reach me is email or WhatsApp.</p>
  {contact_buttons('')}
  <p class="contact-line"><a href="mailto:{P['email']}">{e(P['email'])}</a> · {e(P['phone_display'])}</p>
</section>
</main>
"""
    page += footer("")
    (ROOT / "index.html").write_text(page, encoding="utf-8")


def video_block(v, title):
    if not v:
        return ""
    if v["type"] == "youtube":
        start = f"?start={v['start']}" if v.get("start") else ""
        src = f"https://www.youtube-nocookie.com/embed/{v['id']}{start}"
    else:
        src = f"https://drive.google.com/file/d/{v['id']}/preview"
    return (f'<div class="video"><iframe src="{src}" title="{e(title)} gameplay video" loading="lazy" '
            f'allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>')


def video_url(v):
    if not v:
        return None
    if v["type"] == "youtube":
        return f"https://www.youtube.com/watch?v={v['id']}" + (f"&t={v['start']}" if v.get("start") else "")
    return f"https://drive.google.com/file/d/{v['id']}/view"


def build_project(i, p):
    pre = "../"
    prev_p = PROJECTS[i - 1]
    next_p = PROJECTS[(i + 1) % len(PROJECTS)]
    hl = "".join(f'<div class="stat"><strong>{e(a)}</strong><span>{e(b)}</span></div>' for a, b in p["highlights"])
    built = "".join(f"<li>{e(b)}</li>" for b in p["built"])
    stack = "".join(f'<span class="tag">{e(s)}</span>' for s in p["stack"])
    links = []
    vu = video_url(p.get("video"))
    if vu:
        links.append(f'<a class="btn" href="{vu}" target="_blank" rel="noopener">Open video</a>')
    for label, url in p["links"]:
        links.append(f'<a class="btn" href="{url}" target="_blank" rel="noopener">{e(label)}</a>')
    if p.get("pdf"):
        links.append(f'<a class="btn" href="{pre}assets/docs/{p["pdf"][0]}" target="_blank" rel="noopener">{e(p["pdf"][1])}</a>')
    gallery = "".join(
        f'<a class="shot" href="{pre}assets/img/{p["slug"]}/{n}.webp" data-lightbox>{img(p["slug"], n, pre, p["title"] + " – " + n.replace("-", " "), small=True)}</a>'
        for n in p["images"][1:])
    hero_media = video_block(p.get("video"), p["title"]) or (
        f'<div class="hero-shot">{img(p["slug"], "cover", pre, p["title"] + " cover", eager=True)}</div>')
    solo = '<span class="badge badge-inline">Solo project</span>' if p.get("solo") else ""

    page = head(f"{p['title']} | {P['name']}", f"{p['title']}: {p['tagline']}. {p['overview'][:120]}",
                pre, f"assets/img/{p['slug']}/cover.webp")
    page += '<body>\n' + nav(pre)
    page += f"""<main class="wrap case">
  <a class="back" href="{pre}index.html#work">← All case studies</a>
  <header class="case-head">
    <h1>{e(p['title'])} {solo}</h1>
    <p class="lead">{e(p['tagline'])}</p>
    <dl class="facts">
      <div><dt>Role</dt><dd>{e(p['role'])}</dd></div>
      <div><dt>Platforms</dt><dd>{e(p['platforms'])}</dd></div>
    </dl>
  </header>
  {hero_media}
  {f'<div class="actions">{"".join(links)}</div>' if links else ''}
  {f'<section class="stats stats-case">{hl}</section>' if hl else ''}
  <div class="case-grid">
    <section><h2>Overview</h2><p>{e(p['overview'])}</p></section>
    <section><h2>What I built</h2><ul class="ticks">{built}</ul></section>
  </div>
  <section><h2>Tech</h2><div class="tags">{stack}</div></section>
  {f'<section><h2>Screens</h2><div class="gallery">{gallery}</div></section>' if gallery else ''}
  <nav class="pager" aria-label="More projects">
    <a href="{prev_p['slug']}.html">← {e(prev_p['title'])}</a>
    <a href="{next_p['slug']}.html">{e(next_p['title'])} →</a>
  </nav>
</main>
<div class="lightbox" hidden><button class="lightbox-close" type="button" aria-label="Close">×</button><img alt="" /></div>
"""
    page += footer(pre)
    (ROOT / "work").mkdir(exist_ok=True)
    (ROOT / "work" / f"{p['slug']}.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_index()
    for i, p in enumerate(PROJECTS):
        build_project(i, p)
    print(f"built index.html and {len(PROJECTS)} case studies")
