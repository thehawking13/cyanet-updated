#!/usr/bin/env python3
"""Builds the Cyanet club site into ../site. Edit text here, run: python3 tools/build_cyanet.py"""
import os
OUT=os.path.join(os.path.dirname(__file__),'..','site')
DISCORD='https://discord.gg/86xDNhgKJ';INSTA='https://instagram.com/cyanet.official';MAIL='cyanet.official@gmail.com';CLUM='https://cluminati.xyz'
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M5 19 19 5M8 5h11v11"/></svg>'
PAGES=[('index.html','Home'),('about.html','About'),('activities.html','Activities'),('events.html','Events'),('founders.html','Founders'),('contact.html','Contact')]
THEME_BOOT="<script>try{var t=localStorage.getItem('cyanet-theme');if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';document.documentElement.setAttribute('data-theme',t)}catch(e){document.documentElement.setAttribute('data-theme','dark')}</script>"

def head(title,desc,file):
    url='https://cyanet.org/'+('' if file=='index.html' else file)
    return f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{THEME_BOOT}
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="https://cyanet.org/img/logo.png"><meta name="theme-color" content="#0C0032">
<link rel="icon" href="img/favicon.png" type="image/png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=JetBrains+Mono:wght@500&family=Unbounded:wght@700&display=swap"><link rel="stylesheet" href="css/style.css"></head><body>'''

def header(cur):
    links=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for h,t in PAGES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap"><div class="bar-wrap"><div class="bar"><a class="brand" href="index.html"><img src="img/logo.png" alt="" width="44" height="44">Cyanet<span class="sr-only"> home</span></a>
<div class="tools"><button type="button" id="theme-toggle" class="icon-btn" aria-pressed="false" aria-label="Switch to light mode"><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5Z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
<button type="button" id="menu-btn" class="icon-btn menu-btn" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>Menu</span></button></div></div>
<ul class="nav" id="nav" aria-label="Main">{links}<li><a class="btn nav-join" href="join.html"{" aria-current=\"page\"" if cur=="join.html" else ""}>Join Cyanet</a></li></ul></div></div></header>'''

def footer():
    cl=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in PAGES+[('join.html','Join Cyanet')])
    return f'''<footer class="site-footer"><div class="wrap"><div class="foot"><div><a class="brand" href="index.html"><img src="img/logo.png" alt="" width="44" height="44">Cyanet</a><p class="muted" style="margin-top:1rem">Cyber Analysts Network. A student-led technology club.</p></div>
<div><h2>Explore</h2><ul>{cl}</ul></div>
<div><h2>Find us</h2><ul><li><a class="ext" href="{DISCORD}" target="_blank" rel="noopener">Discord<span class="sr-only"> (opens in a new tab)</span></a></li><li><a class="ext" href="{INSTA}" target="_blank" rel="noopener">Instagram<span class="sr-only"> (opens in a new tab)</span></a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a class="ext" href="{CLUM}" target="_blank" rel="noopener">Cluminati<span class="sr-only"> (opens in a new tab)</span></a></li></ul></div></div>
<p class="fine">Cyanet is run by students, for students.</p></div></footer><script src="js/site.js"></script></body></html>'''

def page(file,title,desc,body,cur=None):
    open(os.path.join(OUT,file),'w').write(head(title,desc,file)+header(cur or file)+'\n<main id="main">'+body+'</main>\n'+footer())

def ext(href,text,cls='btn'):
    return f'<a class="{cls} ext" href="{href}" target="_blank" rel="noopener">{text}<span class="sr-only"> (opens in a new tab)</span></a>'

