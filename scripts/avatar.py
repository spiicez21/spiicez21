"""Fetch the GitHub avatar and embed it inside the pixel window frame (assets/avatar.svg)."""
import base64, urllib.request
URL = "https://avatars.githubusercontent.com/u/102886591?s=200&v=4"
data = urllib.request.urlopen(URL, timeout=30).read()
b64 = base64.b64encode(data).decode()
S = 4; w = h = 56; W, H = w*S, h*S
DARK, FRAME, BAR, LIGHT, BTN = "#1e2a44", "#5b7fa6", "#6f93b8", "#dfe9f5", "#9fb0a8"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" shape-rendering="crispEdges">
<style>.sc{{animation:sc 4s steps(8) infinite}}@keyframes sc{{from{{transform:translateY(0)}}to{{transform:translateY({8*S}px)}}}}</style>
<rect width="{W}" height="{H}" fill="{DARK}"/>
<rect x="{S}" y="{S}" width="{W-2*S}" height="{H-2*S}" fill="{FRAME}"/>
<rect x="{S}" y="{S}" width="{W-2*S}" height="{11*S}" fill="{BAR}"/>
<rect x="{4*S}" y="{3*S}" width="{5*S}" height="{7*S}" fill="{LIGHT}"/><rect x="{7*S}" y="{3*S}" width="{2*S}" height="{2*S}" fill="{BAR}"/>
<text x="{12*S}" y="{9*S}" style="font-family:'Courier New',monospace;font-weight:bold;font-size:{7*S}px;fill:{LIGHT};letter-spacing:{S//2}px">PFP.PNG</text>
<rect x="{(w-10)*S}" y="{2*S}" width="{8*S}" height="{8*S}" fill="{BTN}"/>
<g fill="{DARK}">{"".join(f'<rect x="{(w-8+k)*S}" y="{(4+k)*S}" width="{S}" height="{S}"/><rect x="{(w-5-k)*S}" y="{(4+k)*S}" width="{S}" height="{S}"/>' for k in range(4))}</g>
<rect x="{3*S}" y="{13*S}" width="{W-6*S}" height="{H-16*S}" fill="{DARK}"/>
<image x="{4*S}" y="{14*S}" width="{W-8*S}" height="{H-18*S}" preserveAspectRatio="xMidYMid slice" href="data:image/png;base64,{b64}" xlink:href="data:image/png;base64,{b64}"/>
<g opacity=".08">{"".join(f'<rect x="{4*S}" y="{(14+k*2)*S}" width="{W-8*S}" height="{S}" fill="#000"/>' for k in range(19))}</g>
<rect class="sc" x="{4*S}" y="{14*S}" width="{W-8*S}" height="{S}" fill="#fff" opacity=".08"/>
</svg>'''
open("assets/avatar.svg", "w").write(svg)
print("avatar.svg updated")
