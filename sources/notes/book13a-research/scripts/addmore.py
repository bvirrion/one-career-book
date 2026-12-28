"""addmore.py slug < rows : (re)writes specs/more/<slug>.py, a python list of extra ledger rows; read by more11.MORE"""
import sys,os
os.makedirs('more',exist_ok=True); t=sys.stdin.read(); eval('['+t+']'); open('more/%s.py'%sys.argv[1],'w').write('['+t+']\n')
