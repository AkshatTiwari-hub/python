import datetime
with open("certificate.txt",'a') as file:
    file.write(f"\n file opened at {datetime.datetime.now()}\n")
