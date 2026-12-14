import argparse
import numpy as np
from rag import pages,chunks,embed,index,retrieve,generate,answer
p=argparse.ArgumentParser();p.add_argument('step',type=int,choices=range(1,10));p.add_argument('--pdf',default='sample.pdf');p.add_argument('--question',default='What attendance is required?');a=p.parse_args()
if a.step==1: print(generate('Explain RAG in one sentence.'))
elif a.step==2:
    for r in pages(a.pdf,a.pdf): print(r)
elif a.step==3:
    for i,r in enumerate(chunks(pages(a.pdf,a.pdf)),1): print(i,r)
elif a.step==4:
    v=embed(['Learn Python'])[0];print('Dimensions:',len(v),'First 10:',v[:10])
elif a.step in (5,6):
    texts=['Python programming course','Learn to code in Python','Cooking delicious food'];q='How can I learn Python?';scores=np.array(embed(texts))@np.array(embed([q])[0]);print('Query:',q)
    for i in (range(len(texts)) if a.step==5 else np.argsort(-scores)): print(round(float(scores[i]),4),texts[i])
else:
    c=index(chunks(pages(a.pdf,a.pdf)));print('Indexed chunks:',c.count())
    if a.step>=8:
        hits=retrieve(c,a.question);print('Retrieved:',hits)
        if a.step==9: print('Answer:',answer(a.question,hits))
