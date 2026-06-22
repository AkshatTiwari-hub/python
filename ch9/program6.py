class acc:
    def __init__(self,accno,bal):
        self.accno=accno
        self.bal=bal
    def credit(self,amount):
        self.bal+=amount     
        print("amount credited==",amount)
    def debit(self,amount):
        if amount<=self.bal:
            self.bal-=amount
            print("Amount debited = ",amount)
        else:
            print("insuffient balance")        

    def show(   self):
        print("account number:=",self.accno,"\n account balance:=",self.bal)
a1=acc("9870950149",int(input("enter your current balalnce:=")))      
a1.credit(int(input("enter a no. credited= ")))
a1.debit (int(input("enter a no. debited= ")))
a1.show()