def lowercase_webiste(input):
    result=""
    a="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    b="0123456789"
    for el in input:
        if el in a:
            result+=el.lower()
        elif el in b and el ==("_"):
            result+=el
    print(result)
        

lowercase_webiste("Ram_1257;") 
