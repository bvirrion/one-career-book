import requests,re,sys,time
for i in range(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])):
    try:
        r=requests.get(f'https://irshad.hrdf.org.sa/en/careers/search-job/{i}',headers={'User-Agent':'book-research-reader/1.0'},timeout=25)
        m=re.search(r'\\"title\\":\\"([^"]+?)\\",\\"description\\":\\"(.*?)\\",\\"customCategoryId\\":(\d+),\\"customCategoryTitle\\":\\"([^"\\]+)',r.text)
        print(i,m and (m[1],m[4])); open(f'sa/{i}.raw','w').write(r.text)
    except Exception as e: print(i,'ERR',str(e)[:60])
    time.sleep(.4)
