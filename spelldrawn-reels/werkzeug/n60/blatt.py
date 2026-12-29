import cv2,glob,sys,numpy as np
o,b,sp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);L=[]
for a in sys.argv[4:]:
    n,_,k=a.partition(':')
    if '*' in n: P=sorted(glob.glob(n))
    else:
        P=sorted(glob.glob(n+'_[0-9]*.jpg'));k=int(k or 8);P=[P[int(i*(len(P)-1)/max(1,k-1))] for i in range(k)] if P else []
    for p in P:
        q=cv2.resize(cv2.imread(p),(b,b*16//9),interpolation=cv2.INTER_AREA);t=p.split('/')[-1][:-4]
        cv2.putText(q,t,(4,b*16//9-6),0,.38,(0,0,0),3);cv2.putText(q,t,(4,b*16//9-6),0,.38,(255,255,255),1);L.append(q)
while len(L)%sp:L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[i:i+sp]) for i in range(0,len(L),sp)]),[1,84])
