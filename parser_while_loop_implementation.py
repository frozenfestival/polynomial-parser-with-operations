from poly_functions_for_parser import *

user_input = True
store_choice = None
store_poly_choice = None
stored_poly_self = None

def store_helper(store_choice, store_poly_choice, stored_poly_self):
    if (store_choice == 'yes'):
        if (store_poly_choice == 'p1'):
            p1 = stored_poly_self
            print(f'p1 = {p1}')
            p2 = input('p2 = ')
        if (store_poly_choice == 'p2'):
            p2 = stored_poly_self
            print(f'p2 = {p2}')
            p1 = input('p1 = ')
    else:
        p1 = input('p1 = ')
        p2 = input('p2 = ')

    return p1, p2

while (user_input != 'exit'):

    print('\nEnter exit in the prompt below to exit the program.')
    user_input = input('What operation would you like to perform? Enter +, -, *, or /: ').strip()

    if (user_input == 'exit'):
        print('Bye!')

    elif (user_input in ['+', 'a'] ):
        print('\nThis will be printed in the form of p1 + p2.\n')
        p1, p2 = store_helper(store_choice, store_poly_choice, stored_poly_self)
        print(f'p1 + p2 = {poly_add_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            store_poly_choice = input('Would you like to store it as p1 or p2? ')
            stored_poly_self = poly_add_from_ex_to_ex(p1, p2)

    elif (user_input in ['-', 's']):
        print('\nThis will be printed in the form of p1 - p2.\n')
        p1, p2 = store_helper(store_choice, store_poly_choice, stored_poly_self)
        print(f'p1 - p2 = {poly_sub_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            store_poly_choice = input('Would you like to store it as p1 or p2? ')
            stored_poly_self = poly_sub_from_ex_to_ex(p1, p2)

    elif (user_input in ['*', 'm']):
        print('\nThis will be printed in the form of p1 * p2.\n')
        p1, p2 = store_helper(store_choice, store_poly_choice, stored_poly_self)
        print(f'p1 * p2 = {poly_prod_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            store_poly_choice = input('Would you like to store it as p1 or p2? ')
            stored_poly_self = poly_prod_from_ex_to_ex(p1, p2)

    elif (user_input in ['/', 'd']):
        # print('\nThis will be returned in the form of p1 = q * p2 + r, where q and r are polynomials. ' \
        # 'In other words, p1 / p2 = q + r / p2.')
        print('\nThis will be returned in the form of p1 / p2 = q with a remainder of r (so p1 = q * p2 + r). ' \
        'If r = 0, it will just say p1 / p2 = q.\n')
        p1, p2 = store_helper(store_choice, store_poly_choice, stored_poly_self)
        # print(poly_div_from_ex_to_ex(p1, p2))
        print(f'p1 / p2 = {poly_div_from_ex_to_ex(p1, p2)}')
        # set it equal to None since it needs to be reset after this, 
        # since we never actually ask for the input here
        store_choice = None

    else:
        print('\nPlease enter either exit, +, -, *, or /.')


