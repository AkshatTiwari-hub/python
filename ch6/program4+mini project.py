#pritn sum of first n natural no.
i=int(input("enter a no."))
d=0
s=i
while(s>=1):
    d+=s
    s-=1

print(f"sum of all natural no. till {i} is={d}")

