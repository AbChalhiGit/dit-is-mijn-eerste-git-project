for number in range (2,1000):
    teller = 0
    for i in range (1, number+1):
        if number % i == 0:
            teller += 1

    if teller == 2:
        print(number)





