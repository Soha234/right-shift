def setBitOrNot(num, position):
    if num & (1 << position - 1):
        return "Set"
    else:
        return "Unset"
    
result = setBitOrNot(int(input("Enter the number:")), int(input("Enter the position:")))
print(result)