NET='''<svg class="hero-net" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true" fill="none" stroke="#22D3EE" stroke-width="1" stroke-opacity=".28"><path d="M40 90 220 150 380 70 560 170 760 90M220 150 260 320 90 400M260 320 440 300 560 170M440 300 600 450 760 380M90 400 250 520 440 300M250 520 420 560 600 450M380 70 440 300"/><g fill="#22D3EE" fill-opacity=".5" stroke="none"><circle cx="40" cy="90" r="4"/><circle cx="220" cy="150" r="5"/><circle cx="380" cy="70" r="4"/><circle cx="560" cy="170" r="5"/><circle cx="760" cy="90" r="4"/><circle cx="260" cy="320" r="5"/><circle cx="90" cy="400" r="4"/><circle cx="440" cy="300" r="6"/><circle cx="600" cy="450" r="5"/><circle cx="760" cy="380" r="4"/><circle cx="250" cy="520" r="4"/><circle cx="420" cy="560" r="4"/></g></svg>'''
ORBIT='''<div class="orbit" aria-hidden="true"><svg viewBox="0 0 200 200" fill="none"><g class="r1"><circle cx="100" cy="100" r="96" stroke="#22D3EE" stroke-width="1.2" stroke-dasharray="3 7" stroke-opacity=".8"/><circle cx="100" cy="4" r="4" fill="#22D3EE"/><circle cx="196" cy="100" r="3" fill="#E8F7FF"/></g><g class="r2"><circle cx="100" cy="100" r="82" stroke="#A9B4E8" stroke-width="1" stroke-opacity=".6"/><circle cx="18" cy="100" r="3.5" fill="#22D3EE"/><circle cx="100" cy="182" r="3" fill="#A9B4E8"/></g></svg><div class="core"><img src="img/logo.png" alt="" width="192" height="192"></div></div>'''
EMBLEM='<svg class="emblem" viewBox="0 0 100 100" fill="none" stroke="#0C0032" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" role="img" aria-label="Cluminati emblem: a triangle with an eye inside"><path d="M50 8 94 88H6Z"/><path d="M26 64Q50 42 74 64Q50 84 26 64Z"/><circle cx="50" cy="64" r="8" fill="#0C0032"/></svg>'
FACTS='<dl class="facts"><dt>When</dt><dd>11 to 13 December, 8 pm to 8 pm IST (48 hours)</dd><dt>Where</dt><dd>Online</dd><dt>Who</dt><dd>Students under 18, in teams of up to 3</dd><dt>Prizes</dt><dd>Trophies, certificates and more</dd></dl>'
def ring(initials):
    return f'<div class="mono-ring" aria-hidden="true"><svg viewBox="0 0 100 100" fill="none"><circle cx="50" cy="50" r="46" stroke="currentColor" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="2 5" style="color:var(--accent)"/><circle cx="50" cy="50" r="38" stroke="var(--accent)" stroke-width="2.5"/></svg><span>{initials}</span></div>'
FOUNDERS=[('Shanaya Nair','SN'),('Prajjwal Nadar','PN'),('Mohammad Saqib','MS')]
def founder_rows():
    return '<ul class="founders">'+''.join(f'<li>{ring(i)}<div><h3>{n}</h3><p>Founder, Cyanet</p></div></li>' for n,i in FOUNDERS)+'</ul>'

# ---------------- HOME ----------------
page('index.html','Cyanet: a student-led technology club','Cyanet (Cyber Analysts Network) is a student-led technology club for school students who like code, cybersecurity, puzzles and design.',f'''
<section class="hero dark-zone">{NET}<div class="wrap"><div>
<p class="tag mono"><b>&gt;</b> student-led tech club</p>
<h1>Curious minds. <span class="c">One network.</span></h1>
<p class="lead">Cyanet is a technology club run by students, for students. We love code, cybersecurity, puzzles and design, and we learn by building things together.</p>
<div class="actions"><a class="btn" href="join.html">Join Cyanet</a><a class="btn ghost" href="about.html">Our story</a></div></div>{ORBIT}</div></section>

<section aria-labelledby="name-h"><div class="wrap"><h2 id="name-h">Cyber Analysts Network</h2>
<p class="lead">Cyanet is short for Cyber Analysts Network. The name says what we are.</p>
<ul class="name-row"><li><b>Cy</b><span>Cyber. Security, systems and how the internet really works.</span></li><li><b>An</b><span>Analysts. People who look closely, ask why and solve things.</span></li><li><b>Net</b><span>Network. A community that learns and builds together.</span></li></ul></div></section>

<section style="padding-top:0" aria-labelledby="do-h"><div class="wrap"><h2 id="do-h">What we do</h2>
<ul class="rows"><li><h3>Events</h3><div><p>Hunts, talks and hack nights through the year.</p><a class="more" href="events.html">See events</a></div></li>
<li><h3>Learning</h3><div><p>Plain-English sessions on how things work, and how they break.</p><a class="more" href="activities.html#learning">How we learn</a></div></li>
<li><h3>Building</h3><div><p>Puzzles, tools and designs made by our own members.</p><a class="more" href="activities.html#building">What we build</a></div></li></ul></div></section>

<section class="feature cyan-zone" aria-labelledby="f-h"><div class="wrap grid"><div>
<h2 id="f-h">Cluminati v1.0</h2><p>Our first big event: a cryptic hunt crossed with a capture-the-flag, run online in a 48-hour window. It has its own website for details and registration.</p>
{FACTS}<div class="actions">{ext(CLUM,'Visit the Cluminati website')}<a class="btn ghost" href="events.html">More about our events</a></div></div>{EMBLEM}</div></section>

<section aria-labelledby="fo-h"><div class="wrap"><h2 id="fo-h">Started by three students</h2>
<p class="lead">Cyanet exists because young people should not have to wait to be taken seriously with tech.</p>
{founder_rows()}<div class="actions"><a class="btn ghost" href="founders.html">Meet the founders</a></div></div></section>

<section class="dark-zone" aria-labelledby="j-h"><div class="wrap"><h2 id="j-h">Join the network</h2>
<p class="lead">If you like figuring things out, you belong here. Come say hi on Discord.</p>
<div class="actions">{ext(DISCORD,'Join our Discord')}<a class="btn ghost" href="join.html">Other ways to join</a></div></div></section>''')

