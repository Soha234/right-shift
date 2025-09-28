def count_of_zeroesANDones(n):
    zeroes = 0
    ones = 0

    while(n):
        if (n & 1 == 1):
            ones += 1
        else:
            zeroes +=1
        n >>= 1
    return f"Ones = {ones}, Zeroes = {zeroes}"

print(count_of_zeroesANDones(int(input("Enter a number: "))))