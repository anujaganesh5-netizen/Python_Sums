def matrix_element(m):
    res=[]
    temp=[]
    for i in range(0,len(m),+1):
        for j in range(0,len((m)[i]),+1):
            if m[i][j] ==0:
                x=0
                res.append(x)
                temp.append(res)
        print(temp)
    else:
        print(m[i])

matrix_element([[1,2,3],[4,5,6],[7,8,9]]) 