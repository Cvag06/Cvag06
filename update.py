import os, json, urllib.request, datetime, html, time, urllib.error
from pathlib import Path
USER='cvag06'
BIRTHDAY = os.environ.get('BIRTHDAY', '') # GitHub Actions secret
ART="                                .:xxxxxxxx:.\n                             .xxxxxxxxxxxxxxxx.\n                            :xxxxxxxxxxxxxxxxxxx:.\n                           .xxxxxxxxxxxxxxxxxxxxxxx:\n                          :xxxxxxxxxxxxxxxxxxxxxxxxx:\n                          xxxxxxxxxxxxxxxxxxxxxxxxxxX:\n                          xxx:::xxxxxxxx::::xxxxxxxxx:\n                         .xx:   ::xxxxx:     :xxxxxxxx\n                         :xx  x.  xxxx:  xx.  xxxxxxxx\n                         :xx xxx  xxxx: xxxx  :xxxxxxx\n                         'xx 'xx  xxxx:. xx'  xxxxxxxx\n                          xx ::::::xx:::::.   xxxxxxxx\n                          xx:::::.::::.:::::::xxxxxxxx\n                          :x'::::'::::':::::':xxxxxxxxx.\n                          :xx.::::::::::::'   xxxxxxxxxx\n                          :xx: '::::::::'     :xxxxxxxxxx.\n                         .xx     '::::'        'xxxxxxxxxx.\n                       .xxxx                     'xxxxxxxxx.\n                     .xxxx                         'xxxxxxxxx.\n                   .xxxxx:                          xxxxxxxxxx.\n                  .xxxxx:'                          xxxxxxxxxxx.\n                 .xxxxxx:::.           .       ..:::_xxxxxxxxxxx:.\n                .xxxxxxx''      ':::''            ''::xxxxxxxxxxxx.\n                xxxxxx            :                  '::xxxxxxxxxxxx\n               :xxxx:'            :                    'xxxxxxxxxxxx:\n              .xxxxx              :                     ::xxxxxxxxxxxx\n              xxxx:'                                    ::xxxxxxxxxxxx\n              xxxx               .                      ::xxxxxxxxxxxx.\n          .:xxxxxx               :                      ::xxxxxxxxxxxx::\n          xxxxxxxx               :                      ::xxxxxxxxxxxxx:\n          xxxxxxxx               :                      ::xxxxxxxxxxxxx:\n          ':xxxxxx               '                      ::xxxxxxxxxxxx:'\n            .:. xx:.                                   .:xxxxxxxxxxxxx'\n          ::::::.'xx:.            :                  .:: xxxxxxxxxxx':\n  .:::::::::::::::.'xxxx.                            ::::'xxxxxxxx':::.\n  ::::::::::::::::::.'xxxxx                          :::::.'.xx.'::::::.\n  ::::::::::::::::::::.'xxxx:.                       :::::::.'':::::::::\n  ':::::::::::::::::::::.'xx:'                     .'::::::::::::::::::::..\n    :::::::::::::::::::::.'xx                    .:: :::::::::::::::::::::::\n  .:::::::::::::::::::::::. xx               .::xxxx :::::::::::::::::::::::\n  :::::::::::::::::::::::::.'xxx..        .::xxxxxxx ::::::::::::::::::::'\n  '::::::::::::::::::::::::: xxxxxxxxxxxxxxxxxxxxxxx :::::::::::::::::'\n    '::::::::::::::::::::::: xxxxxxxxxxxxxxxxxxxxxxx :::::::::::::::'\n        ':::::::::::::::::::_xxxxxx::'''::xxxxxxxxxx '::::::::::::'\n             '':.::::::::::'                        `._'::::::'' "
GLYPHS={"'": 'M702 1493V938H528V1493Z', '.': 'M489 305H741V0H489Z', ':': 'M489 1063H741V760H489ZM489 305H741V0H489Z', 'X': 'M86 1493H303L631 930L965 1493H1182L735 791L1214 0H997L631 643L236 0H18L518 791Z', '_': 'M1233 -403V-483H0V-403Z', '`': 'M477 1638 758 1262H604L279 1638Z', 'x': 'M1118 1120 717 584 1157 0H944L616 449L289 0H76L516 584L115 1120H319L616 715L911 1120Z'}
# Source: https://asciiart.website/art/2098
def fetch(path):
    headers={'Accept':'application/vnd.github+json','User-Agent':'profile-fastfetch'}
    if os.getenv('GITHUB_TOKEN'): headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    request = urllib.request.Request(
    'https://api.github.com' + path,
    headers=headers
)
with urllib.request.urlopen(request, timeout=30) as r:
    return json.load(r)