# ---------------- ABOUT ----------------
page('about.html','About and vision | Cyanet','Who Cyanet is, what we believe and where we are headed.',f'''
<div class="page-hero"><div class="wrap"><h1>About Cyanet</h1><p class="lead">A student-led technology club for people who like to take things apart and build something new.</p></div></div>
<section aria-labelledby="who-h"><div class="wrap"><h2 id="who-h">Who we are</h2>
<p>Cyanet stands for Cyber Analysts Network. We are school students who love code, cybersecurity, puzzles and design. We run events, share what we learn and make things together.</p>
<p>Nobody needs to be an expert to join. Curiosity is enough.</p>
<ul class="name-row"><li><b>Cy</b><span>Cyber</span></li><li><b>An</b><span>Analysts</span></li><li><b>Net</b><span>Network</span></li></ul></div></section>
<section class="dark-zone" aria-labelledby="v-h"><div class="wrap"><h2 id="v-h">Our vision</h2>
<p class="lead" style="color:var(--text)">We want to empower young people with technology, and give them a place to learn it, try it and be taken seriously.</p>
<p>That means more than lessons. It means real challenges, real projects and a community that cheers you on.</p></div></section>
<section aria-labelledby="b-h"><div class="wrap"><h2 id="b-h">What we believe</h2>
<ul class="rows"><li><h3>Curiosity first</h3><p>Good questions matter more than quick answers.</p></li>
<li><h3>Made by students</h3><p>We plan, design and run everything ourselves.</p></li>
<li><h3>Beginners welcome</h3><p>Start where you are. Everyone here started somewhere.</p></li>
<li><h3>Learn by doing</h3><p>We would rather solve a puzzle together than read about one.</p></li>
<li><h3>Use tech well</h3><p>Security skills are for protecting people and building things, never for harm.</p></li></ul></div></section>
<section style="padding-top:0" aria-labelledby="n-h"><div class="wrap"><h2 id="n-h">Where we are headed</h2>
<p>Cluminati is where we start. After it we want to:</p>
<ul class="rows"><li><h3>Run more events</h3><p>More hunts, capture-the-flag games, talks and hack nights through the year.</p></li>
<li><h3>Teach more</h3><p>Regular sessions that explain security, coding and design in plain English.</p></li>
<li><h3>Build more</h3><p>Member-made puzzles, tools and designs shared with the whole club.</p></li>
<li><h3>Grow the network</h3><p>Welcome more students, schools and mentors who want to help young people learn tech.</p></li></ul>
<div class="actions"><a class="btn" href="join.html">Help us build it</a></div></div></section>''')

