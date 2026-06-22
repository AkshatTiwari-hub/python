class creator:
    @staticmethod
    def bio(name,username):
        name=name
        username=username
        name=name.upper()
        print("username==",username,"\n name of user==",name)
ob=creator()
ob.bio(input("enter your name;;="),input("enter ur username:="))         

