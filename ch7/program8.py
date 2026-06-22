def fun(user):
    vowels="aeiouAEIOU"
    vol=0
    cons=0
    for ch in user():
        if(ch.isalpha()):
            if(ch in vol):
                vol+=1
            else:
                cons+=1
    
    return vol,cons 

vowels,consonants =fun("akshatTiWAri")            
print(f"no. of vowels are={vowels} and nno. of consonansts={consonants}..")