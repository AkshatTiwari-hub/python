class food:
    @staticmethod
    def get (name,quantity,price,items):   
        quantity=quantity
        items=items
        price=price
        name=name
        cal=price*quantity
        print("total number od price = ",cal)


item=int(input("enter the number of items ordered in total:="))
quant=int(input("enter the quantity of item="))
pri=int(input("enter the price="))
nam=input("enter the name of item=")
ob=food()
ob.get(nam,quant,pri,item)