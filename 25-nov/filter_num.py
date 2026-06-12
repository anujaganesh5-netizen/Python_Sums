def filter_num(num):
    result=[]
    for n in num:
        if n >=1000 and n<=9999:
            if n%2==0:
                result.append(n)
    print(result) 
    # 3572,7890 ,4214
        

filter_num([2481, 3572, 602, 7890, 4214])