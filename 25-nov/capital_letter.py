def capital_letter(word):
    letter="A,B,C,D,E,F,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z"
    for el in word:
        if el[0] in letter:
            print(el)
capital_letter(["Apple", "ball", "Cat", "dog"])

