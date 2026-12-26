import json, re, subprocess
from pathlib import Path

def fetch(url):
    return subprocess.check_output(['curl','-fsSL','--retry','3',url]).decode()

api = 'https://api.github.com/'
user = json.loads(fetch(api+'users/mash-alt'))
search = json.loads(fetch(api+'search/commits?q=author:mash-alt&per_page=1'))
calendar = fetch('https://github.com/users/mash-alt/contributions')
days = sorted(re.findall(r'data-date="([\d-]+)"[^>]*data-level="([0-4])"', calendar))
counts = re.findall(r'>(No|[\d,]+) contributions? on ',calendar)
assert len(days) == len(counts) >= 350 and not search['incomplete_results']
total = sum(int(n.replace(',','')) for n in counts if n != 'No')
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 286">
<rect width="920" height="286" rx="20" fill="#101526"/>
<style>text{font-family:monospace;fill:#b9c6e5;font-size:16px}.value{font:bold 36px sans-serif;fill:#fff}
@media(prefers-reduced-motion:no-preference){.lit{animation:pulse 6s infinite}@keyframes pulse{5%{fill:#fff}14%{}}}</style>''']
for i,(label,value) in enumerate([('Contributions',total),('Indexed commits',search['total_count']),('Public repos',user['public_repos']),('Followers',user['followers'])]):
    x = 36+220*i
    svg.append(f'<text class="value" x="{x}" y="56">{value:,}</text><text x="{x}" y="82">{label}</text>')
for i,(_,level) in enumerate(days):
    x,y = divmod(i,7)
    color = ['#252e46','#374887','#576be1','#799cff','#57edce'][int(level)]
    effect = f'class="lit" style="animation-delay:{x*.07}s"' if level!='0' else ''
    svg.append(f'<rect x="{36+x*16}" y="{108+y*16}" width="13" height="13" rx="3" fill="{color}" {effect}/>')
svg.append(f'<text x="36" y="256">Contribution calendar  /  {days[0][0]} to {days[-1][0]}</text></svg>')
Path('assets/activity.svg').write_text('\n'.join(svg))
print(total,search['total_count'],days[-1])
