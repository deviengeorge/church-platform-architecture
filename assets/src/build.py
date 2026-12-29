"""Renders every figure in assets/ from HTML. Run: python assets/src/build.py (needs Playwright)."""
import pathlib
from playwright.sync_api import sync_playwright

ASSETS = pathlib.Path(__file__).resolve().parents[1]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap');
:root{--paper:#faf8f5;--surface:#fff;--muted:#f5f2ee;--line:#e7e2dc;--ink:#1c1917;--soft:#6f675f;--blue:#2563eb;--tint:#eff6ff}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1280px;background:var(--paper);color:var(--ink);font:15px/1.45 Inter,sans-serif;-webkit-font-smoothing:antialiased}
.page{padding:56px 56px 52px}
h1,h2{font-family:Fraunces,serif;font-weight:700;letter-spacing:-.01em}
h2{font-size:32px}
.sub{color:var(--soft);margin-top:6px;font-size:16px}
.head{border-bottom:2px solid var(--ink);padding-bottom:20px;margin-bottom:32px}
.label{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:18px 20px}
.card b{display:block;font-size:16px;font-weight:600}
.card span{display:block;color:var(--soft);font-size:13px;margin-top:4px}
.focus{background:var(--tint);border-color:var(--blue);border-width:1.5px}
.mono{font-family:'JetBrains Mono',monospace;font-size:13px}
.row{display:flex;gap:16px;align-items:stretch}.row>*{flex:1}
.arrow{flex:0 0 28px!important;display:flex;align-items:center;justify-content:center;color:var(--soft);font-size:20px}
.down{text-align:center;color:var(--soft);font-size:20px;padding:10px 0}
.phone{background:var(--ink);border-radius:36px;padding:8px;width:260px}
.phone img{display:block;width:100%;border-radius:28px}
.window{background:var(--surface);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.window .bar{display:flex;gap:7px;padding:12px 16px;border-bottom:1px solid var(--line);background:var(--muted)}
.window .bar i{width:10px;height:10px;border-radius:50%;background:#d6cfc6}
.window img{display:block;width:100%}
"""

def head(title, sub):
    return f'<div class="head"><h2>{title}</h2><p class="sub">{sub}</p></div>'

def card(title, text='', cls=''):
    return f'<div class="card {cls}"><b>{title}</b>' + (f'<span>{text}</span>' if text else '') + '</div>'

def flow(cards):
    return '<div class="row">' + '<div class="arrow">→</div>'.join(cards) + '</div>'

def phone(name, style=''):
    return f'<div class="phone" style="{style}"><img src="../shots/{name}.jpg"></div>'

def banner():
    stats = [('24', 'churches, one install'), ('1,000+', 'users'), ('2,500+', 'commits'), ('~2,900', 'automated tests')]
    s = ''.join(f'<div><div style="font:700 34px Fraunces">{n}</div><div style="color:var(--soft);font-size:13px">{t}</div></div>' for n, t in stats)
    return f'''<div style="position:relative;height:640px;overflow:hidden">
    <div style="position:absolute;right:0;top:0;bottom:0;width:590px;background:var(--muted);border-left:2px solid var(--ink)"></div>
    <div style="position:absolute;left:64px;top:92px;width:560px">
      <div class="label" style="color:var(--blue)">Architecture case study</div>
      <h1 style="font-size:76px;line-height:1.04;margin:18px 0 22px">Church<br>Platform</h1>
      <p style="font-size:19px;color:var(--soft);width:460px">Multi-tenant Laravel system, designed, built and run by one engineer. Arabic, right-to-left. In production since 2023.</p>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:44px;border-top:2px solid var(--ink);padding-top:26px;width:460px">{s}</div>
    </div>
    <div style="position:absolute;left:728px;top:118px">{phone("servant-attendance", "transform:rotate(-6deg);width:232px")}</div>
    <div style="position:absolute;left:1032px;top:118px">{phone("secretary-today", "transform:rotate(6deg);width:232px")}</div>
    <div style="position:absolute;left:868px;top:58px">{phone("priest-today", "width:256px")}</div></div>'''

def screens():
    groups = [('priest', 'Priest', [('today', 'Today'), ('visits', 'Visits'), ('calendar', 'Confession calendar'), ('confession', 'Confession queue')]),
              ('mix', 'Secretary and servant', [('secretary-today', 'Data gaps to fix'), ('secretary-duplicates', 'Duplicate merge'),
                                                ('servant-attendance', 'Attendance'), ('servant-member', 'Member follow-up')])]
    out = head('The screens people actually use', 'Installable phone apps, one per role. All data shown is generated demo data.')
    for key, label, shots in groups:
        out += f'<div class="label" style="margin:8px 0 14px">{label}</div><div style="display:flex;justify-content:space-between;margin-bottom:28px">'
        for name, caption in shots:
            file = name if key == 'mix' else f'{key}-{name}'
            out += f'<figure>{phone(file, "width:272px")}<figcaption style="text-align:center;margin-top:10px;font-weight:600">{caption}</figcaption></figure>'
        out += '</div>'
    return f'<div class="page">{out}</div>'

def admin():
    win = lambda n: f'<div class="window"><div class="bar"><i></i><i></i><i></i></div><img src="../shots/{n}.jpg"></div>'
    return f'''<div class="page">{head("The admin panel", "Filament 5, styled as a parish register: paper, ink, one blue accent, no shadows. Demo data.")}
    <div style="position:relative;height:880px">
      <div style="position:absolute;left:0;top:0;width:880px">{win("admin-families")}</div>
      <div style="position:absolute;right:0;top:310px;width:880px">{win("admin-family")}</div></div></div>'''

def hosting():
    users = [card('Phone apps', 'six roles, installable'), card('Admin panel', 'desktop'), card('Public links', 'confession self-booking')]
    app = [card('nginx + php-fpm', 'Laravel 13 · Filament 5 · Livewire'), card('Scheduler', 'reminders, birthdays'), card('Queue worker', 'imports, calendar jobs')]
    data = [card('MySQL / MariaDB', 'one database, all churches'), card('Meilisearch', 'global search via Scout'), card('Integrations', 'Telegram, Google Calendar'), card('GlitchTip', 'errors via Sentry SDK')]
    ship = [card('git push', 'main'), card('CI', 'own runner · Larastan, Pest, secrets', 'focus'), card('Coolify build', 'multi-stage image'), card('Swap', 'new container'), card('Announce', 'in app, in Arabic')]
    backups = [card('Nightly full backup', 'physical, no downtime'), card('Binary log', 'every change, shipped every 5 minutes', 'focus'), card('Encrypted offsite copy', 'plus a pull to a second machine')]
    return f'''<div class="page">{head("One container, one push to deploy", "A deliberately small footprint, built to be run by one engineer.")}
    <div class="row">{''.join(users)}</div><div class="down">↓ &nbsp;<span class="mono">Traefik · TLS</span></div>
    <div class="card focus" style="padding:22px"><div class="label" style="color:var(--blue);margin-bottom:14px">One app container · supervisor</div><div class="row">{''.join(app)}</div></div>
    <div class="down">↓</div><div class="row">{''.join(data)}</div>
    <div class="label" style="margin:40px 0 14px;border-top:2px solid var(--ink);padding-top:24px">Point-in-time recovery</div>{flow(backups)}
    <div class="label" style="margin:40px 0 14px;border-top:2px solid var(--ink);padding-top:24px">Shipping</div>{flow(ship)}
    <p class="sub" style="font-size:14px">A commit that only touches tests skips the deploy. Browser tests run as their own CI job and never block a release.</p></div>'''

def tenancy():
    path = [card('Signed-in user', 'one role set, limited to their churches'), card('<span class="mono" style="color:var(--ink);font-size:15px">workChurchIds()</span>', 'list of church ids, or null for all'),
            card('ChurchScope', 'global scope on every church-owned model', 'focus'), card('Query', 'filtered before it runs')]
    rows = [card('Church A', 'visible to this user', 'focus'), card('Church B', 'filtered out'), card('Church C', 'filtered out')]
    guard = [card('<span class="mono" style="color:var(--ink)">church-scope-bypasses.php</span>', 'every file that drops the scope, with an exact count and a reason'),
             card('Architecture test', 'counts scope removals in the code; a new one fails the push'), card('Human review', 'the count is raised on purpose, never by accident')]
    return f'''<div class="page">{head("Every query is scoped to the user's churches", "One install, 24 churches. Isolation is the default; removing the scope is reviewed and counted.")}
    {flow(path)}<div class="label" style="margin:34px 0 12px">Rows in one database, seen by a Church A user</div>
    <div class="row">{rows[0]}{rows[1].replace('class="card ', 'style="opacity:.45" class="card ')}{rows[2].replace('class="card ', 'style="opacity:.45" class="card ')}</div>
    <div class="label" style="margin:40px 0 14px;border-top:2px solid var(--ink);padding-top:24px">The guard on the guard</div>{flow(guard)}</div>'''

def roles():
    apps = [('/priest', 'visits, confession'), ('/secretary', 'families, data fixes'), ('/servant', 'attendance, follow-up'),
            ('/region', 'churches at a glance'), ('/bishop', 'regional oversight'), ('/superadmin', 'accounts, health')]
    domains = [('Families and people', 'family tree, duplicate merge, missing data'), ('Visits', 'per-priest schedule, priority flags'),
               ('Confession', 'self-booking, walk-ins, reminders'), ('Gatherings', 'QR attendance, points, promotion')]
    return f'''<div class="page">{head("Six phone apps and an admin panel, one domain model", "Each role gets the screens it needs and no others.")}
    <div class="row">{''.join(card(f'<span class="mono" style="color:var(--blue);font-size:15px">{a}</span>', t) for a, t in apps)}</div>
    <div class="down">↓</div>{card('Shared services, the same policies and church scoping everywhere', 'import and export, notifications, search, audit log', 'focus')}
    <div class="down">↓</div><div class="row">{''.join(card(a, t) for a, t in domains)}</div></div>'''

def gates():
    steps = [card('Pint', 'code style, blocks deploy'), card('Larastan', 'level 5, no baseline'), card('Pest feature', 'seeded once, rollback per test'),
             card('Architecture', 'tenancy bypasses, Arabic/English parity', 'focus'), card('Browser', 'real browser, own CI job')]
    rules = ['Each test name states the rule; CI runs the tests a change touches.',
             'Files are named after the feature they protect, never after a bug.',
             'Browser tests select by data-test attributes, not CSS classes.',
             'A Livewire exploit payload and access-hole tests are part of the suite.']
    items = ''.join(f'<div style="border-top:1px solid var(--line);padding:12px 0">{r}</div>' for r in rules)
    return f'''<div class="page">{head("Quality gates around every change", "About 2,900 Pest tests in 460+ files, plus tests of the architecture itself.")}
    {flow(steps)}<div class="label" style="margin:36px 0 10px">Written to be read</div>{items}</div>'''

FIGURES = {'00-banner': banner, '01-hosting': hosting, '02-tenancy': tenancy, '03-roles-and-surfaces': roles,
           '04-quality-gates': gates, '05-screens': screens, '06-admin': admin}

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1280, 'height': 100}, device_scale_factor=1.5)
    tmp = ASSETS / 'src' / '_page.html'
    for name, figure in FIGURES.items():
        tmp.write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{figure()}')
        page.goto(tmp.as_uri())
        page.evaluate('async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode())) }')
        page.screenshot(path=ASSETS / f'{name}.png', full_page=True)
    tmp.unlink()
    browser.close()
