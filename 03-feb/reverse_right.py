input = "python"
k=3
# output =



def left_rotate(s,k):
    res=""
    if k<=0 or len(s)==0:
        return "Invaild Input"
    else:
        x=""
        y=""
        k=k%len(s)
        for i in range (0,len(s),+1):
            x+=s[i]
        for i in range (k+1,len(s),+1):
            y+=s[i]

