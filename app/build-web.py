# Turns the Claude artifact (claude-version.html) into the standalone web app (index.html) for GitHub Pages:
# it adds the home-screen app tags (icon, manifest, app name) to the page's <head>.
# Run it from inside this app/ folder: python3 build-web.py
s = open('claude-version.html').read()
tags = '''<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Pebbles">
<meta name="theme-color" content="#D0D9F5">
<link rel="manifest" href="manifest.webmanifest?v=5">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=5">
<link rel="icon" type="image/png" href="icon-192.png?v=5">
'''
v = s.index('<meta name=viewport'); k = s.index('>', v) + 1   # after the charset and viewport tags
s = s[:k] + tags + s[k:]
s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">', '', 1)
open('index.html', 'w').write(s)
