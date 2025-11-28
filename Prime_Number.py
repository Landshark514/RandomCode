def prime_number(r2):
    for i in range(1,r2):
        pn = True
        for j in range(2,i):
            if i%j == 0 and i != j:
                #print(i)
                pn = False
                break
        if pn == True:
            print(f'{i} is {pn}')
    return
        
end_range = int(input('First number is 1, Enter 2nd number: '))

#b = int(input('Enter 2nd number: '))

prime_number(end_range)
#print(f'Sum of {a} and {b} is {sum(a, b)}')