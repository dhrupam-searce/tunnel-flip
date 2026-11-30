"""Builds two single-file versions of index.html:
  dist/tunnel-flip.html  - every vendor script inlined, fully offline, opens from file://
  dist/artifact.html     - page fragment for publishing (libraries from public CDNs)
"""
import re, pathlib
root = pathlib.Path(__file__).parent
src = (root / "index.html").read_text()
CDN = {
    "three.min.js": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",
    "qrcode.js": "https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js",
    "CopyShader.js": "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/shaders/CopyShader.js",
    "LuminosityHighPassShader.js": "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/shaders/LuminosityHighPassShader.js",
}
tag = re.compile(r'<script src="vendor/([^"]+)"></script>')
names = tag.findall(src)
assert names and names[0] == "three.min.js", names

def inline(m):
    code = (root / "vendor" / m.group(1)).read_text().replace("</script", "<\\/script")
    return "<script>" + code + "</script>"

def cdn(m):
    n = m.group(1)
    url = CDN.get(n, "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/postprocessing/" + n)
    return '<script src="%s"></script>' % url

(root / "dist").mkdir(exist_ok=True)
(root / "dist/tunnel-flip.html").write_text(tag.sub(inline, src))
title = re.search(r"<title>.*?</title>", src, re.S).group(0)
style = re.search(r"<style>.*?</style>", src, re.S).group(0)
body = re.search(r"<body>(.*)</body>", src, re.S).group(1)
(root / "dist/artifact.html").write_text(title + "\n" + style + "\n" + tag.sub(cdn, body))
print("built dist/tunnel-flip.html and dist/artifact.html with", len(names), "scripts")
