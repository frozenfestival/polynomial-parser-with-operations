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
    user_input = input("This program performs operations on polynomials. "
    "Enter '+' for addition, '-' for subtraction, '*' for multiplication, '/' for division, "
    "or 'exit' to exit the program: ")

    if (user_input == 'exit'):
        print('Bye!')

    elif (user_input == '+'):
        print('\nThis will be printed in the form of p1 + p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        s = poly_add_from_ex_to_ex(p1, p2)
        print(f'p1 + p2 = {s}')

        if (s != '0'):
            store_choice = input('\nWould you like to store and reuse this polynomial? Enter yes or no. ')
            if (store_choice == 'yes'):
                p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                stored_poly = poly_add_from_ex_to_ex(p1, p2)
        print()

    elif (user_input == '-'):
        print('\nThis will be printed in the form of p1 - p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        s = poly_sub_from_ex_to_ex(p1, p2)
        print(f'p1 - p2 = {s}')

        if (s != '0'):
            store_choice = input('\nWould you like to store and reuse this polynomial? Enter yes or no. ')
            if (store_choice == 'yes'):
                p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                stored_poly = poly_sub_from_ex_to_ex(p1, p2)
        print()

    elif (user_input == '*'):
        print('\nThis will be printed in the form of p1 * p2.\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        s = poly_prod_from_ex_to_ex(p1, p2)
        print(f'p1 * p2 = {s}')

        if (s != '0'):
            store_choice = input('\nWould you like to store and reuse this polynomial? Enter yes or no. ')
            if (store_choice == 'yes'):
                p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                stored_poly = poly_prod_from_ex_to_ex(p1, p2)
        print()

    elif (user_input == '/'):
        print('\nThis will be printed in the form of p1 / p2 = q with a remainder of r (so p1 = q * p2 + r).\n')
        p1, p2 = store_helper(store_choice, p1_or_p2, stored_poly)
        t = poly_prod_from_ex_to_ex(p2, '1')
        if (t == '0'):
            print("You can't divide by zero!")
        else:
            s = poly_div_from_ex_to_ex(p1, p2)
            print(f'p1 / p2 = {s}')

            q = poly_div_q_from_ex_to_ex(p1, p2)
            r = poly_div_r_from_ex_to_ex(p1, p2)

            if (q != '0' or r != '0'):
                if (q != '0' and r != '0'):
                    store_choice = input('\nWould you like to store and reuse one of these polynomials? Enter yes or no. ')
                    if (store_choice == 'yes'):
                        q_or_r = input('Would you like to store q or r? ')
                        p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                        if (q_or_r == 'q'):
                            stored_poly = poly_div_q_from_ex_to_ex(p1, p2)
                        if (q_or_r == 'r'):
                            stored_poly = poly_div_r_from_ex_to_ex(p1, p2)

                elif (q == '0' and r != '0'):
                    store_choice = input('\nWould you like to store and reuse r? Enter yes or no. ')
                    if (store_choice == 'yes'):
                        p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                        stored_poly = r

                elif (q != '0' and r == '0'):
                    store_choice = input('\nWould you like to store and reuse q? Enter yes or no. ')
                    if (store_choice == 'yes'):
                        p1_or_p2 = input('Would you like to store it as p1 or p2? ')
                        stored_poly = q
        print()

    else:
        print("\nPlease enter either '+', '-', '*', '/', or 'exit'.\n")




