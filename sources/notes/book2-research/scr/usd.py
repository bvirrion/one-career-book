import csv,sys
for r in csv.reader(open(f'figdata/out/{sys.argv[1]}_usd.csv')): print(' '.join(r))
