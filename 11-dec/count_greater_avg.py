# Count How Many Numbers Are Greater Than the Average
# You are given a list:

# [4, 8, 1, 9, 3, 10, 5]


def count_greater_avg(num):
    sum=0
    count=0
    for i in range(0,len(num),+1):
        sum+=num[i]
        avg=sum/num[i]
        if num[i]>avg:
           count+=1
    print(count)
count_greater_avg([4, 8, 1, 9, 3, 10, 5])
