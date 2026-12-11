from main_parser_functions import *
from fractions import Fraction


def polynomial_addition(poly1, poly2, ref=False):
    # reference is used to know if this is a standalone function call
    # or if another function (like polynomial_multiplication) is calling (referencing) it
    # since in that case, the keys have already been extended
    if (ref == True):
        # if ref == True, then we already have the vars and var_type in the main function
        # so we're free to pass just poly1 and poly2 to this function
        # without having to worry about the vars or var_type
        pass
    else:
        poly1, poly2, v, t = poly_extend_keys(poly1, poly2)

    if (poly1 == {}):
        if (ref == True):
            return poly2
        else:
            return [poly2, v, t]
        
    if (poly2 == {}):
        if (ref == True):
            return poly1
        else:
            return [poly1, v, t]
    
    poly_sum = {}

    for key in poly1.keys():
        if key in poly2.keys():
            if (poly1[key] + poly2[key] != 0):
                poly_sum[key] = poly1[key] + poly2[key]
        else:
            poly_sum[key] = poly1[key]

    for key in poly2.keys():
        if key in poly1.keys():
            if (poly1[key] + poly2[key] != 0):
                poly_sum[key] = poly1[key] + poly2[key]
        else:
            poly_sum[key] = poly2[key]

    if (poly_sum == {}):
        poly_sum = {}

    if (ref == True):
        return poly_sum
    else:
        return [poly_sum, v, t]


def polynomial_subtraction(poly1, poly2, ref=False):
    if (ref == True):
        pass
    else:
        poly1, poly2, v, t = poly_extend_keys(poly1, poly2)

    if (poly1 == poly2):
        if (ref == True):
            return {}
        else:
            return [{}, v, t]

    negative_poly2 = poly2.copy()
    for k in poly2.keys():
        negative_poly2[k] = -1 * poly2[k]

    if (ref == True):
        return polynomial_addition(poly1, negative_poly2, True)
    else:
        return [polynomial_addition(poly1, negative_poly2, True), v, t]


def polynomial_addition_general(poly_list: list, ref=False):
    if (len(poly_list) == 0):
        return {}
    if (len(poly_list) == 1):
        return poly_list[0]
    if (len(poly_list) == 2):
        return polynomial_addition(poly_list[0], poly_list[1], ref)
    if (len(poly_list) >= 3):
        total_sum = polynomial_addition(poly_list[0], poly_list[1], ref)
        for i in range(2, len(poly_list)):
            total_sum = polynomial_addition(total_sum, poly_list[i], ref)
        return total_sum


def poly_add_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)
    poly_sum = polynomial_addition(poly1_d, poly2_d)
    poly_sum_ex = polynomial_explicit_form(poly_sum)

    return poly_sum_ex


def poly_sub_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)
    poly_sub = polynomial_subtraction(poly1_d, poly2_d)
    poly_sub_ex = polynomial_explicit_form(poly_sub)

    return poly_sub_ex





def monomial_monomial_multiplication(mono1, mono2, ref=False):
    if (ref == True):
        pass
    else:
        mono1, mono2, v, t = poly_extend_keys(mono1, mono2)

    if (len(mono1) >= 2 or len(mono2) >= 2):
        raise ValueError('Error: only 0 or monomial inputs are allowed as inputs')
    
    if (len(mono1) == 0 or len(mono2) == 0):
        return {}
    
    product_dict = {}
    
    mono1_term = list(mono1.keys())[0]
    mono1_coeff = list(mono1.values())[0]
    mono2_term = list(mono2.keys())[0]
    mono2_coeff = list(mono2.values())[0]

    if (mono1_coeff == 0 or mono2_coeff == 0):
        return {}

    product_term = [mono1_term[i] + mono2_term[i] for i in range(len(mono1_term))]
    product_term = tuple(product_term)
    product_coeff = mono1_coeff * mono2_coeff

    product_dict[product_term] = product_coeff

    if (ref == True):
        return product_dict
    else:
        return [product_dict, v, t]


def monomial_polynomial_multiplication(mono, poly, ref=False):
    if (ref == True):
        pass
    else:
        mono, poly, v, t = poly_extend_keys(mono, poly)

    if (len(mono) >= 2):
        raise ValueError('Error: only 0 or monomial inputs are allowed in the first slot')

    if (len(mono) == 0 or len(poly) == 0):
        return {}
    
    mono_coeff = list(mono.values())[0] 
    poly_terms = list(poly.keys()) 
    poly_coeffs = list(poly.values())

    if (mono_coeff == 0):
        return {}

    product_list = []

    for i in range(len(poly)):
        current_poly_term = poly_terms[i]
        current_poly_coeff = poly_coeffs[i]
        current_poly_dict = {current_poly_term: current_poly_coeff}
        product = monomial_monomial_multiplication(mono, current_poly_dict, True)
        product_list.append(product)

    product_dict = polynomial_addition_general(product_list, True)    

    if (ref == True):
        return product_dict
    else:
        return [product_dict, v, t]


