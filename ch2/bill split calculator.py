#to enter the amount of bill and the no. of friends and calulate wtha each have to pay and alos the data type used 
bill=int(input("enter the  total amount of bill="))
friends=int(input("enter the total number of friends="))
amt=float(bill/friends)
print("the amt to be paid by each prsn is =",amt)
print("the data type of amt=",type(amt),"\n"+"the data type of bill and friends is=",type(bill),type(friends))
