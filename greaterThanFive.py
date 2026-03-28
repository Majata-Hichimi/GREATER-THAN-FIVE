#userInput
userinput = int(input("ENTER YOUR VALUE : "))

def isGreaterThanFive(n):
    if n > 5:
        return "THIS IS GREATER THAN FIVE"
    elif n == 5:
        return "THIS IS EQUAL TO FIVE "

    else:
        return "THIS IS NOT GREATER THAN FIVE"
    

print(isGreaterThanFive(userinput))    