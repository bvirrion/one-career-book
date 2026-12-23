from ed import ed
import re
f='c50.py'; t=open(f).read()
t='\n'.join(l for l in t.split('\n') if not l.startswith(("s('NL-MAG-TEC'","s('NL-MAG-WB'","r('nl-wb'"))); open(f,'w').write(t)
ed(f,[("In the Netherlands most vacancies concern polluted ground. Before houses or a dyke are built, somebody has to look up what once stood on the site, have the ground bored and judge the results. Old bombs are part of the search.\",'soils:nl-wb, soils:nl-tauw'","At a Dutch engineering firm the work is about polluted ground. First comes a study of the site's past, then the investigation of the soil, then a plan for cleaning it up or for moving the earth. The clients are cities, provinces, industry and the owners of cables and pipes.\",'soils:nl-tauw'"),
("degree in chemistry, earth science, soil science or civil engineering; plans for cleaning up polluted ground'","degree in chemistry, earth science, soil science or civil engineering; preliminary studies, soil and clean-up studies, plans for moving earth; clients: councils, water authorities, provinces, utilities, industry'")])
