import base64, io
from html import escape
from PIL import Image, ImageOps   # pip install pillow

# pixelate the photo
img = ImageOps.exif_transpose(Image.open("photo.png")).convert("RGB")
img = ImageOps.fit(img, (440, 450))
img = img.resize((88, 90), Image.LANCZOS).quantize(64).convert("RGB")
img = img.resize((440, 450), Image.NEAREST)
buf = io.BytesIO()
img.save(buf, "PNG")
photo = base64.b64encode(buf.getvalue()).decode()

# your details: (key, value), or a string for a section title
rows = [
    ("Role", "Software Developer"),
    ("Education", "B.Tech CSE, Asansol Engg College '28"),
    "Tech Stack",
    ("Languages", "C,C++, JavaScript, TypeScript, python,SQL"),
    ("Frontend", "React, Next.js, Tailwind CSS"),
    ("Backend", "Node.js, Express.js,fastapi"),
    ("ML & GenAi","PyTorch, Hugging face"),
    ("Cloud & Mlops","GIT, Github, Docker, Postman"),
    "Projects",
    ("CodeCraft", "Real-time collaborative IDE"),
    ("Redis", "Database  in C++"),
    ("Cpu Scheduler","Implementing OS Concept in C++"),
    ("Mental Health Prediction","Predict the Strees level "),
    "Competitive Programming",
    ("LeetCode", "~800 solved"),
    ("Contest rating", "~1800+"),
    ("Codeforces","~500+ solved"),
    ("Contest rating", "~1400+"),
    ("CodeChef","~200 solved"),
    ("Contest rating","~2*"),
    "Contact",
    ("LeetCode", "Roshan9421"),
    ("CodeFoces","Roshan9421"),
    ("Codechef","roshan_9421"),
    ("GitHub", "RoshanKumar9421"),
    ("Email", "yadavroshankumar8271@gmail.com"),
    ("Twitter","cseroshan2028"),
    ("Linkdin","https://www.linkedin.com/in/roshankumaryadav-/"),
]

WIDTH = 52  # characters per line

def text(y, parts):
    spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in parts)
    return (f'<text x="480" y="{y}" textLength="425" '
            f'xml:space="preserve">{spans}</text>')

y = 68
out = [text(y, [("RoshanKumar9421@github ", "#3fb950"), ("-" * (WIDTH - 14), "#484f58")])]
for r in rows:
    if isinstance(r, str):
        y += 32
        out.append(text(y, [(f"- {r} ", "#d29922"),
                            ("-" * (WIDTH - len(r) - 3), "#484f58")]))
    else:
        y += 18
        k, v = r
        dots = "." * max(2, WIDTH - len(k) - len(v) - 5)
        out.append(text(y, [(f". {k}: ", "#58a6ff"),
                            (dots + " ", "#484f58"), (v, "#c9d1d9")]))

H = max(y + 25, 510)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="930" height="{H}" viewBox="0 0 930 {H}">
<rect width="930" height="{H}" rx="10" fill="#0d1117" stroke="#30363d"/>
<circle cx="24" cy="20" r="6" fill="#ff5f56"/>
<circle cx="44" cy="20" r="6" fill="#ffbd2e"/>
<circle cx="64" cy="20" r="6" fill="#27c93f"/>
<g font-family="Consolas, Menlo, monospace" font-size="13.5">
<text x="465" y="25" text-anchor="middle" fill="#8b949e">roshan@aec: ~</text>
<image x="15" y="45" width="440" height="450" href="data:image/png;base64,{photo}"/>
{"".join(out)}
</g>
</svg>'''

open("profile.svg", "w", encoding="utf-8").write(svg)