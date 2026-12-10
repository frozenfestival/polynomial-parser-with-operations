from poly_functions_for_parser import *

user_input = True

while (user_input != 'exit'):

    print('\nEnter exit in the prompt below to exit the program.')
    user_input = input('What operation would you like to perform? Enter +, -, *, or /: ').strip()

    if (user_input == 'exit'):
        print('Bye!')
    elif (user_input == '+'):
        print('\nThis will be printed in the form of p1 + p2.')
        p1 = input('p1 = ')
        p2 = input('p2 = ')
        print(f'p1 + p2 = {poly_add_from_ex_to_ex(p1, p2)}')
    elif (user_input == '-'):
        print('\nThis will be printed in the form of p1 - p2.')
        p1 = input('p1 = ')
        p2 = input('p2 = ')
        print(f'p1 - p2 = {poly_sub_from_ex_to_ex(p1, p2)}')
    elif (user_input == '*'):
        print('\nThis will be printed in the form of p1 * p2.')
        p1 = input('p1 = ')
        p2 = input('p2 = ')
        print(f'p1 * p2 = {poly_prod_from_ex_to_ex(p1, p2)}')
    elif (user_input == '/'):
        print('\nThis will be evaluated in the form of p1 = q * p2 + r, where q and r are polynomials.')
        p1 = input('p1 = ')
        p2 = input('p2 = ')
        print(poly_div_from_ex_to_ex(p1, p2))
    else:
        print('\nPlease enter either exit, +, -, *, or /.')


