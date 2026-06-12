def finding_unique(word):
    dict={}
    for i in range(0,len(word),+1):
        if word[i] in dict:
            dict[word[i]] +=1
        else:
            dict[word[i]] =1
    print(dict)


finding_unique("aabb")
finding_unique("aabbc")
finding_unique("a1b1c")