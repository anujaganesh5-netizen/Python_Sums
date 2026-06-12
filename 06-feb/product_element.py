# Input -> [1,2,4,8]
# Output -> [64,32,16,8]

# each element has to be replaced the product of other elements except itself


def product_element(num):
    x=[]
    for i in range(0,len(num),+1):
        y=num[i] * num[i]
    # print(y)
    for j in range(len(num)):
        x.append(y // num[j])
    print(x)

product_element([1,2,4,8])