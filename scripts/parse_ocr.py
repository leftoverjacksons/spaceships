import re, json, sys
from datetime import datetime
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
date_re = re.compile(r'^(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})\s*$|^([A-Z][a-z]{2}) (\d{1,2})\s*$')
handle_re = re.compile(r'^@(\w+)\s*$')
MON = {m:i for i,m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),1)}
starts = []
for i in range(1, len(lines)-1):
    h = handle_re.match(lines[i].strip()); d = date_re.match(lines[i+1].strip())
    if h and d: starts.append(i)
junk = {'Load more','Load newest','•'}
out = []
for k, i in enumerate(starts):
    end = starts[k+1]-1 if k+1 < len(starts) else len(lines)
    name = lines[i-1].strip()
    handle = handle_re.match(lines[i].strip()).group(1)
    d = date_re.match(lines[i+1].strip())
    if d.group(1): day, mon, yr = int(d.group(1)), d.group(2), int(d.group(3))
    else: mon, day, yr = d.group(4), int(d.group(5)), 2026
    try: iso = datetime(yr, MON[mon], day).date().isoformat()
    except Exception: iso = None
    body = [l.strip() for l in lines[i+2:end] if l.strip() and l.strip() not in junk]
    retweet = name.endswith(' retweeted')
    author = handle
    reply_to = None
    if body and body[0].startswith('Replying to'):
        reply_to = body[0][len('Replying to '):]; body = body[1:]
    # detect retweet: previous-previous line holds "X retweeted"
    if i >= 2 and lines[i-2].strip().endswith('retweeted'): retweet = True
    text = ' '.join(body)
    text = re.sub(r'\s+', ' ', text).strip()
    out.append(dict(id=len(out)+1, author=author, name=name.replace(' retweeted',''), date=iso,
        date_raw=lines[i+1].strip(), reply_to=reply_to, retweet=(author.upper()!='TMBSPACESHIPS'),
        text=text, line=i+1))
json.dump(out, open(sys.argv[2],'w'), ensure_ascii=False)
from collections import Counter
print(len(out), Counter(t['author'].upper()=='TMBSPACESHIPS' for t in out))
print(Counter((t['date'] or '?')[:4] for t in out))
print(sum(1 for t in out if not t['text']), 'empty')
