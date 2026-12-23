"""tab.py <html> <regex> : print every html table whose text matches, rows on one line each."""
import sys,re,html
s=open(sys.argv[1],errors='replace').read()
for t in re.findall(r'(?is)<table.*?</table>',s):
    rows=[[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',c))).strip() for c in re.findall(r'(?is)<t[dh]\b.*?</t[dh]>',r)] for r in re.findall(r'(?is)<tr.*?</tr>',t)]
    if re.search(sys.argv[2],str(rows),re.I): print('\n'.join(' | '.join(r) for r in rows)); print('--')