# ---------------- ACTIVITIES ----------------
page('activities.html','Activities and initiatives | Cyanet','What Cyanet does: events, learning, building and community.',f'''
<div class="page-hero"><div class="wrap"><h1>Activities and initiatives</h1><p class="lead">Four ways to get involved. Pick one, or try them all.</p></div></div>
<section aria-labelledby="act-h"><div class="wrap"><h2 id="act-h" class="sr-only">Activities</h2>
<ul class="rows" style="margin-top:0;border-top:0">
<li id="events"><h3>Events</h3><div><p>Hunts, talks and hack nights through the year. Our first is Cluminati, a cryptic hunt and capture-the-flag.</p><a class="more" href="events.html">See events</a></div></li>
<li id="learning"><h3>Learning</h3><div><p>Plain-English sessions on how things work and how they break: cybersecurity, coding, ciphers and design. No jargon, no pressure.</p></div></li>
<li id="building"><h3>Building</h3><div><p>Puzzles, tools and designs made by our own members. Have an idea? Bring it to the Discord and find people to build it with.</p></div></li>
<li id="community"><h3>Community</h3><div><p>A friendly place to ask questions, share projects and meet other students who like the same things.</p>{ext(DISCORD,'Join the Discord','more')}</div></li></ul></div></section>
<section class="dark-zone" aria-labelledby="i-h"><div class="wrap"><h2 id="i-h">Initiatives</h2>
<ul class="rows"><li><h3>Cluminati</h3><div><p>Our flagship cryptic hunt and capture-the-flag, run from its own website.</p>{ext(CLUM,'Visit Cluminati','more')}</div></li>
<li><h3>Puzzle makers</h3><div><p>We are looking for students who love writing riddles, ciphers and challenges for our next events.</p><a class="more" href="join.html#hiring">Get involved</a></div></li></ul></div></section>''')

# ---------------- EVENTS ----------------
page('events.html','Events | Cyanet','Cyanet events, including Cluminati v1.0, our cryptic hunt and capture-the-flag.',f'''
<div class="page-hero"><div class="wrap"><h1>Events</h1><p class="lead">Hunts, talks and hack nights through the year.</p></div></div>
<section class="feature cyan-zone" aria-labelledby="c-h"><div class="wrap grid"><div>
<h2 id="c-h">Cluminati v1.0</h2><p>Our first event. A cryptic hunt crossed with a capture-the-flag. Work with a team of up to three, follow the clues, break the ciphers and find the flags. AI tools are allowed.</p>
{FACTS}
<div class="actions">{ext(CLUM,'Go to the Cluminati website')}<button type="button" class="btn ghost" id="add-cal">Add to calendar</button></div><p id="cal-status" class="sr-only" role="status"></p></div>{EMBLEM}</div></section>
<section aria-labelledby="m-h"><div class="wrap"><h2 id="m-h">More events</h2>
<p>We are planning more hunts, capture-the-flag games, talks and hack nights. Follow us to hear first.</p>
<ul class="linkrows"><li><a href="{DISCORD}" target="_blank" rel="noopener"><span>Discord<small>Announcements and event chat</small></span>{ARROW}</a></li><li><a href="{INSTA}" target="_blank" rel="noopener"><span>Instagram<small>News and behind the scenes</small></span>{ARROW}</a></li></ul></div></section>''')

# ---------------- FOUNDERS ----------------
page('founders.html','Founders | Cyanet','Meet the three students who started Cyanet.',f'''
<div class="page-hero"><div class="wrap"><h1>Founders</h1><p class="lead">Cyanet was started by three students who think young people should not have to wait to be taken seriously with tech. We build the events, the puzzles and the community we wanted to find.</p></div></div>
<section><div class="wrap">{founder_rows()}
<p style="margin-top:2.5rem">Want to help build Cyanet? <a href="join.html#hiring">See how to get involved.</a></p></div></section>''')