def polynomial_multiplication(poly1, poly2, ref=False):
    if (ref == True):
        pass
    else:
        poly1, poly2, v, t = poly_extend_keys(poly1, poly2)

    if (poly1 == {} or poly2 == {}):
        poly_prod = {}
        if (ref == True):
            return poly_prod
        else:
            return [poly_prod, (), 'constant']


    poly1_terms = list(poly1.keys()) 
    poly1_coeffs = list(poly1.values())
    product_list = []

    for i in range(len(poly1)):
        current_poly_term = poly1_terms[i]
        current_poly_coeff = poly1_coeffs[i]
        current_poly_dict = {current_poly_term: current_poly_coeff}
        product = monomial_polynomial_multiplication(current_poly_dict, poly2, True)
        product_list.append(product)

    product_dict = polynomial_addition_general(product_list, True)

    if (ref == True):
        return product_dict
    else:
        return [product_dict, v, t]


def poly_prod_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)
    poly_prod = polynomial_multiplication(poly1_d, poly2_d)
    poly_prod_ex = polynomial_explicit_form(poly_prod)

    return poly_prod_ex





def monomial_monomial_division(mono1, mono2):
    if (len(mono1) >= 2 or len(mono2) >= 2):
        raise ValueError('Error: only 0 or monomial inputs are allowed as inputs')    
    if (len(mono2) == 0):
        raise ValueError('Error: division by 0 is not defined')
    if (len(mono1) == 0):
        return {}

    division_dict = {}

    mono1_term = list(mono1.keys())[0]
    mono1_coeff = list(mono1.values())[0]
    mono2_term = list(mono2.keys())[0]
    mono2_coeff = list(mono2.values())[0]

    if (mono2_coeff == 0):
        raise ValueError('Error: division by 0 is not defined')
    if (mono1_coeff == 0):
        return {}

    division_term = [mono1_term[i] - mono2_term[i] for i in range(len(mono1_term))]
    division_term = tuple(division_term)
    # division_coeff = Fraction(mono1_coeff, mono2_coeff)
    division_coeff = Fraction(str(mono1_coeff)) / Fraction(str(mono2_coeff))

    division_dict[division_term] = division_coeff

    return division_dict



def is_monomial_valid(mono) -> bool:
    mono_term = list(mono.keys())[0]
    check = True
    for exponent in mono_term:
        if (exponent < 0):
            check = False
    return check


def polynomial_division(poly1, poly2, ref=False):
    if (ref == True):
        pass
    else:
        poly1, poly2, v, t = poly_extend_keys(poly1, poly2)

    if (poly2 == {}):
        raise ZeroDivisionError('Division by zero not allowed.')

    if (poly1 == {}):
        qr_tuple = ({}, {})
        if (ref == True):
            return qr_tuple
        else:
            return [qr_tuple, (), 'constant']
    
    
    poly1 = sort_polynomial(poly1)
    poly2 = sort_polynomial(poly2)
    poly2_terms = list(poly2.keys())
    poly2_coeffs = list(poly2.values())
    poly2_first = {poly2_terms[0]: poly2_coeffs[0]}

    poly1_next = poly1
    remainders = [] # initialize to 0
    quotients = [] # initialize to 0
    while (poly1_next != {}):
        poly1_next_copy = poly1_next.copy()
        for term, coeff in poly1_next.items():
            # maybe change cur to r and div to q
            cur = {term: coeff}
            div = {}
            temp = monomial_monomial_division(cur, poly2_first)
            if (is_monomial_valid(temp)):
                #quotients.update(div)
                div = temp
                quotients.append(div)
                break
            else:
                #remainders.update(cur)
                remainders.append(cur)
                del poly1_next_copy[term]
        T = polynomial_multiplication(div, poly2, True)
        poly1_next = sort_polynomial(polynomial_subtraction(poly1_next_copy, T, True))

    quotient = polynomial_addition_general(quotients, True)
    remainder = polynomial_addition_general(remainders, True)

    qr_tuple = (quotient, remainder)

    if (ref == True):
        return qr_tuple
    else:
        return [qr_tuple, v, t]


def poly_div_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)

    if (poly2_d[0] == {}):
        return "You can't divide by zero!"

    qr, v, t = polynomial_division(poly1_d, poly2_d)
    q, r = qr
    p1 = polynomial_explicit_form(poly1_d)
    p2 = polynomial_explicit_form(poly2_d)
    q = polynomial_explicit_form([q, v, t])
    r = polynomial_explicit_form([r, v, t])
    # poly_div_ex = f'{p1}  =  \n({q})  *  ({p2})  +  \n{r}'
    if (r == '0'):
        poly_div_ex = f'{q}'
    else:
        poly_div_ex = f'{q} (q) with a remainder of {r} (r)'

    return poly_div_ex


def poly_div_q_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)

    if (poly2_d[0] == {}):
        return "You can't divide by zero!"

    qr, v, t = polynomial_division(poly1_d, poly2_d)
    q, _ = qr
    q = polynomial_explicit_form([q, v, t])

    return q


def poly_div_r_from_ex_to_ex(poly1: str, poly2: str) -> str:
    poly1_d = poly_explicit_to_dict(poly1)
    poly2_d = poly_explicit_to_dict(poly2)

    if (poly2_d[0] == {}):
        return "You can't divide by zero!"

    qr, v, t = polynomial_division(poly1_d, poly2_d)
    _, r = qr
    r = polynomial_explicit_form([r, v, t])

    return r




