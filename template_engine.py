import jinja2
from typing import Dict, Any

# ─────────────────────────────────────────────────────────────────────────────
# THEME 1 – MODERN TECH  (dark, cyan/amber accents)
# ─────────────────────────────────────────────────────────────────────────────
MODERN_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ name }} – Portfolio</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    :root {
      --bg: #0b0f19; --card: #141a2e; --border: rgba(255,255,255,0.08);
      --cyan: #06b6d4; --amber: #f59e0b; --indigo: #6366f1;
      --text: #f8fafc; --muted: #94a3b8;
    }
    * { margin:0; padding:0; box-sizing:border-box; }
    body { background:var(--bg); color:var(--text); font-family:'Inter',sans-serif; line-height:1.6; padding-bottom:60px; }
    .wrap { max-width:1080px; margin:0 auto; padding:0 24px; }
    header { padding:80px 0 40px; text-align:center; }
    .avatar { width:110px; height:110px; border-radius:50%; background:linear-gradient(135deg,var(--amber),var(--cyan)); margin:0 auto 24px; display:flex; align-items:center; justify-content:center; font-size:2.8rem; font-weight:800; color:#0b0f19; box-shadow:0 0 35px rgba(245,158,11,.3); }
    h1 { font-size:2.8rem; font-weight:800; letter-spacing:-.5px; margin-bottom:8px; }
    .headline { font-size:1.2rem; color:var(--cyan); font-weight:500; margin-bottom:14px; }
    .summary { max-width:740px; margin:0 auto 24px; color:var(--muted); font-size:1rem; }
    .contact-bar { display:flex; flex-wrap:wrap; justify-content:center; gap:12px; margin-top:18px; }
    .contact-item { background:var(--card); border:1px solid var(--border); padding:7px 16px; border-radius:30px; color:var(--text); text-decoration:none; font-size:.88rem; transition:all .25s; display:inline-flex; align-items:center; gap:8px; }
    .contact-item:hover { border-color:var(--amber); transform:translateY(-2px); color:var(--amber); }
    section { margin-top:60px; }
    .sec-title { font-size:1.4rem; font-weight:700; margin-bottom:22px; display:flex; align-items:center; gap:12px; }
    .sec-title i { color:var(--amber); }
    .sec-title::after { content:''; flex:1; height:1px; background:var(--border); }
    .skills-flex { display:flex; flex-wrap:wrap; gap:10px; }
    .skill-badge { background:rgba(6,182,212,.1); border:1px solid rgba(6,182,212,.25); color:var(--cyan); padding:7px 16px; border-radius:8px; font-weight:500; font-size:.88rem; }
    .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:22px; }
    .card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:22px; transition:all .3s; }
    .card:hover { border-color:rgba(245,158,11,.4); transform:translateY(-4px); box-shadow:0 12px 30px rgba(0,0,0,.4); }
    .card-title { font-size:1.1rem; font-weight:700; margin-bottom:4px; }
    .card-sub { font-size:.92rem; color:var(--amber); font-weight:500; margin-bottom:6px; }
    .card-meta { font-size:.82rem; color:var(--muted); margin-bottom:14px; }
    .card-list { list-style:none; }
    .card-list li { margin-bottom:6px; color:var(--muted); font-size:.9rem; padding-left:16px; position:relative; }
    .card-list li::before { content:'▹'; position:absolute; left:0; color:var(--cyan); }
    .ach-list { display:grid; gap:10px; }
    .ach-item { background:var(--card); border:1px solid var(--border); padding:14px 18px; border-radius:10px; display:flex; align-items:center; gap:14px; }
    .ach-item i { color:var(--amber); }
    footer { text-align:center; margin-top:80px; padding-top:24px; border-top:1px solid var(--border); color:var(--muted); font-size:.82rem; }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="avatar">{{ name[0].upper() if name else 'P' }}</div>
      <h1>{{ name }}</h1>
      {% if headline %}<div class="headline">{{ headline }}</div>{% endif %}
      {% if summary %}<p class="summary">{{ summary }}</p>{% endif %}
      <div class="contact-bar">
        {% if contact.email %}<a href="mailto:{{ contact.email }}" class="contact-item"><i class="fas fa-envelope"></i> {{ contact.email }}</a>{% endif %}
        {% if contact.phone %}<span class="contact-item"><i class="fas fa-phone"></i> {{ contact.phone }}</span>{% endif %}
        {% if contact.location %}<span class="contact-item"><i class="fas fa-map-marker-alt"></i> {{ contact.location }}</span>{% endif %}
        {% if contact.github %}<a href="{{ contact.github }}" target="_blank" class="contact-item"><i class="fab fa-github"></i> GitHub</a>{% endif %}
        {% if contact.linkedin %}<a href="{{ contact.linkedin }}" target="_blank" class="contact-item"><i class="fab fa-linkedin"></i> LinkedIn</a>{% endif %}
        {% if contact.website %}<a href="{{ contact.website }}" target="_blank" class="contact-item"><i class="fas fa-globe"></i> Website</a>{% endif %}
      </div>
    </header>

    {% if skills and skills|length > 0 %}
    <section>
      <h2 class="sec-title"><i class="fas fa-code"></i> Skills &amp; Expertise</h2>
      <div class="skills-flex">{% for s in skills %}<span class="skill-badge">{{ s }}</span>{% endfor %}</div>
    </section>
    {% endif %}

    {% if experience and experience|length > 0 %}
    <section>
      <h2 class="sec-title"><i class="fas fa-briefcase"></i> Work Experience</h2>
      <div class="grid">
        {% for exp in experience %}
        <div class="card">
          <div class="card-title">{{ exp.role }}</div>
          <div class="card-sub">{{ exp.company }}</div>
          {% if exp.period %}<div class="card-meta"><i class="far fa-calendar-alt"></i> {{ exp.period }}</div>{% endif %}
          {% if exp.responsibilities and exp.responsibilities|length > 0 %}
          <ul class="card-list">{% for r in exp.responsibilities %}<li>{{ r }}</li>{% endfor %}</ul>
          {% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if projects and projects|length > 0 %}
    <section>
      <h2 class="sec-title"><i class="fas fa-rocket"></i> Key Projects</h2>
      <div class="grid">
        {% for p in projects %}
        <div class="card">
          <div class="card-title">{{ p.title }}</div>
          {% if p.tech_stack %}<div class="card-sub">{{ p.tech_stack }}</div>{% endif %}
          <p style="color:var(--muted);font-size:.9rem;margin-bottom:10px;">{{ p.description }}</p>
          {% if p.link %}<a href="{{ p.link }}" target="_blank" style="color:var(--cyan);font-size:.85rem;text-decoration:none;"><i class="fas fa-external-link-alt"></i> View Project</a>{% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if education and education|length > 0 %}
    <section>
      <h2 class="sec-title"><i class="fas fa-graduation-cap"></i> Education</h2>
      <div class="grid">
        {% for e in education %}
        <div class="card">
          <div class="card-title">{{ e.degree }}</div>
          <div class="card-sub">{{ e.institution }}</div>
          {% if e.period %}<div class="card-meta">{{ e.period }}</div>{% endif %}
          {% if e.details %}<p style="color:var(--muted);font-size:.88rem;">{{ e.details }}</p>{% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if achievements and achievements|length > 0 %}
    <section>
      <h2 class="sec-title"><i class="fas fa-trophy"></i> Achievements &amp; Certifications</h2>
      <div class="ach-list">
        {% for a in achievements %}
        <div class="ach-item"><i class="fas fa-certificate"></i><span>{{ a }}</span></div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    <footer><p>Generated by GetUHired &bull; Powered by Python &amp; Gemini API</p></footer>
  </div>
