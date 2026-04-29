A={1,2,3}

R={(1,1),(2,2),(3,3),(1,2)}

ref=True
for a in A:
    if(a,a) not in  R:
        ref=False

sym=True
for(a,b) in R:
    if(b,a) not in R:
        sym=False

tran=True
for(a,b)in R:
    for(c,d) in R:
        if b==c and (a,d) not in R:
            tran=False

if ref and sym and tran:
    print("EQ")

else:
    print("NON EQ")
