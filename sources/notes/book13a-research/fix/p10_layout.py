import sys; sys.path.insert(0,'sources/notes/run-9-14-tools')
from lib13a import *
S('interior-designer'); para('The American examination.',None); w(' Part of the exam is drawn by hand on paper.',''); w(' Student membership of a professional body and competitions are the usual ways to meet employers.','')
S('animator'); para('Spain.',None); para('Portugal.',None); para('Brazil and Indonesia.',None)
S('motion-graphics-designer'); para('India.',None); para('Netherlands.',None); w('; moving images are welcome but not required','')
S('painter-and-fine-artist'); w(' The national test CUET counts for the other half.',''); w('The degree in painting in Lisbon has 50 places. The last person admitted had 165.8 points out of 200. In Delhi','In Delhi'); w('\\paragraph{Portugal and India.}','\\paragraph{India.}'); w(' The Studio Museum in Harlem, New York, takes three artists a year.',''); w('Grants are chosen in the same way, by a jury that looks at pictures.','Juries choose grants in the same way.')
S('ceramicist'); t=e._get(); a=t.rindex('\\paragraph{Teaching.}'); b=t.index('\n',t.index('% ledger:',a)); e._put(t[:a]+t[b+1:].lstrip('\n'))
S('piano-tuner'); r('important. \\item','important.\n\\item')
done()
