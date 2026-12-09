import os
OUT=os.path.dirname(os.path.abspath(__file__))
APP='Car TV Player'
FULL='Car TV Player: IPTV Video Pro'
MAIL='hiepzxc16@gmail.com'
LOGO='<svg viewBox="0 0 24 24" fill="none" stroke="#000000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="2.5"/><path d="M10.5 7.8v4.4l3.7-2.2z" fill="#000000"/><path d="M6 21c2.5-3 9.5-3 12 0"/></svg>'
ARROW='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'
CHEV='<span class="faq-chevron" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span>'
SHIELD='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/></svg>'
I={
'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
'help':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
'shield':'<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/>',
'doc':'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>',
'link':'<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
'server':'<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
'alert':'<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
'list':'<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
'car':'<path d="M5 16h14M6 16l1.5-5h9L18 16"/><path d="M4 16v3h3v-3M17 16v3h3v-3"/><path d="M7.5 11 9 7h6l1.5 4"/>',
'pause':'<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>',
'pin':'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
'play':'<polygon points="7 4 20 12 7 20 7 4"/>',
'wifi':'<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5h.01"/>',
'phone':'<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
'trash':'<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}
def icon(name,tile='tile--surface',sm=True):
    return f'<span class="icon-tile {"icon-tile--sm " if sm else ""}{tile}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[name]}</svg></span>'

def page(fname,title,desc,active,main):
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#000000">
  <meta name="description" content="{desc}">
  <title>{title} — {APP}</title>
  <link rel="preload" href="fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="bg-blooms" aria-hidden="true">
    <div class="bloom bloom--sky"></div>
    <div class="bloom bloom--blue"></div>
    <div class="bloom bloom--deep"></div>
  </div>

  <div class="site-shell">
    <header class="site-header">
      <a class="brand" href="index.html">
        <span class="logo-tile" aria-hidden="true">{LOGO}</span>
        <span class="brand-copy">
          <span class="brand-wordmark">{APP}</span>
          <span class="brand-tagline">Your playlists, on your car screen</span>
        </span>
      </a>
    </header>

    <main class="main-content">
{main}
    </main>

    <footer class="site-footer">
      <span>© 2026 {APP}</span>
      <div class="footer-links">
        <a href="faq.html">FAQ</a>
        <span aria-hidden="true">·</span>
        <a href="privacy.html">Privacy Policy</a>
        <span aria-hidden="true">·</span>
        <a href="terms.html">Terms of Use</a>
      </div>
    </footer>
  </div>
</body>
</html>
'''
    open(os.path.join(OUT,fname),'w').write(html)

def contact(text):
    return f'''      <section class="contact-card" aria-label="Contact support">
        <div>
          <span class="eyebrow">Direct Support</span>
          <h2 class="contact-title">Still need help?</h2>
          <p class="contact-desc">{text}</p>
        </div>
        <a class="contact-btn" href="mailto:{MAIL}"><span>Contact Support</span>{ARROW}</a>
      </section>'''

def hub(href,ic,tile,meta,t,d):
    return f'''          <a class="glass-card hub-card" href="{href}">
            {icon(ic,tile,sm=False)}
            <span class="hub-card-body">
              <span class="hub-card-meta">{meta}</span>
              <span class="hub-card-title">{t}</span>
              <span class="hub-card-desc">{d}</span>
            </span>
            <span class="arrow-circle">{ARROW}</span>
          </a>'''

NOTICE=f'''<div class="notice-card">{SHIELD}<div><strong>Your playlists, your content</strong>We don’t provide or host any channels. Only add playlists you own or have permission to use.</div></div>'''

# ---------- index ----------
page('index.html','Help & Privacy','Help, FAQ, privacy policy and terms of use for Car TV Player.','index',f'''      <div class="hub-layout">
        <section class="hub-hero">
          <span class="eyebrow">Support Center</span>
          <h1 class="display-title">Help &amp; Privacy</h1>
          <p class="hero-intro">Add your own M3U or Xtream playlist, watch it on your iPhone, and cast it to your CarPlay screen while you’re parked. Here’s how it works, and how we look after your data.</p>
          {NOTICE}
        </section>
        <div class="hub-cards">
{hub("faq.html","help","tile--brand","Knowledge Base · 01","FAQ","Adding playlists, watching on CarPlay, playback problems and privacy.")}
{hub("privacy.html","shield","tile--surface","Legal · 02","Privacy Policy","What Car TV Player does, and doesn’t do, with your data.")}
{hub("terms.html","doc","tile--graphite","Legal · 03","Terms of Use","Using the app, your playlists and your responsibilities.")}
        </div>
      </div>

{contact("In the app, open Settings → Contact Support, or send us an email. Tell us your iPhone model and iOS version and we’ll get back to you.")}''')

# ---------- faq ----------
def q(ic,question,answer,open_=False):
    return f'''              <details class="glass-card faq-item"{" open" if open_ else ""}>
                <summary class="faq-summary">{icon(ic)}<span class="faq-question">{question}</span>{CHEV}</summary>
                <div class="faq-answer">{answer}</div>
              </details>'''
groups=[
('about','About Car TV Player',[
 q('info','What is Car TV Player?','<p>Car TV Player is a media player for iPhone and CarPlay. You add your own playlist (an <strong>M3U link</strong> or an <strong>Xtream</strong> login from your provider), then watch its channels on your iPhone or on your car’s CarPlay screen while you’re parked.</p>'),
 q('alert','Does the app come with channels?','<p>No. Car TV Player doesn’t provide, host or sell any channels or streams. Everything you watch comes from the playlists you add. Only add playlists you own or have permission to use. See our <a href="terms.html">Terms of Use</a>.</p>'),
 q('shield','Is my data safe?','<p>Yes. There are no accounts and no ads. Your playlists and login details stay on your iPhone, and the app connects straight to the servers in your playlist. Read the <a href="privacy.html">Privacy Policy</a> for details.</p>'),
]),
('playlists','Adding playlists',[
 q('link','How do I add an M3U playlist?','<ol class="steps"><li>On Home, tap <strong>Import Playlist</strong>.</li><li>Choose <strong>M3U link</strong> and paste the playlist URL from your provider.</li><li>Optionally give it a name, then tap <strong>Add playlist</strong>. You’ll see the progress on the CarPlay preview at the top.</li></ol>',True),
 q('server','How do I add an Xtream account?','<ol class="steps"><li>Tap <strong>Import Playlist</strong>, then choose <strong>Xtream</strong>.</li><li>Enter the server URL (for example <code>http://example.com:8000</code>), your username and your password.</li><li>Tap <strong>Add playlist</strong>.</li></ol><p>All three details come from your provider. We can’t look them up or reset them for you.</p>'),
 q('search','Where do I find my playlist link?','<p>Your playlist link or Xtream login is sent by the service you subscribed to, usually by email or in your account on their website. <strong>Find URL</strong> on the Add playlist screen opens a Google search to help you look. We don’t provide, check or recommend any of the results: only use a playlist you have the right to watch.</p>'),
 q('alert','My link doesn’t work. What should I check?','<ul class="bullet-list"><li>Copy the whole link again. It should start with <code>http://</code> or <code>https://</code>.</li><li>Open the link in Safari: if it doesn’t load there, the server is down or the link has expired. Contact your provider.</li><li>For Xtream, check the server address, including the port, and your username and password.</li><li>Large playlists can take a little while to load. Keep the app open until it finishes.</li></ul>'),
 q('list','Can I add more than one playlist?','<p>Yes. Add as many as you like, then switch between them on Home. To rename or delete a playlist, open <strong>Manage your playlists</strong>. Deleting a playlist removes it and its channels from your iPhone.</p>'),
]),
('carplay','Watching on CarPlay',[
 q('car','How do I watch on my car screen?','<ol class="steps"><li>Plug in your iPhone or connect to CarPlay wirelessly.</li><li>Open Car TV Player on your car’s CarPlay display.</li><li>Pick a channel on your iPhone or in the car and start watching.</li></ol>'),
 q('pause','Why does the video stop when the car moves?','<p>For your safety, video on the car screen is only available while you’re parked. As soon as the car starts moving, the picture is hidden and a reminder appears. It comes back when you stop.</p>'),
 q('pin','Why does the app ask for my location?','<p>The app uses your location only to tell whether the car is moving, so it can hide video while you drive. Your location is used on your iPhone and is never stored or sent to us.</p>'),
 q('phone','Can I watch on my iPhone instead?','<p>Yes. Any channel plays on your iPhone, in portrait or full screen. Please don’t watch while you’re driving.</p>'),
]),
('playback','Playback',[
 q('play','A channel won’t play. What can I do?','<ul class="bullet-list"><li>Try another channel. If only some channels fail, the stream may be offline on your provider’s side.</li><li>Check your mobile data or Wi‑Fi connection.</li><li>Tap <strong>Try Again</strong> on the error message.</li><li>If nothing plays, your playlist may have expired. Contact your provider.</li></ul>'),
 q('wifi','The video keeps buffering.','<p>Streams need a steady connection. Move to a spot with better signal, close apps that use a lot of data, or try the channel again later. Some providers limit how many devices can watch at the same time.</p>'),
]),
('privacy','Privacy & support',[
 q('lock','Do you see my playlists or passwords?','<p>No. Playlist links and Xtream login details are stored only on your iPhone. They are sent only to the server they belong to, when the app loads your channels.</p>'),
 q('trash','How do I delete my data?','<p>Delete a playlist in <strong>Manage your playlists</strong>, or delete the app to remove everything it stored on your iPhone.</p>'),
 q('mail','How do I contact you?','<p>Open <strong>Settings → Contact Support</strong> in the app, or email <a href="mailto:'+MAIL+'">'+MAIL+'</a>. We can’t help with your provider’s account, channels or billing.</p>'),
]),
]
n=len(groups)
toc=''.join(f'<a class="toc-link" href="#{gid}"><span>{gt}</span><span>{i+1:02d}</span></a>' for i,(gid,gt,_) in enumerate(groups))
secs=''.join(f'''          <section id="{gid}" class="faq-group">
            <div class="faq-group-head"><span class="eyebrow">{gt}</span><span class="section-num">{i+1:02d} / {n:02d}</span></div>
            <div class="faq-list">
{chr(10).join(items)}
            </div>
          </section>
''' for i,(gid,gt,items) in enumerate(groups))
page('faq.html','FAQ','Answers about adding playlists, watching on CarPlay and playback in Car TV Player.','faq',f'''      <div class="editorial-split">
        <aside class="editorial-aside">
          <span class="eyebrow">Knowledge Base · 01</span>
          <h1 class="display-title display-title--sub">Frequently asked questions</h1>
          <p class="hero-intro">Quick answers about adding playlists, watching on CarPlay and fixing playback.</p>
          <nav class="aside-toc" aria-label="FAQ sections">{toc}</nav>
        </aside>
        <div class="editorial-flow">
{secs}        </div>
      </div>

{contact("Tell us your iPhone model, iOS version and what you were trying to do. We can’t help with your provider’s account or channels.")}''')

# ---------- policy pages ----------
def cards(items):
    n=len(items)
    return ''.join(f'''            <article class="glass-card policy-card" id="s{i+1}">
              <div class="policy-card-head"><h2 class="policy-title">{t}</h2><span class="section-num">{i+1:02d} / {n:02d}</span></div>
              <div class="policy-body">{b}</div>
            </article>
''' for i,(t,b) in enumerate(items))

def legal(fname,meta,title,intro,summary_title,bullets,items,ctext,desc):
    bl=''.join(f'<li>{b}</li>' for b in bullets)
    page(fname,title,desc,fname[:-5],f'''      <div class="editorial-split">
        <aside class="editorial-aside">
          <span class="eyebrow">{meta}</span>
          <h1 class="display-title display-title--sub">{title}</h1>
          <p class="effective-date">Effective date: December 9, 2026</p>
          <p class="hero-intro">{intro}</p>
          <nav class="aside-toc" aria-label="Sections">{''.join(f'<a class="toc-link" href="#s{i+1}"><span>{t}</span><span>{i+1:02d}</span></a>' for i,(t,_) in enumerate(items))}</nav>
        </aside>
        <div class="editorial-flow">
          <section class="summary-card" aria-label="Summary">
            <span class="eyebrow">Overview</span>
            <h2 class="summary-title">{summary_title}</h2>
            <ul class="bullet-list">{bl}</ul>
          </section>
          <div class="policy-cards">
{cards(items)}          </div>
        </div>
      </div>

{contact(ctext)}''')

legal('privacy.html','Legal · 02','Privacy Policy',f'{APP} plays the playlists you add, on your iPhone and your car screen. We keep your data on your device.','The short version',[
 'There are no accounts, and we don’t collect your name, email or contact details.',
 'Your playlists and login details are <strong>stored only on your iPhone</strong>.',
 'Your location is used <strong>only on your iPhone</strong>, to hide video while the car is moving.',
 'There are <strong>no ads and no tracking</strong>, and we don’t sell or share your data.',
],[
 ('Information the app uses','<p><strong>Playlists you add.</strong> The M3U links, Xtream server addresses, usernames and passwords you enter, the names you give your playlists and the channel lists they load are saved on your iPhone so you can watch them again. They are sent only to the server they belong to, when the app loads your channels or plays a stream.</p><p><strong>Location.</strong> With your permission, the app reads your location while it’s open, only to know whether the car is moving. It uses this on your device to hide video while you drive, and does not store it or send it to us.</p><p><strong>App settings.</strong> Choices such as the playlist you last selected and your answers during setup are stored only on your iPhone.</p>'),
 ('Information we do not collect','<p>We don’t collect personal information, contacts, advertising identifiers or browsing history, and we don’t build a profile about you. We don’t sell or share data with advertisers or data brokers.</p>'),
 ('Streams and providers','<p>When you watch a channel, your iPhone connects directly to the server in your playlist. That provider can see your IP address and what you request, under their own privacy policy. We have no relationship with, and no control over, any playlist provider.</p>'),
 ('CarPlay','<p>When your iPhone is connected to CarPlay, the app shows your channels and video on the car’s display. The app doesn’t read or store information from your car, apart from whether it is moving, as described above.</p>'),
 ('Contacting support',f'<p>If you contact us from the app, your email app opens with a message you can review before sending. We use what you send only to answer you and fix the issue, and we delete it when it’s no longer needed. You can also write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>'),
 ('Children','<p>The app is not directed to children under 13 and does not knowingly collect personal information from anyone.</p>'),
 ('Your choices','<p>You can turn off Location access at any time in iPhone Settings → Privacy &amp; Security → Location Services. Video on the car screen then stays hidden, because the app can’t tell that you’re parked. Delete a playlist to remove it from your iPhone, or delete the app to remove everything it stored.</p>'),
 ('Changes','<p>If we change this policy, we’ll update this page and the effective date above.</p>'),
],'Questions about privacy or permissions? Send us an email and we’ll get back to you.','How Car TV Player handles your playlists, location and other data.')

legal('terms.html','Legal · 03','Terms of Use',f'Thank you for choosing {FULL}. The app plays M3U, Xtream and personal playlists that you add. Please read these terms before using it.','The short version',[
 f'{APP} is a <strong>media player only</strong>. It doesn’t host or provide any content.',
 'You are <strong>solely responsible</strong> for the playlists and streams you add.',
 'Only add content you have the legal right to access in your country.',
 'Video on the car screen is for use <strong>while parked</strong> only.',
],[
 ('Acceptance of terms',f'<p>By downloading or using {FULL} (the “app”), you agree to these terms. If you do not agree, do not use the app.</p>'),
 ('What this app is','<p>The app is a media player only. It does not host, store, distribute or transmit any audio or visual content. All playlists and streams are supplied by you through third‑party URLs in M3U, Xtream or personal file formats. The app works solely as a playback tool.</p><p>The app has no affiliation with any third‑party content provider, IPTV service or streaming platform, and accepts no responsibility for the legality, availability or accuracy of any content you access through your playlists.</p>'),
 ('Your responsibilities','<p>By using the app, you agree that:</p><ul class="bullet-list"><li>You are solely responsible for the playlists and stream URLs you import.</li><li>You will only import content you have the legal right to access.</li><li>You will make sure the content you access is legal in your country or region.</li><li>You have the right or permission to stream any content you access through the app.</li><li>You will not use the app to access, distribute or reproduce content that infringes copyright or other intellectual property rights.</li><li>You will not reverse‑engineer, copy, modify or create derivative versions of the app or its source code.</li><li>Any consequences of accessing content that infringes copyright or intellectual property rights are your sole responsibility.</li></ul>'),
 ('Driving safety','<p>Video on the car screen is meant for use only while the vehicle is parked, and the app hides it when the car is moving. Never watch video or operate the app in a way that distracts you while driving. Always follow traffic laws and pay attention to the road.</p>'),
 ('Disclaimer','<ul class="bullet-list"><li>The app does not offer, promote or associate with any third‑party content provider in any way.</li><li>You are responsible for supplying your own content.</li><li>We firmly disapprove of streaming, recording or redistributing copyrighted content without permission from the rights holder.</li><li>The app accepts no liability for any claim, loss or damage, direct or indirect, arising from third‑party content accessed through it.</li></ul>'),
 ('Copyright &amp; IP concerns',f'<p>We respect intellectual property rights. If you are a rights holder and believe content accessible through a user‑configured stream infringes your copyright, contact the stream provider directly: the app does not control or host that content.</p><p>For DMCA notices or IP‑related inquiries, contact <a href="mailto:{MAIL}">{MAIL}</a>. We will respond within 5 business days.</p>'),
 ('App updates and termination','<p>The app may be updated or discontinued at any time without notice. If the app is discontinued, your right to use it ends immediately and you should delete it from your device.</p>'),
 ('Changes to these terms','<p>These terms may be updated from time to time. Changes take effect when posted. Continuing to use the app after changes are posted means you accept the updated terms.</p><p>By downloading or continuing to use the app, you confirm that you have read and accepted these terms and agree to use it in compliance with all applicable laws.</p>'),
],'Questions about these terms? Send us an email and we’ll get back to you.','Terms of use for Car TV Player: a media player for your own playlists.')

open(os.path.join(OUT,'README.md'),'w').write(f'''# {APP} help & legal

Help center, FAQ, Privacy Policy and Terms of Use for the {FULL} iOS app, hosted with GitHub Pages.

- https://dohiep990507.github.io/cartv-legal/
- https://dohiep990507.github.io/cartv-legal/faq.html: Settings → FAQ (`AppEnvironmentValues.faqURL`)
- https://dohiep990507.github.io/cartv-legal/privacy.html: Settings → Privacy policy (`privacyURL`)
- https://dohiep990507.github.io/cartv-legal/terms.html: every Terms of Use link (`AppLinks.terms`)

## Editing

The pages are generated: edit the text in `build.py`, then run `python3 build.py` and commit. Styles live in `style.css`.

- Each page stands alone (no page tabs), because the app opens one page at a time in its in-app browser.
- Design: the app's OLED system (black canvas, #141416 surfaces, #242428 borders, #FF9900 brand, Figtree). Layout follows the TV Cast help site.
- Figtree is self-hosted (`fonts/figtree-latin.woff2`, SIL OFL) and preloaded. Don't go back to a Google Fonts `@import`: it chains two extra domains before the first paint.
- The DMCA contact must match the bundled `terms-of-use.html` in the app.
''')
print('ok')
