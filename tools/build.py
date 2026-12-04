import json, re, html, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from strings import S, LANGS, NAMES
OUT = os.path.join(HERE, '..') + '/'
def fix(v): return re.sub(r'&(?=\s)', '&amp;', v)
dic = {l: {k: fix(v[l]) for k, v in S.items()} for l in LANGS}
for l in LANGS:
    assert len(dic[l]) == len(S)
open(OUT + 'assets/i18n.js', 'w').write('window.NOTCHIFY_I18N=' + json.dumps(dic, ensure_ascii=False, separators=(',', ':')) + ';\n')
nav = open(os.path.join(HERE, 'templates', 'nav.html')).read().replace('%%OPTIONS%%', ''.join(f'<option value="{l}"{" selected" if l=="fr" else ""}>{NAMES[l]}</option>' for l in LANGS))
foot = open(os.path.join(HERE, 'templates', 'footer.html')).read()
scripts = '<script src="assets/i18n.js"></script>\n  <script src="assets/i18n-runtime.js"></script>'
for tpl, out in [('index.tpl.html', 'index.html'), ('privacy.tpl.html', 'privacy.html'), ('support.tpl.html', 'support.html')]:
    s = open(os.path.join(HERE, 'templates', tpl)).read().replace('%%NAV%%', nav).replace('%%FOOTER%%', foot).replace('%%SCRIPTS%%', scripts)
    def sub(m):
        key = m.group(1)
        if key not in S: raise KeyError(key)
        return dic['fr'][key]
    # attributes: escape quotes
    s = re.sub(r'(\w[\w-]*)="\{\{([\w.]+)\}\}"', lambda m: f'{m.group(1)}="{html.escape(S[m.group(2)]["fr"], quote=True)}"', s)
    s = re.sub(r'\{\{([\w.]+)\}\}', sub, s)
    assert '{{' not in s and '%%' not in s, out
    open(OUT + out, 'w').write(s)
# report unused keys
used = set()
for tpl in ['index.tpl.html','privacy.tpl.html','support.tpl.html','nav.html','footer.html']:
    used |= set(re.findall(r'[\{"]{1,2}([a-zA-Z]+\.[\w.]+)[\}"]', open(os.path.join(HERE, 'templates', tpl)).read()))
print('unused:', sorted(set(S) - used))
