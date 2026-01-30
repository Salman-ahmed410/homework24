
amount = (int(input("enter the amount u have : ")))
due = (int(input("enter the due amount u have: ")))

def calc_due():
  for i in range(1):  
    calc = due - amount
    return calc
 
print("the due amount is : ", calc_due())