"""The ten sites Jabing shows as work. The Fable versions build their pages from this list."""
import html
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = '../../assets/shots'

# group: 'local' = businesses and organisations around Baltimore; 'narb' = the narb family of sites.
# tall: whether the long-scroll screenshot is worth showing (some sites animate on scroll and capture as black).
# bg / fg / accent: the site's own colours, for versions that give each project its own panel.
PROJECTS = [
    dict(slug='metal-men', name='Metal Men LLC', url='https://metalmenllc.com/', domain='metalmenllc.com',
         kind='Local business', group='local', tall=True, bg='#12317f', fg='#ffffff', accent='#ffd21f',
         blurb='An 8(a)-certified federal general contractor in Baltimore, with its own mechanical and HVAC crew.',
         alt='Metal Men LLC home page: a crane against a stormy sky beside the headline "Go with someone who’s been there."'),
    dict(slug='hvac-t', name='HVACT', url='https://hvac-t.com/', domain='hvac-t.com',
         kind='Web app', group='local', tall=True, bg='#f2882c', fg='#17120c', accent='#1c56c9',
         blurb='Look up any HVAC unit by serial number: its history, manuals and wiring diagrams.',
         alt='HVACT home page: a rooftop HVAC unit beside a serial-number search box, under the headline "Every HVAC unit has a history."'),
    dict(slug='stem-space', name='STEM Space', url=None, domain='thestemspace.org',
         kind='Nonprofit redesign', group='local', tall=True, bg='#050e1a', fg='#ffffff', accent='#ff3f8e',
         blurb='Hands-on robotics, engineering and space science in Pasadena, Maryland. A 42-page redesign.',
         alt='STEM Space redesign: a photo of students at a robotics table, shown as a planet with a pink ring, beside "STEM is for everyone."'),
    dict(slug='narb', name='narb', url='https://narb.cc/', domain='narb.cc',
         kind='Company site', group='narb', tall=True, bg='#93a9ae', fg='#010517', accent='#0b7f96',
         blurb='The company site for narb, the student-founded company behind most of this list. Rebuilt by hand, off Framer.',
         alt='narb home page: a teal ribbon of light behind the headline "narb builds AI products people actually use."'),
    dict(slug='erinys', name='Erinys', url='https://www.erinys.ai/', domain='erinys.ai',
         kind='Startup site', group='narb', tall=False, bg='#0a0a0b', fg='#f4f1ec', accent='#c2364a',
         blurb='A startup that launches and runs AI-native law firms.',
         alt='Erinys home page: a dark stone angel beside the headline "Welcome to the firm you almost started."'),
    dict(slug='nexus', name='Nexus', url='https://trynexus.cc/', domain='trynexus.cc',
         kind='Product site', group='narb', tall=True, bg='#2848e3', fg='#ffffff', accent='#ffffff',
         blurb='Shows teachers how homework was actually done, and where the class is stuck.',
         alt='Nexus home page: a bright blue screen with the headline "See how the work was made." above a class report.'),
    dict(slug='notestudo', name='NoTestudo', url='https://notestudo.com/', domain='notestudo.com',
         kind='App site', group='narb', tall=True, bg='#262c6e', fg='#ffffff', accent='#f2b705',
         blurb='A free iPhone habit tracker, made at the University of Maryland, that counts your visits for you.',
         alt='NoTestudo home page: a turtle in round glasses walks a lit path under a night sky, next to a phone showing a weekly study goal.'),
    dict(slug='starlarp', name='StarLarp', url='https://starlarp.com/', domain='starlarp.com',
         kind='Product site', group='narb', tall=True, bg='#f3f1ec', fg='#16130f', accent='#d9487a',
         blurb='A one-minute daily check-in that turns your day into quests, with an AI crew.',
         alt='StarLarp home page: a cartoon underground base with a room for each part of your day.'),
    dict(slug='baltimore-dynamics', name='Baltimore Dynamics', url='https://baltimoredynamics.com/',
         domain='baltimoredynamics.com', kind='Company site', group='narb', tall=False, bg='#95bbd1', fg='#0d1c26',
         accent='#0d1c26',
         blurb='Rovers for the pipes under the street. Aircraft that put water on fires.',
         alt='Baltimore Dynamics home page: Mr. Trash Wheel, a googly-eyed water wheel, floating on calm water.'),
    dict(slug='surety', name='Surety', url='https://narb.cc/surety', domain='narb.cc/surety',
         kind='Editorial site', group='narb', tall=False, bg='#ffffff', fg='#0f3beb', accent='#0f3beb',
         blurb='Athlete financial case files, and a field guide to life after sport.',
         alt='Surety case files: a row of athlete portraits, each with the sum they lost.'),
]

SERVICES = [
    ('New websites', 'Designed and built from nothing, for phones first.'),
    ('Redesigns', 'A new site that keeps every page, photo and link from the old one. The STEM Space redesign is 42 pages, each checked against the original.'),
    ('Moving off site builders', 'Off Framer, Weebly, Wix and the like, onto a fast site you own. narb.cc moved off Framer.'),
    ('Product sites and web apps', 'For startups and tools, like Nexus, StarLarp and HVACT.'),
    ('Looking after it', 'Updates, fixes and new pages after launch.'),
]

STEPS = [
    ('Talk', 'A short conversation about your business and what the site has to do.'),
    ('Three directions', 'We design three complete directions as real pages, not mood boards. You pick one.'),
    ('Build', 'Every page, on phone and desktop, checked before it ships.'),
    ('Launch and look after', 'Domain, hosting and updates, handled.'),
]

EMAIL = 'hello@jabing.org'


def esc(s):
    return html.escape(s, quote=True)


def shot(slug, view):
    """(src, width, height) of a screenshot, as used from versions/<id>/index.html."""
    w, h = Image.open(os.path.join(ROOT, 'assets', 'shots', f'{slug}-{view}.webp')).size
    return f'{SHOTS}/{slug}-{view}.webp', w, h


def fill(template_path, out_path, parts):
    """Write a page from a template, replacing each <!--NAME--> marker."""
    page = open(template_path, encoding='utf-8').read()
    for name, value in parts.items():
        marker = f'<!--{name}-->'
        if marker not in page:
            raise SystemExit(f'{template_path}: no {marker} marker')
        page = page.replace(marker, value)
    open(out_path, 'w', encoding='utf-8').write(page)
    print('wrote', os.path.relpath(out_path, ROOT), f'({len(page) // 1024} KB)')
