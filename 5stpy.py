A={1,2,3}
R={(1,1),(2,2),(3,3),(1,2),(2,1)}

ref=True
for a in A:
    if(a,a) not in R:
        ref=False

sem=True
for (a,b) in R:
    if(a,b) in R:
        if(b,a) not in R:
            sem=False

trans=True
for(a,b) in R:
    for(c,d) in R:
        if b==c and (a,d) not in R:
            trans=False

if ref and sem and trans:
    print("EQUUIVLANCE")
else:
    print("NON")