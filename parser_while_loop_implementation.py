from poly_functions_for_parser import *

user_input = True
store_choice = None
q_or_r = None
p1_or_p2 = None
stored_poly = None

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

    elif (user_input == '+'):
        print('\nThis will be printed in the form of p1 + p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        print(f'p1 + p2 = {poly_add_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            p1_or_p2 = input('Would you like to store it as p1 or p2? ')
            stored_poly = poly_add_from_ex_to_ex(p1, p2)

    elif (user_input == '-'):
        print('\nThis will be printed in the form of p1 - p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        print(f'p1 - p2 = {poly_sub_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            p1_or_p2 = input('Would you like to store it as p1 or p2? ')
            stored_poly = poly_sub_from_ex_to_ex(p1, p2)

    elif (user_input == '*'):
        print('\nThis will be printed in the form of p1 * p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        print(f'p1 * p2 = {poly_prod_from_ex_to_ex(p1, p2)}')

        store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
        if (store_choice == 'yes'):
            p1_or_p2 = input('Would you like to store it as p1 or p2? ')
            stored_poly = poly_prod_from_ex_to_ex(p1, p2)

    elif (user_input == '/'):
        print('\nThis will be returned in the form of p1 / p2 = q with a remainder of r (so p1 = q * p2 + r). ' \
        'If r = 0, it will just say p1 / p2 = q.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        print(f'p1 / p2 = {poly_div_from_ex_to_ex(p1, p2)}')

        if ('remainder' in poly_div_from_ex_to_ex(p1, p2)):
            store_choice = input('Would you like to store and reuse one of these polynomials? Enter yes or no. ')
            if (store_choice == 'yes'):
                q_or_r = input('Would you like to store q or r? ')
                p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                if (q_or_r == 'q'):
                    stored_poly = poly_div_q_from_ex_to_ex(p1, p2)
                if (q_or_r == 'r'):
                    stored_poly = poly_div_r_from_ex_to_ex(p1, p2)

        else:
            store_choice = input('Would you like to store and reuse this polynomial? Enter yes or no. ')
            if (store_choice == 'yes'):
                p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                stored_poly = poly_prod_from_ex_to_ex(p1, p2)

    else:
        print('\nPlease enter either exit, +, -, *, or /.')




