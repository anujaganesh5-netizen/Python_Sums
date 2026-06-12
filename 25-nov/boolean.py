def boolean_water(s_1,s_2):
    if len(s_1)==0 and len(s_2)==0:
        print("Invalid Input")
    else:
        final=s_1
        output=False
        for i in range(0,len(s_1),+1):
            temp=final[1:]+final[0]
            final=temp
            if final ==s_2:
                output=True
    print(output)
     

boolean_water("ABCDE", "CDEAB")