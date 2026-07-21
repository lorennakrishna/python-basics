'''In a data pipeline, you must ensure a batch ID is a positive number.

Ask the user to enter an integer (int(input())).

As long as the entered value is not greater than zero, keep asking again.

Once a positive value is provided, check whether it is even or odd and display a message:
"Valid ID: <number> (even/odd)".'''

number = 0
aux = 0
par = 0

while (aux < 1):
    number = int(input(''))

    if (number > 0):
        #print("numero maior que 0")
        par = number % 2
        print(f'{par}')

        if(par == 0):
            print(f'Valid ID: {number} (even)')
        else:
            print(f'Valid ID: {number} (odd)')


        aux = 2

    else:
        aux = 0

'''
if (number % 2 == 0):
    
    print(f'Valid ID: {number} (even)')

else:

    print(f'Valid ID: {number} (odd)')
'''