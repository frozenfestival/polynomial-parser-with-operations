from poly_functions_for_parser import *

s1 = 'This program accepts inputs of multivariable polynomials in terms of 4 variable types:'
s2 = '\n\n1. Constants: This is just a constant term.'
s3 = '\n2. Regular variables: Stuff like a, b, c, x, y, z. Will accept any lowercase or capital letter, so 52 possibilities.'
s4 = '\n3. Index variables: Stuff like x0, x5, x23. The x can be any letter, but if you have multiple xi, they must all be the same letter x.'
s5 = '\n4. Sub index variables: Exactly the same as the index variables, just with x_i instead of xi.'
s6 = '\n\nAll of these will have their type preserved when a constant is added to them. '
s7 = 'Other than the constant term, every term in a polynomial must be of the same type.'

s = s1 + s2 + s3 + s4 + s5 + s6 + s7

print(s)

user_input = '.'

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


