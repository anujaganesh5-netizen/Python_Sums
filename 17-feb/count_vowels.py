def count_vowels(sen):
    for i in range(0,len(sen),+1):
        if sen[i] == 0:
            return "Invalid Input"
        else:
            count=0
            vowels="aeiouAAEIOU"
            if sen[i] in vowels:
                count+=1
    print(count)


count_vowels("I like to code everyday ")
