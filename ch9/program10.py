class emp:
    def __init__(self,salary):
        self.salary=salary
        print("current salary==",salary)
    def empl(self,typ):
        if(typ=="good"):
            self.salary=float(self.salary+(self.salary*10/100))    
            print("new salary=",self.salary)
        elif(typ=="best"):
             self.salary=float(self.salary+(self.salary*20/100))    
             print("new salary=",self.salary)
        elif(typ=="excellent"):
          self.salary=float(self.salary+(self.salary*25/100))    
          print("new salary=",self.salary)
        elif(typ=="same"):
            self.salary=float(self.salary)    
            print("new salary=",self.salary)
        else:
            print("not included in list about this;;;;;retry")
a=input("about the employee this year  = good ,best ,excellent or same==")
a=a.lower()
ob=emp(int(input("enterr the current salary==")))
ob.empl(a)