# ---------------- JOIN ----------------
page('join.html','Join Cyanet','How to join Cyanet, the student-led technology club.',f'''
<div class="page-hero"><div class="wrap"><h1>Join Cyanet</h1><p class="lead">Joining is simple. You just need to be curious.</p></div></div>
<section aria-labelledby="h-h"><div class="wrap"><h2 id="h-h">How to join</h2>
<ol class="steps"><li><strong>Join our Discord.</strong> It is the home of the club.</li><li><strong>Say hi.</strong> Tell us what you are into: code, security, puzzles or design.</li><li><strong>Get involved.</strong> Join an event, a session or a project. Start with whatever looks fun.</li></ol>
<div class="actions">{ext(DISCORD,'Join our Discord')}{ext(INSTA,'Follow on Instagram','btn ghost')}</div></div></section>
<section class="hiring dark-zone" id="hiring" aria-labelledby="hire-h"><div class="wrap"><h2 id="hire-h">We're looking for people who want a smarter future</h2>
<p>Cyanet is run by students and it grows with whoever joins. If you like puzzles, code, design or writing, or you just like asking how things work, we want you on the team.</p>
<div class="actions"><a class="btn" href="mailto:{MAIL}?subject=Joining%20the%20Cyanet%20team">Apply by email</a></div></div></section>
<section aria-labelledby="q-h"><div class="wrap"><h2 id="q-h">Questions</h2><div class="faq-list">
<details class="faq"><summary>Who is Cyanet for?</summary><p>School students who like code, cybersecurity, puzzles and design. You do not need experience.</p></details>
<details class="faq"><summary>Do I need to know cybersecurity already?</summary><p>No. We explain things in plain English and start from the basics.</p></details>
<details class="faq"><summary>How do I enter Cluminati?</summary><p>Registration is on the Cluminati website. <a href="{CLUM}" target="_blank" rel="noopener">Go to cluminati.xyz</a>.</p></details>
<details class="faq"><summary>How do I contact the team?</summary><p>Use our <a href="contact.html">contact page</a>, message us on Discord or email {MAIL}.</p></details></div></div></section>''')

# ---------------- CONTACT ----------------
page('contact.html','Contact | Cyanet','Get in touch with the Cyanet team.',f'''
<div class="page-hero"><div class="wrap"><h1>Contact us</h1><p class="lead">Questions, ideas or want to work with us? The fastest reply is on Discord.</p></div></div>
<section><div class="wrap contact-grid"><div>
<h2>Reach us</h2>
<ul class="linkrows" style="margin-top:1rem"><li><a href="{DISCORD}" target="_blank" rel="noopener"><span>Discord<small>Fastest reply</small></span>{ARROW}</a></li><li><a href="{INSTA}" target="_blank" rel="noopener"><span>Instagram<small>@cyanet.official</small></span>{ARROW}</a></li></ul>
<p style="margin-top:1.5rem">Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<button type="button" id="copy-email" class="btn ghost">Copy email address</button><p id="copy-status" class="muted" role="status" style="margin-top:.75rem"></p></div>
<div><h2>Send a message</h2><p class="muted">This opens your email app with the message ready to send.</p>
<form id="contact-form" novalidate>
<div class="field"><label for="name">Your name</label><input type="text" id="name" name="name" required autocomplete="name" data-msg="Enter your name."><p class="err"></p></div>
<div class="field"><label for="email">Your email</label><input type="email" id="email" name="email" required autocomplete="email" data-msg="Enter your email address."><p class="err"></p></div>
<div class="field"><label for="topic">What is it about?</label><select id="topic" name="topic" required data-msg="Choose a topic."><option value="">Choose a topic</option><option>Joining Cyanet</option><option>Events</option><option>Working with us</option><option>Something else</option></select><p class="err"></p></div>
<div class="field"><label for="message">Message</label><textarea id="message" name="message" rows="5" required data-msg="Write a short message."></textarea><p class="err"></p></div>
<button class="btn" type="submit">Write the email</button></form>
<div id="form-note" class="notice" role="status" hidden></div></div></div></section>''')

# ---------------- 404 ----------------
page('404.html','Page not found | Cyanet','This page does not exist.','<div class="page-hero"><div class="wrap"><h1>Lost in the network</h1><p class="lead">That page does not exist.</p><div class="actions"><a class="btn" href="index.html">Back to home</a></div></div></div>',cur='')
open(os.path.join(OUT,'robots.txt'),'w').write('User-agent: *\nAllow: /\nSitemap: https://cyanet.org/sitemap.xml\n')
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://cyanet.org/{"" if h=="index.html" else h}</loc></url>' for h in ['index.html','about.html','activities.html','events.html','founders.html','join.html','contact.html'])+'</urlset>')
print('built')
