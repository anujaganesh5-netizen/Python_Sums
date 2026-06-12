def selection_sort(num):
    for i in range(0,len(num),+1):
        min_index=i
        for j in range(i+1,len(num)):
            if num[i+1] > num[min_index]:
                num[min_index]=num[i]
                temp=num[min_index]
                num[min_index]=num[i]
                num[i]=temp
                print(num)
print(selection_sort([50,59,12,5,24,]))
            
