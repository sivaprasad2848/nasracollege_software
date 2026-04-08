y=0
expences=[]
while y==0:
    
    print("Menu")
    print("1->For Insert")
    print("2->For Print")
    opt=int(input("Enter the option"))
    if(opt==1):
        title=input("Expence title")
        amount=input("Enter Amount")
        dt=input("Enter Date")
        #print(title+" "+amount+" "+dt)
        expences.append((title,amount,dt))
    if(opt==2):
        print(expences)
    y=int(input("Do you want to contnue? Press 0 for yes"))
