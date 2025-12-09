cp=float(input("enter cost price"))
sp=float(input("enter selling price"))

if sp>cp:
    print("Profit of", sp-cp)
else:
    print("loss of", cp-sp)