from def2 import *
for i in A:
    k1=(i.split(' '))
    w1=''


    for vord in range(len(k1)):
        if vord==0:
            pass
        else:
            w1+=k1[vord]+' '
    print(w1)