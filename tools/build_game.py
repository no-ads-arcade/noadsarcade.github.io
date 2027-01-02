"""Turn a game page made in Claude into a standalone, installable page.
Usage: python3 tools/build_game.py SOURCE.html laser-legion "Laser Legion" "#123c42" "Description"
"""
import re, sys, pathlib
src, slug, name, color, desc = sys.argv[1:6]
s = pathlib.Path(src).read_text()
s = re.sub(r'<title>.*?</title>\n?', '', s, count=1)
# a source may be a whole document: keep only what goes inside the new page
s = re.sub(r'(?i)<!doctype[^>]*>|</?(?:html|head|body)(?:\s[^>]*)?>', '', s)
s = re.sub(r'<meta (?:charset|name="viewport")[^>]*>\n?', '', s)
s = s.replace('"Lilita One"', 'Anton').replace('Nunito,', '')
s = re.sub(r'<meta name="claude:[^>]*>\n?', '', s)
s = re.sub(r'<link href="https://fonts\.googleapis[^>]*>\n?', '', s)
s = s.replace('"Saira Condensed"', 'Anton').replace('Saira,', '')
head = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{name}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="{color}">
<meta name="apple-mobile-web-app-title" content="{name}">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta property="og:title" content="{name}">
<meta property="og:description" content="{desc}">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<style>@font-face{{font-family:Anton;src:url(../fonts/Anton-Regular.ttf);font-weight:100 900;font-display:swap}}body{{margin:0}}[hidden]{{display:none!important}}</style>
</head>
<body>
'''
tail = '''
<script>if('serviceWorker' in navigator&&isSecureContext)navigator.serviceWorker.register('../sw.js').catch(()=>{});</script>
</body>
</html>
'''
pathlib.Path(slug, 'index.html').write_text(head + s + tail)
print('built', slug)