</body>
</html>"""


# ─────────────────────────────────────────────────────────────────────────────
# THEME 2 – EXECUTIVE MINIMAL  (light parchment, charcoal/gold)
# ─────────────────────────────────────────────────────────────────────────────
EXECUTIVE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ name }} – CV</title>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Source+Sans+3:wght@300;400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    :root { --bg:#f8f5f0; --card:#ffffff; --gold:#b8922a; --dark:#1c1c1c; --mid:#4a4a4a; --light:#8a8a8a; --border:#e0d9ce; }
    * { margin:0; padding:0; box-sizing:border-box; }
    body { background:var(--bg); color:var(--dark); font-family:'Source Sans 3',sans-serif; line-height:1.7; }
    .wrap { max-width:900px; margin:0 auto; padding:0 32px 60px; }
    header { padding:60px 0 40px; border-bottom:3px solid var(--gold); margin-bottom:40px; display:grid; grid-template-columns:1fr auto; gap:40px; align-items:end; }
    h1 { font-family:'Playfair Display',serif; font-size:3rem; color:var(--dark); line-height:1.1; }
    .headline { font-size:1.1rem; color:var(--gold); font-weight:600; margin-top:6px; letter-spacing:.5px; text-transform:uppercase; }
    .summary { max-width:640px; margin-top:14px; color:var(--mid); font-size:.98rem; }
    .contact-block { text-align:right; font-size:.88rem; color:var(--mid); line-height:2; }
    .contact-block a { color:var(--gold); text-decoration:none; }
    section { margin-bottom:40px; }
    .sec-title { font-family:'Playfair Display',serif; font-size:1.3rem; color:var(--dark); border-bottom:1px solid var(--border); padding-bottom:8px; margin-bottom:20px; letter-spacing:.5px; }
    .skill-tags { display:flex; flex-wrap:wrap; gap:8px; }
    .skill-tag { border:1px solid var(--gold); color:var(--gold); padding:4px 14px; border-radius:4px; font-size:.85rem; font-weight:600; }
    .entry { margin-bottom:24px; }
    .entry-header { display:flex; justify-content:space-between; align-items:baseline; flex-wrap:wrap; gap:8px; }
    .entry-title { font-weight:600; font-size:1.05rem; color:var(--dark); }
    .entry-org { color:var(--gold); font-weight:600; font-size:.95rem; }
    .entry-period { font-size:.85rem; color:var(--light); }
    .entry-list { list-style:none; margin-top:8px; }
    .entry-list li { color:var(--mid); font-size:.92rem; padding:3px 0 3px 16px; position:relative; }
    .entry-list li::before { content:'–'; position:absolute; left:0; color:var(--gold); }
    .ach-list { list-style:none; }
    .ach-list li { padding:6px 0 6px 20px; position:relative; color:var(--mid); font-size:.92rem; }
    .ach-list li::before { content:'★'; position:absolute; left:0; color:var(--gold); font-size:.75rem; top:9px; }
    footer { border-top:1px solid var(--border); padding-top:20px; text-align:center; color:var(--light); font-size:.8rem; margin-top:40px; }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>{{ name }}</h1>
        {% if headline %}<div class="headline">{{ headline }}</div>{% endif %}
        {% if summary %}<p class="summary">{{ summary }}</p>{% endif %}
      </div>
      <div class="contact-block">
        {% if contact.email %}<div><a href="mailto:{{ contact.email }}">{{ contact.email }}</a></div>{% endif %}
        {% if contact.phone %}<div>{{ contact.phone }}</div>{% endif %}
        {% if contact.location %}<div>{{ contact.location }}</div>{% endif %}
        {% if contact.linkedin %}<div><a href="{{ contact.linkedin }}" target="_blank">LinkedIn</a></div>{% endif %}
        {% if contact.github %}<div><a href="{{ contact.github }}" target="_blank">GitHub</a></div>{% endif %}
      </div>
    </header>

    {% if skills and skills|length > 0 %}
    <section>
      <h2 class="sec-title">Core Competencies</h2>
      <div class="skill-tags">{% for s in skills %}<span class="skill-tag">{{ s }}</span>{% endfor %}</div>
    </section>
    {% endif %}

    {% if experience and experience|length > 0 %}
    <section>
      <h2 class="sec-title">Professional Experience</h2>
      {% for exp in experience %}
      <div class="entry">
        <div class="entry-header">
          <div><span class="entry-title">{{ exp.role }}</span> &nbsp;·&nbsp; <span class="entry-org">{{ exp.company }}</span></div>
          {% if exp.period %}<span class="entry-period">{{ exp.period }}</span>{% endif %}
        </div>
        {% if exp.responsibilities and exp.responsibilities|length > 0 %}
        <ul class="entry-list">{% for r in exp.responsibilities %}<li>{{ r }}</li>{% endfor %}</ul>
        {% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if projects and projects|length > 0 %}
    <section>
      <h2 class="sec-title">Selected Projects</h2>
      {% for p in projects %}
      <div class="entry">
        <div class="entry-header">
          <div><span class="entry-title">{{ p.title }}</span>{% if p.tech_stack %} &nbsp;·&nbsp; <span class="entry-org">{{ p.tech_stack }}</span>{% endif %}</div>
          {% if p.link %}<a href="{{ p.link }}" target="_blank" style="font-size:.85rem;color:var(--gold);text-decoration:none;">View →</a>{% endif %}
        </div>
        {% if p.description %}<p style="color:var(--mid);font-size:.92rem;margin-top:6px;">{{ p.description }}</p>{% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if education and education|length > 0 %}
    <section>
      <h2 class="sec-title">Education</h2>
      {% for e in education %}
      <div class="entry">
        <div class="entry-header">
          <div><span class="entry-title">{{ e.degree }}</span> &nbsp;·&nbsp; <span class="entry-org">{{ e.institution }}</span></div>
          {% if e.period %}<span class="entry-period">{{ e.period }}</span>{% endif %}
        </div>
        {% if e.details %}<p style="color:var(--mid);font-size:.9rem;margin-top:4px;">{{ e.details }}</p>{% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if achievements and achievements|length > 0 %}
    <section>
      <h2 class="sec-title">Achievements &amp; Certifications</h2>
      <ul class="ach-list">{% for a in achievements %}<li>{{ a }}</li>{% endfor %}</ul>
    </section>
    {% endif %}

    <footer><p>Curriculum Vitae &bull; Generated by GetUHired</p></footer>
  </div>
</body>
</html>"""


