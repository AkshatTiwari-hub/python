f1=open("certificate.txt","r")
red=f1.read()

red=red.lower()
if "live" in red:
    print("YES THERE IS LIVE WORD IN TXT FILE ")
else:
    print("NO THERE IS NO LIVE WORD IN TXT File ")

