class student:
    def __init__(self, name , marks):
        self.name=name
        self.marks=marks
    def avg(self):
        sum=0
        for e in self.marks:
            sum=sum+e
        avgr=sum/3;    
        print("Average:-",avgr)
stu1=student("akshat",[90,95,92])
stu1.avg()