# ─────────────────────────────────────────────────────────────────────────────
# THEME 3 – CREATIVE GLASS  (vivid gradient bg, glassmorphic cards)
# ─────────────────────────────────────────────────────────────────────────────
CREATIVE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ name }} – Creative Portfolio</title>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    :root { --v1:#7c3aed; --v2:#ec4899; --v3:#06b6d4; --text:#f1f5f9; --muted:#cbd5e1; --glass:rgba(255,255,255,0.07); --border:rgba(255,255,255,0.12); }
    * { margin:0; padding:0; box-sizing:border-box; }
    body { background:linear-gradient(135deg,#0f0c29,#302b63,#24243e); min-height:100vh; color:var(--text); font-family:'Outfit',sans-serif; line-height:1.65; padding-bottom:80px; }
    .wrap { max-width:1060px; margin:0 auto; padding:0 24px; }
    header { padding:80px 0 50px; text-align:center; }
    .avatar-ring { width:120px; height:120px; border-radius:50%; background:linear-gradient(135deg,var(--v1),var(--v2),var(--v3)); margin:0 auto 28px; display:flex; align-items:center; justify-content:center; font-size:3rem; font-weight:800; color:#fff; box-shadow:0 0 60px rgba(124,58,237,.5); }
    h1 { font-size:3rem; font-weight:800; background:linear-gradient(90deg,#a78bfa,#f472b6,#38bdf8); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; margin-bottom:10px; }
    .headline { font-size:1.15rem; color:#a78bfa; font-weight:500; margin-bottom:14px; }
    .summary { max-width:720px; margin:0 auto 24px; color:var(--muted); font-size:.98rem; }
    .contact-bar { display:flex; flex-wrap:wrap; justify-content:center; gap:12px; }
    .contact-item { background:var(--glass); border:1px solid var(--border); backdrop-filter:blur(12px); padding:8px 18px; border-radius:30px; color:var(--text); text-decoration:none; font-size:.86rem; transition:all .25s; display:inline-flex; align-items:center; gap:8px; }
    .contact-item:hover { background:rgba(124,58,237,.25); border-color:var(--v1); transform:translateY(-2px); }
    section { margin-top:60px; }
    .sec-title { font-size:1.4rem; font-weight:700; margin-bottom:24px; display:flex; align-items:center; gap:12px; }
    .sec-title span { background:linear-gradient(90deg,#a78bfa,#f472b6); -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }
    .sec-title::after { content:''; flex:1; height:1px; background:var(--border); }
    .skills-wrap { display:flex; flex-wrap:wrap; gap:10px; }
    .skill-pill { background:linear-gradient(135deg,rgba(124,58,237,.2),rgba(236,72,153,.2)); border:1px solid rgba(167,139,250,.3); color:#c4b5fd; padding:7px 18px; border-radius:30px; font-size:.88rem; font-weight:500; }
    .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:20px; }
    .glass-card { background:var(--glass); border:1px solid var(--border); backdrop-filter:blur(16px); border-radius:20px; padding:24px; transition:all .3s; }
    .glass-card:hover { background:rgba(255,255,255,.1); transform:translateY(-4px); box-shadow:0 16px 40px rgba(0,0,0,.4); }
    .card-title { font-size:1.05rem; font-weight:700; margin-bottom:4px; color:#e2e8f0; }
    .card-sub { font-size:.9rem; color:#a78bfa; font-weight:500; margin-bottom:6px; }
    .card-meta { font-size:.8rem; color:var(--muted); margin-bottom:14px; }
    .card-list { list-style:none; }
    .card-list li { color:var(--muted); font-size:.88rem; padding:3px 0 3px 18px; position:relative; }
    .card-list li::before { content:'◆'; position:absolute; left:0; color:#f472b6; font-size:.55rem; top:7px; }
    .ach-grid { display:grid; gap:10px; }
    .ach-pill { background:var(--glass); border:1px solid var(--border); backdrop-filter:blur(10px); padding:12px 18px; border-radius:12px; display:flex; align-items:center; gap:14px; }
    .ach-pill i { color:#fbbf24; }
    footer { text-align:center; margin-top:80px; padding-top:24px; border-top:1px solid var(--border); color:var(--muted); font-size:.8rem; }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="avatar-ring">{{ name[0].upper() if name else 'P' }}</div>
      <h1>{{ name }}</h1>
      {% if headline %}<div class="headline">{{ headline }}</div>{% endif %}
      {% if summary %}<p class="summary">{{ summary }}</p>{% endif %}
      <div class="contact-bar">
        {% if contact.email %}<a href="mailto:{{ contact.email }}" class="contact-item"><i class="fas fa-envelope"></i> {{ contact.email }}</a>{% endif %}
        {% if contact.phone %}<span class="contact-item"><i class="fas fa-phone"></i> {{ contact.phone }}</span>{% endif %}
        {% if contact.location %}<span class="contact-item"><i class="fas fa-map-marker-alt"></i> {{ contact.location }}</span>{% endif %}
        {% if contact.github %}<a href="{{ contact.github }}" target="_blank" class="contact-item"><i class="fab fa-github"></i> GitHub</a>{% endif %}
        {% if contact.linkedin %}<a href="{{ contact.linkedin }}" target="_blank" class="contact-item"><i class="fab fa-linkedin"></i> LinkedIn</a>{% endif %}
        {% if contact.website %}<a href="{{ contact.website }}" target="_blank" class="contact-item"><i class="fas fa-globe"></i> Website</a>{% endif %}
      </div>
    </header>

    {% if skills and skills|length > 0 %}
    <section>
      <h2 class="sec-title"><span>Skills &amp; Technologies</span></h2>
      <div class="skills-wrap">{% for s in skills %}<span class="skill-pill">{{ s }}</span>{% endfor %}</div>
    </section>
    {% endif %}

    {% if experience and experience|length > 0 %}
    <section>
      <h2 class="sec-title"><span>Work Experience</span></h2>
      <div class="grid">
        {% for exp in experience %}
        <div class="glass-card">
          <div class="card-title">{{ exp.role }}</div>
          <div class="card-sub">{{ exp.company }}</div>
          {% if exp.period %}<div class="card-meta">{{ exp.period }}</div>{% endif %}
          {% if exp.responsibilities and exp.responsibilities|length > 0 %}
          <ul class="card-list">{% for r in exp.responsibilities %}<li>{{ r }}</li>{% endfor %}</ul>
          {% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if projects and projects|length > 0 %}
    <section>
      <h2 class="sec-title"><span>Projects</span></h2>
      <div class="grid">
        {% for p in projects %}
        <div class="glass-card">
          <div class="card-title">{{ p.title }}</div>
          {% if p.tech_stack %}<div class="card-sub">{{ p.tech_stack }}</div>{% endif %}
          <p style="color:var(--muted);font-size:.88rem;margin-bottom:10px;">{{ p.description }}</p>
          {% if p.link %}<a href="{{ p.link }}" target="_blank" style="color:#a78bfa;font-size:.85rem;text-decoration:none;"><i class="fas fa-external-link-alt"></i> View</a>{% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if education and education|length > 0 %}
    <section>
      <h2 class="sec-title"><span>Education</span></h2>
      <div class="grid">
        {% for e in education %}
        <div class="glass-card">
          <div class="card-title">{{ e.degree }}</div>
          <div class="card-sub">{{ e.institution }}</div>
          {% if e.period %}<div class="card-meta">{{ e.period }}</div>{% endif %}
          {% if e.details %}<p style="color:var(--muted);font-size:.86rem;">{{ e.details }}</p>{% endif %}
        </div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    {% if achievements and achievements|length > 0 %}
    <section>
      <h2 class="sec-title"><span>Achievements &amp; Certifications</span></h2>
      <div class="ach-grid">
        {% for a in achievements %}
        <div class="ach-pill"><i class="fas fa-star"></i><span>{{ a }}</span></div>
        {% endfor %}
      </div>
    </section>
    {% endif %}

    <footer><p>Created with GetUHired &bull; Gemini API &bull; Python</p></footer>
  </div>
</body>
</html>"""


# ─────────────────────────────────────────────────────────────────────────────
# THEME 4 – ACADEMIC CV  (white, structured, classic serif)
# ─────────────────────────────────────────────────────────────────────────────
ACADEMIC_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{ name }} – Curriculum Vitae</title>
  <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;500;600;700&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    :root { --ink:#1a1a1a; --accent:#1a4480; --line:#c8c8c8; --muted:#555; --bg:#fff; }
    * { margin:0; padding:0; box-sizing:border-box; }
    body { background:var(--bg); color:var(--ink); font-family:'Open Sans',sans-serif; line-height:1.7; font-size:14px; }
    .wrap { max-width:820px; margin:0 auto; padding:60px 48px 80px; }
    header { text-align:center; border-bottom:2px solid var(--ink); padding-bottom:24px; margin-bottom:32px; }
    h1 { font-family:'EB Garamond',serif; font-size:2.6rem; font-weight:700; color:var(--ink); letter-spacing:.5px; }
    .headline { font-size:1rem; color:var(--accent); font-weight:600; margin:6px 0 10px; text-transform:uppercase; letter-spacing:1px; }
    .summary { font-size:.92rem; color:var(--muted); max-width:640px; margin:0 auto 14px; }
    .contact-row { display:flex; flex-wrap:wrap; justify-content:center; gap:20px; font-size:.85rem; color:var(--muted); }
    .contact-row a { color:var(--accent); text-decoration:none; }
    section { margin-bottom:32px; }
    .sec-title { font-family:'EB Garamond',serif; font-size:1.25rem; font-weight:700; color:var(--accent); border-bottom:1.5px solid var(--accent); padding-bottom:4px; margin-bottom:16px; text-transform:uppercase; letter-spacing:1px; }
    .skill-list { columns:3; column-gap:20px; list-style:disc; padding-left:18px; }
    .skill-list li { color:var(--muted); font-size:.88rem; break-inside:avoid; margin-bottom:4px; }
    .entry { margin-bottom:20px; }
    .entry-row { display:flex; justify-content:space-between; align-items:baseline; flex-wrap:wrap; gap:8px; }
    .entry-title { font-weight:600; color:var(--ink); font-size:.97rem; }
    .entry-org { color:var(--accent); font-size:.92rem; }
    .entry-date { font-size:.82rem; color:var(--muted); font-style:italic; }
    .entry-list { list-style:disc; padding-left:20px; margin-top:6px; }
    .entry-list li { color:var(--muted); font-size:.88rem; margin-bottom:4px; }
    .ach-list { list-style:none; }
    .ach-list li { padding:4px 0 4px 20px; position:relative; color:var(--muted); font-size:.88rem; }
    .ach-list li::before { content:'■'; position:absolute; left:0; color:var(--accent); font-size:.5rem; top:9px; }
    footer { border-top:1px solid var(--line); padding-top:16px; text-align:center; color:#aaa; font-size:.78rem; margin-top:40px; }
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>{{ name }}</h1>
      {% if headline %}<div class="headline">{{ headline }}</div>{% endif %}
      {% if summary %}<p class="summary">{{ summary }}</p>{% endif %}
      <div class="contact-row">
        {% if contact.email %}<span><i class="fas fa-envelope"></i> <a href="mailto:{{ contact.email }}">{{ contact.email }}</a></span>{% endif %}
        {% if contact.phone %}<span><i class="fas fa-phone"></i> {{ contact.phone }}</span>{% endif %}
        {% if contact.location %}<span><i class="fas fa-map-marker-alt"></i> {{ contact.location }}</span>{% endif %}
        {% if contact.github %}<span><a href="{{ contact.github }}" target="_blank"><i class="fab fa-github"></i> GitHub</a></span>{% endif %}
        {% if contact.linkedin %}<span><a href="{{ contact.linkedin }}" target="_blank"><i class="fab fa-linkedin"></i> LinkedIn</a></span>{% endif %}
      </div>
    </header>

    {% if skills and skills|length > 0 %}
    <section>
      <h2 class="sec-title">Technical Skills</h2>
      <ul class="skill-list">{% for s in skills %}<li>{{ s }}</li>{% endfor %}</ul>
    </section>
    {% endif %}

    {% if education and education|length > 0 %}
    <section>
      <h2 class="sec-title">Education</h2>
      {% for e in education %}
      <div class="entry">
        <div class="entry-row">
          <div><span class="entry-title">{{ e.degree }}</span> — <span class="entry-org">{{ e.institution }}</span></div>
          {% if e.period %}<span class="entry-date">{{ e.period }}</span>{% endif %}
        </div>
        {% if e.details %}<p style="color:var(--muted);font-size:.86rem;margin-top:4px;">{{ e.details }}</p>{% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if experience and experience|length > 0 %}
    <section>
      <h2 class="sec-title">Professional Experience</h2>
      {% for exp in experience %}
      <div class="entry">
        <div class="entry-row">
          <div><span class="entry-title">{{ exp.role }}</span> — <span class="entry-org">{{ exp.company }}</span></div>
          {% if exp.period %}<span class="entry-date">{{ exp.period }}</span>{% endif %}
        </div>
        {% if exp.responsibilities and exp.responsibilities|length > 0 %}
        <ul class="entry-list">{% for r in exp.responsibilities %}<li>{{ r }}</li>{% endfor %}</ul>
        {% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if projects and projects|length > 0 %}
    <section>
      <h2 class="sec-title">Research &amp; Projects</h2>
      {% for p in projects %}
      <div class="entry">
        <div class="entry-row">
          <span class="entry-title">{{ p.title }}</span>
          {% if p.link %}<a href="{{ p.link }}" target="_blank" style="font-size:.82rem;color:var(--accent);">Link →</a>{% endif %}
        </div>
        {% if p.tech_stack %}<div style="color:var(--accent);font-size:.85rem;margin-top:2px;">{{ p.tech_stack }}</div>{% endif %}
        {% if p.description %}<p style="color:var(--muted);font-size:.88rem;margin-top:4px;">{{ p.description }}</p>{% endif %}
      </div>
      {% endfor %}
    </section>
    {% endif %}

    {% if achievements and achievements|length > 0 %}
    <section>
      <h2 class="sec-title">Honors &amp; Certifications</h2>
      <ul class="ach-list">{% for a in achievements %}<li>{{ a }}</li>{% endfor %}</ul>
    </section>
    {% endif %}

    <footer><p>Curriculum Vitae &bull; GetUHired &bull; Python + Gemini API</p></footer>
  </div>
</body>
</html>"""


# ─────────────────────────────────────────────────────────────────────────────
# Template Registry & Renderer
# ─────────────────────────────────────────────────────────────────────────────
TEMPLATES = {
    "modern": MODERN_TEMPLATE,
    "executive": EXECUTIVE_TEMPLATE,
    "creative": CREATIVE_TEMPLATE,
    "academic": ACADEMIC_TEMPLATE,
}


def render_portfolio_html(data: Dict[str, Any], template_type: str = "modern") -> str:
    """Render structured JSON resume data into an HTML portfolio string.

    Args:
        data: Parsed resume dictionary (name, headline, summary, skills, etc.)
        template_type: One of 'modern', 'executive', 'creative', 'academic'.
                       Falls back to 'modern' if unknown.

    Returns:
        Rendered HTML string ready for browser display or file save.
    """
    raw = TEMPLATES.get(template_type, TEMPLATES["modern"])
    tmpl = jinja2.Template(raw)
    return tmpl.render(**data)
