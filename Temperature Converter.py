print('Temperature Converter')

while True:
    print('\n1. Celsius to Fahrenheit')
    print('2. Fahrenheit to Celsius')
    print('3. Exit')

    choice = input('Choose an option (1/2/3) ==> ')

    if choice == '1':
        try:
            celsius = float(input('Enter temperature in Celsius ==> '))
            fahrenheit = (celsius * 9 / 5) + 32
            print(f'{celsius} C = {fahrenheit} F')
        except ValueError:
            print('Please enter a valid number.')
    elif choice == '2':
        try:
            fahrenheit = float(input('Enter temperature in Fahrenheit ==> '))
            celsius = (fahrenheit - 32) * 5 / 9
            print(f'{fahrenheit} F = {celsius} C')
        except ValueError:
            print('Please enter a valid number.')
    elif choice == '3':
        print('Goodbye!')
        break
    else:
        print('Please choose 1, 2, or 3.')
