class student:
    def __init__(self,name,clss,marks):
        self.name=name
        self.clss=clss
        self.marks=marks
        print("class of the student is=",clss)
        print("marks obtained are=",marks)
        print("name of the student is=",name)


    def get(self,number):
        self.number=number*100
        percentage=(self.marks/self.number)*100
        print("percentage obtained is=",percentage)
    

obj=student(input("enter the name of the student:"),input("enter the class of the student:"),int(input("enter the number obtained by the students:")))
obj.get(int(input("enter the number of the subjects") ))         
    

        