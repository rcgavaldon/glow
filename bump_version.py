"""Run before every push: stamps a new version into seller/order/hub + version.json.
Open pages check version.json and reload themselves when it changes (12/3/26)."""
import re, json, time, os
D = os.path.dirname(os.path.abspath(__file__))
V = time.strftime('%Y%m%d-%H%M%S')
for f in ('seller.html', 'order.html', 'hub.html'):
    p = os.path.join(D, f); s = open(p, encoding='utf-8').read()
    s2, n = re.subn(r"const BUILD='[^']*';", f"const BUILD='{V}';", s)
    assert n == 1, f + ': BUILD line not found'
    open(p, 'w', encoding='utf-8', newline='').write(s2)
json.dump({'v': V}, open(os.path.join(D, 'version.json'), 'w'))
print('version', V)