def generate(stats):
    age='20 years' if os.getenv('PREVIEW')=='1' else 'Not set'
    if BIRTHDAY:
        b=datetime.date.fromisoformat(BIRTHDAY); t=datetime.datetime.now(datetime.timezone.utc).date(); age=str(t.year-b.year-((t.month,t.day)<(b.month,b.day)))+' years'
    esc=html.escape
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="650" viewBox="0 0 1050 650" role="img" aria-label="cvag06 Fastfetch profile"><rect width="1050" height="650" rx="12" fill="#0d1117"/><rect x="0.5" y="0.5" width="1049" height="649" rx="12" fill="none" stroke="#30363d"/><g font-family="monospace" xml:space="preserve">']
    def txt(x,y,s,color='#c9d1d9',size=16): out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}">{esc(str(s))}</text>')
    txt(24,34,'cvag06@cachyos:~$','#7ee787')
  
    for i,ch in enumerate('fastfetch'):
        out.append(f'<text x="{205+i*9.64:.2f}" y="34" fill="#c9d1d9" font-size="16">{ch}<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{(i+1)*0.08:.2f};{(i+1)*0.08:.2f};1" dur="1s" calcMode="discrete" fill="freeze"/></text>')
    out.append('<g transform="translate(0 45)"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.85;0.85;1" dur="1s" calcMode="discrete" fill="freeze"/>')

    out.append('<g fill="#a5b0bd">')
    for row,line in enumerate(ART.splitlines()):
        for col,char in enumerate(line):
            if char in GLYPHS:
                x0=18+col*5.75
                y0=65+row*10.0
                out.append(f'<path transform="translate({x0:.3f} {y0:.3f}) scale(0.00468 -0.00468)" d="{GLYPHS[char]}"/>')
    out.append('</g>')
    x=480
    txt(x,76,'cvag06@github','#79c0ff',22)
    out.append('<path d="M480 92H1020 M480 302H1020" stroke="#30363d"/>')
    rows=[('OS','CachyOS'),('Age',age),('Editor','VS Code, IntelliJ'),('Languages','Python, Rust, C++, TS, Java'),('Interests','Gaming, Networking, Programming')]
    for i,(k,v) in enumerate(rows):
        txt(x,128+i*34,k,'#79c0ff'); txt(620,128+i*34,v)
    txt(x,333,'GitHub stats','#79c0ff',19)
    for i,(k,v) in enumerate(stats.items()):
        txt(x,365+i*32,k,'#79c0ff'); txt(620,365+i*32,v)
    for i,c in enumerate(['#484f58','#ff7b72','#7ee787','#e3b341','#79c0ff','#d2a8ff','#76e3ea','#f0f6fc']): out.append(f'<rect x="{x+i*28}" y="520" width="24" height="15" rx="2" fill="{c}"/>')
    out.append('</g>')
    out.append('<g><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.9;0.9;1" dur="1s" calcMode="discrete" fill="freeze"/>')
    txt(24,625,'cvag06@cachyos:~$','#7ee787')
    out.append('<rect x="205" y="611" width="9" height="17" fill="#c9d1d9"><animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')
    out.append('</g></svg>'); Path(__file__).with_name('fastfetch.svg').write_text('\n'.join(out),encoding='utf-8')

def contribution_stats(repos):
    commits = added = deleted = 0
    lines_available = True
    for repo in repos:
        if repo['fork'] or repo.get('size', 0) == 0:
            continue
        path = '/repos/' + repo['full_name'] + '/stats/contributors'
        data = None
        for attempt in range(7):
            try:
                result = fetch(path)
                if isinstance(result, list):
                    data = result
                    break
            except (urllib.error.HTTPError, json.JSONDecodeError):
                pass
            time.sleep(2 ** attempt)
        if data is None:
            raise RuntimeError('Contributor statistics unavailable for ' + repo['full_name'])
        for contributor in data:
            if (contributor.get('author') or {}).get('login','').lower() == USER.lower():
                commits += contributor['total']
                for week in contributor['weeks']:
                    added += week['a']; deleted += week['d']
                if contributor['total'] and not any(w['a'] or w['d'] for w in contributor['weeks']):
                    lines_available = False
    return f'{commits:,}', f'{added:,} added / {deleted:,} deleted' if lines_available else 'Unavailable'

if __name__=='__main__':
    if os.getenv('PREVIEW')=='1':
        generate(dict.fromkeys(['Repos','Stars','Followers','Commits','Lines of code'], 'Pending update'))
    else:
        profile=fetch('/users/'+USER); stars=0; page=1; all_repos=[]
        while True:
            repos=fetch(f'/users/{USER}/repos?per_page=100&page={page}&type=owner')
            all_repos.extend(repos)
            stars+=sum(r['stargazers_count'] for r in repos)
            if len(repos)<100: break
            page+=1
        commits, lines = contribution_stats(all_repos)
        generate({'Repos':profile['public_repos'],'Stars':stars,'Followers':profile['followers'],'Commits':commits,'Lines of code':lines})
