import sys,re
t=sys.stdin.read(); s=sys.argv[1]
f=lambda k:(re.search(k+r'\)[^|]*\| R\$ ([\d.]+)',t) or [0,'?'])[1]
print(s,'|',(re.search(r'([\d.]+) registros',t) or [0,'?'])[1],(re.search(r'Refer[^:]*: (\S+)',t) or [0,'?'])[1],'CBO',(re.search(r'CBO: (\d+)',t) or [0,'?'])[1],'|',*[k+' '+f(k) for k in('P10','P25','P50','P75','P90')])
