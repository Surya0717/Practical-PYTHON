value={True,False}

for p in value:
    for q in value:
        left=not(p and q)
        right=(not p)or (not q)
        print(p,q,left,right,left==right)