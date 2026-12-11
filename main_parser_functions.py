from fractions import Fraction

global_legal_chars = './^_-0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
pos_numbers = '123456789'
letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'


# component variable type functions

def comp_constant_test(comp):
    comp = ''.join(comp.split(' '))
    
    legal_chars = numbers + '-./_'
    legal_chars = '0123456789-./_'

    for i in range(len(comp)):
        if (comp[i] not in legal_chars):
            return 'invalid'

    slash_count = 0
    minus_count = 0
    for i in range(len(comp)):
        if (comp[i] == '/'):
            slash_count += 1
        if (comp[i] == '-'):
            minus_count += 1

    if (slash_count >= 2 or minus_count >= 2):
        return 'invalid'

    if ('-' in comp and comp[0] != '-'):
        return 'invalid'

    if ('/' in comp):
        comp = comp.split('/')
        try:
            Fraction(Fraction(comp[0]) / Fraction(comp[1]))
            return 'constant'
        except ValueError:
            return 'invalid'
        except ZeroDivisionError:
            return 'invalid'
    else:
        try:
            Fraction(comp)
            return 'constant'
        except ValueError:
            return 'invalid'
        except ZeroDivisionError:
            return 'invalid'


def comp_sub_index_test(comp):
    comp = ''.join(comp.split(' '))

    if (len(comp) == 0):
        return 'invalid'
    elif (len(comp) <= 2):
        return 'invalid'

    legal_chars = numbers + letters + '_^'
    legal_chars = '_0123456789^abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

    for i in range(len(comp)):
        if (comp[i] not in legal_chars):
            return 'invalid'

    if (comp[0] not in letters):
        return 'invalid'
    if (comp[-1] not in numbers):
        return 'invalid'
    if (comp[1] != '_'):
        return 'invalid'
    if (comp[2] not in numbers):
        return 'invalid'

    letter_count = 0
    underscore_count = 0
    caret_count = 0
    for i in range(len(comp)):
        if (comp[i] in letters):
            letter_count += 1
        if (comp[i] == '_'):
            underscore_count += 1
        if (comp[i] == '^'):
            caret_count += 1

    if (letter_count == 0 or underscore_count == 0):
        return 'invalid'
    if (letter_count >= 2 or underscore_count >= 2 or caret_count >= 2):
        return 'invalid'

    for i in range(len(comp)-1):
        if (comp[i] == '^' and (comp[i-1] not in numbers or 
            comp[i+1] not in pos_numbers)):
            return 'invalid'

    if (len(comp) == 3 and comp[2] == '0'):
        return 'sub_index_var'

    if (len(comp) != 3 and comp[2] == '0' and comp[3] == '^'):
        return 'sub_index_var'

    if (comp[2] == '0'):
        return 'invalid'

    return 'sub_index_var'
    
    

    # use invalid if it's ALWAYS banned
    # use unknow if it's ONLY banned in this type


def comp_index_test(comp):
    comp = ''.join(comp.split(' '))

    if (len(comp) == 0):
        return 'invalid'
    elif (len(comp) <= 1):
        return 'invalid'

    legal_chars = numbers + letters + '^'
    legal_chars = '0123456789^abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

    for i in range(len(comp)):
        if (comp[i] not in legal_chars):
            return 'invalid'

    if (comp[0] not in letters):
        return 'invalid'
    if (comp[-1] not in numbers):
        return 'invalid'
    if (comp[1] not in numbers):
        return 'invalid'

    letter_count = 0
    caret_count = 0
    caret_index = -1
    for i in range(len(comp)):
        if (comp[i] in letters):
            letter_count += 1
        if (comp[i] == '^'):
            caret_index = i
            caret_count += 1

    if (letter_count == 0):
        return 'invalid'
    if (letter_count >= 2 or caret_count >= 2):
        return 'invalid'

    for i in range(len(comp)-1):
        if (comp[i] == '^' and (comp[i-1] not in numbers or 
            comp[i+1] not in pos_numbers)):
            return 'invalid'

    if (len(comp) == 2 and comp[1] == '0'):
        return 'index_var'

    if (len(comp) != 2 and comp[1] == '0' and caret_index == 2):
        return 'index_var'

    if (comp[1] == '0'):
        return 'invalid'

    return 'index_var'


def comp_reg_var_test(comp):
    comp = ''.join(comp.split(' '))

    if (len(comp) == 0):
        return 'invalid'
    if (len(comp) == 2):
        return 'invalid'

    legal_chars = numbers + letters + '^'
    legal_chars = '0123456789^abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

    for i in range(len(comp)):
        if (comp[i] not in legal_chars):
            return 'invalid'

    if (comp[0] not in letters):
        return 'invalid'
    if (len(comp) >= 3 and comp[1] != '^'):
        return 'invalid'
    if (len(comp) >= 3 and comp[-1] not in numbers):
        return 'invalid'

    letter_count = 0
    caret_count = 0
    for i in range(len(comp)):
        if (comp[i] in letters):
            letter_count += 1
        if (comp[i] == '^'):
            caret_count += 1

    if (letter_count == 0):
        return 'invalid'
    if (letter_count >= 2 or caret_count >= 2):
        return 'invalid'

    if (len(comp) >= 3 and comp[1] == '^' and 
        comp[2] not in pos_numbers):
        return 'invalid'
    
    return 'reg_var'
    

def component_var_type(comp: str):
    comp = ''.join(comp.split(' '))

    if (len(comp) == 0):
        return 'invalid'

    cv_test = comp_constant_test(comp)
    siv_test = comp_sub_index_test(comp)
    iv_test = comp_index_test(comp)
    rv_test = comp_reg_var_test(comp)

    type_list = [cv_test, siv_test, iv_test, rv_test]
    type_list = list(set(type_list))
    type_list = [t for t in type_list if (t != 'invalid')]

    if (len(type_list) != 1):
        return 'invalid'
    
    return type_list[0]



# monomial and polynomial transformations

def mono_to_list_of_components(mono: str):
    if (len(mono) == 0):
        return []
    mono = ''.join(mono.split(' '))
    mono_list = list(mono)

    for i in range(len(mono_list)):
        if (mono_list[i] in letters):
            mono_list[i] = f' {mono_list[i]}'

    mono_list = ''.join(mono_list)
    mono_list = mono_list.split(' ')

    mono_list = [s for s in mono_list if (s != '')]

    if (mono_list[0][0] == '-' and len(mono_list[0]) == 1):
        mono_list[0] = '-1'
    if (mono_list[0][0] in letters):
        mono_list.insert(0, '1')
    
    return mono_list


def poly_to_list_of_signed_monos(poly: str):
    poly = ''.join(poly.split(' '))

    if ('++' in poly or '--' in poly):
        raise ValueError('invalid input')

    poly = poly.split('+')
    poly = [t.split('-') for t in poly]

    for i in range(len(poly)):
        for j in range(1, len(poly[i])):
            poly[i][j] = '-' + poly[i][j]

    poly_signed_terms_list = []
    for i in range(len(poly)):
        for j in range(len(poly[i])):
            poly_signed_terms_list.append(poly[i][j])

    poly_signed_terms_list = [t for t in poly_signed_terms_list 
                              if (len(t.strip()) != 0)]

    return poly_signed_terms_list


def poly_to_list_of_lists_of_components(poly: str):
    poly_list = poly_to_list_of_signed_monos(poly)

    for i in range(len(poly_list)):
        poly_list[i] = mono_to_list_of_components(poly_list[i])

    for i in range(len(poly_list)):
        for j in range(1, len(poly_list[i])):
            if ('^' not in poly_list[i][j]):
                poly_list[i][j] = poly_list[i][j] + '^1'

    return poly_list


# monomial and polynomial variable type functions

def monomial_var_type(mono):
    mono_comp_list = mono_to_list_of_components(mono)
    mono_comp_type_list = [component_var_type(c) for c in mono_comp_list]
    mono_comp_type_list = list(set(mono_comp_type_list))

    if ('invalid' in mono_comp_type_list):
        return 'invalid'
    if (len(mono_comp_type_list) == 0 or len(mono_comp_type_list) >= 3):
        return 'invalid'
    if (len(mono_comp_type_list) == 2 and 'constant' not in mono_comp_type_list):
        return 'invalid'
    if (len(mono_comp_type_list) == 1 and mono_comp_type_list[0] == 'constant'):
        return 'constant'
    
    mono_comp_type_list = [t for t in mono_comp_type_list if (t != 'constant')]

    if (len(mono_comp_type_list) != 1):
        return 'invalid'

    if (mono_comp_type_list[0] == 'reg_var'):
        return 'reg_var'
    
    letters_list = [c[0] for c in mono_comp_list if (c[0] in letters)]
    letters_list = list(set(letters_list))

    # if the type is sub_index_var or index_var, all letters must be the same
    if (len(letters_list) != 1):
        return 'invalid'

    if (mono_comp_type_list[0] in ['sub_index_var', 'index_var']):
        return mono_comp_type_list[0]

    return 'invalid'
    

def polynomial_var_type(poly):
    poly_mono_list = poly_to_list_of_signed_monos(poly)
    poly_mono_type_list = [monomial_var_type(m) for m in poly_mono_list]
    poly_mono_type_list = list(set(poly_mono_type_list))

    if ('invalid' in poly_mono_type_list):
        return 'invalid'
    if (len(poly_mono_type_list) == 0 or len(poly_mono_type_list) >= 3):
        return 'invalid'
    if (len(poly_mono_type_list) == 2 and 'constant' not in poly_mono_type_list):
        return 'invalid'
    if (len(poly_mono_type_list) == 1 and poly_mono_type_list[0] == 'constant'):
        return 'constant'

    poly_mono_type_list = [t for t in poly_mono_type_list if (t != 'constant')]

    if (len(poly_mono_type_list) != 1):
        return 'invalid'

    if (poly_mono_type_list[0] == 'reg_var'):
        return 'reg_var'

    letters_list = [[l for l in poly_mono_list[i] if (l in letters)] 
                    for i in range(len(poly_mono_list))]
    letters_list = [l for i in range(len(letters_list)) for l in letters_list[i]]
    letters_list = list(set(letters_list))

    if (len(letters_list) != 1):
        return 'invalid'

    if (poly_mono_type_list[0] in ['sub_index_var', 'index_var']):
        return poly_mono_type_list[0]

    return 'invalid'




def sort_vars(vars, var_type):
    if (var_type == 'reg_var'):
        sorted_vars = sorted(vars, key = lambda v: v[0])
        return sorted_vars
    elif (var_type == 'index_var'):
        sorted_vars = sorted(vars, key = lambda v: v[1:])
        return sorted_vars
    elif (var_type == 'sub_index_var'):
        sorted_vars = sorted(vars, key = lambda v: v[2:])
        return sorted_vars
    else:
        return "idk this shouldn't even be possible"


# string representation to dictionary representation
def poly_explicit_to_dict(poly: str):
    poly = ''.join(poly.split(' '))

    if (poly == '0'):
        return [{}, (), 'constant']
    
    poly_var_type = polynomial_var_type(poly)

    if (poly_var_type == 'invalid'):
        return 'invalid'

    if (poly_var_type == 'constant'):
        return [{(): Fraction(poly)}, (), 'constant']

    poly = poly_to_list_of_lists_of_components(poly)

    vars = []

    for i in range(len(poly)):
        for j in range(1, len(poly[i])):
            var = poly[i][j].split('^')[0]
            vars.append(var)

    vars = list(set(vars))
    vars = sort_vars(vars, poly_var_type)
    vars = tuple(vars)

    tuple_size = len(vars)

    poly_keys = [[0 for _ in range(tuple_size)] for _ in range(len(poly))]

    poly_values = []
    for i in range(len(poly)):
        if ('/' in poly[i][0]):
            temp = poly[i][0].split('/')
            temp_value = Fraction(Fraction(temp[0]) / Fraction(temp[1]))
            poly_values.append(temp_value)
        else:
            temp_value = Fraction(poly[i][0])
            poly_values.append(temp_value)

    for i in range(len(poly)):
        for j in range(1, len(poly[i])):
            temp = poly[i][j].split('^')
            var_index = vars.index(temp[0])
            poly_keys[i][var_index] = int(temp[1])

    poly_keys = [tuple(poly_keys[i]) for i in range(len(poly_keys))]

    poly_dict = {poly_keys[i]: poly_values[i] for i in range(len(poly))}

    return [poly_dict, vars, poly_var_type]


# poly = [dict, vars, var_type]
def poly_extend_keys(poly1, poly2):
    if (poly1[1] == poly2[1]):
        return [poly1[0], poly2[0], poly1[1], poly1[2]]

    if (poly1[1] == ()):
        poly1_value = list(poly1[0].values())[0]
        poly2_key = list(poly2[0].keys())[0]
        poly2_key_length = len(poly2_key)
        poly1_key = tuple([0 for _ in range(poly2_key_length)])

        new_poly1 = {}
        new_poly1[poly1_key] = poly1_value

        poly1[0] = new_poly1
        # need to make the key in poly1[0] to be the same length as the key in poly2[0]
        return [poly1[0], poly2[0], poly2[1], poly2[2]]

    if (poly2[1] == ()):
        poly2_value = list(poly2[0].values())[0]
        poly1_key = list(poly1[0].keys())[0]
        poly1_key_length = len(poly1_key)
        poly2_key = tuple([0 for _ in range(poly1_key_length)])

        new_poly2 = {}
        new_poly2[poly2_key] = poly2_value

        poly2[0] = new_poly2
        # need to make the key in poly1[0] to be the same length as the key in poly2[0]
        return [poly1[0], poly2[0], poly1[1], poly1[2]]
    

    poly1_keys = list(poly1[0].keys())
    poly2_keys = list(poly2[0].keys())
    poly1_vars = poly1[1]
    poly2_vars = poly2[1]
    combined_vars = list(set(poly1_vars + poly2_vars))

    if (poly1[2] == poly2[2]):
        t = poly1[2]
    else:
        return "types don't match"

    combined_vars = sort_vars(combined_vars, t)
    combined_vars = tuple(combined_vars)
    var_type = poly1[2]

    template_list = [0 for _ in range(len(combined_vars))]

    new_poly1_var_indices = [combined_vars.index(v) for v in poly1_vars]
    new_poly2_var_indices = [combined_vars.index(v) for v in poly2_vars]

    poly1_new_keys = [template_list.copy() for _ in range(len(poly1_keys))]
    poly2_new_keys = [template_list.copy() for _ in range(len(poly2_keys))]

    for i in range(len(poly1_keys)):
        for j in range(len(poly1[1])):
            poly1_new_keys[i][new_poly1_var_indices[j]] = poly1_keys[i][j]
    for i in range(len(poly1_new_keys)):
        poly1_new_keys[i] = tuple(poly1_new_keys[i])

    for i in range(len(poly2_keys)):
        for j in range(len(poly2[1])):
            poly2_new_keys[i][new_poly2_var_indices[j]] = poly2_keys[i][j]
    for i in range(len(poly2_new_keys)):
        poly2_new_keys[i] = tuple(poly2_new_keys[i])

    new_poly1 = {}
    for i in range(len(poly1_keys)):
        new_poly1[poly1_new_keys[i]] = poly1[0][poly1_keys[i]]

    new_poly2 = {}
    for i in range(len(poly2_keys)):
        new_poly2[poly2_new_keys[i]] = poly2[0][poly2_keys[i]]

    return [new_poly1, new_poly2, combined_vars, var_type]



# dictionary representation to string representation

def monomial_explicit_form_unsigned(mono: list, check='l'):
    if (mono == {}):
        return '0'

    vars = mono[1]
    mono = mono[0]
    
    mono_term = list(mono.keys())[0]
    mono_coeff = list(mono.values())[0]

    zeros = tuple([0 for _ in range(len(mono_term))])
    if (mono_term == zeros):
        return f'{mono_coeff}'


    if (mono_coeff == 0):
        return '0'
    elif (abs(mono_coeff) == 1):
        explict_form = ''
    else:
        # for check
        # 0 or s for short (.2f)
        # 1 or l (L) for long (a/b)
        if (check == 0 or check == 's' or check == 'short'):
            if (isinstance(mono_coeff, int) or 
                (isinstance(mono_coeff, Fraction) and mono_coeff.denominator == 1)):
                explict_form = f'{mono_coeff} '
            elif (len(str(float(mono_coeff)).split('.')[1]) == 1):
                explict_form = f'{mono_coeff:.1f} '
            else:
                explict_form = f'{float(mono_coeff):.2f} '
        if (check == 1 or check == 'l' or check == 'long'):
            explict_form = f'{mono_coeff} '

    for i in range(len(mono_term)):
        if (mono_term[i] == 1):
            explict_form += f'{vars[i]}'
            first_non_zero = i
            break
        elif (mono_term[i] >= 2):
            explict_form += f'{vars[i]}^{mono_term[i]}'
            first_non_zero = i
            break

    for i in range(first_non_zero+1, len(mono_term)):
        if (mono_term[i] == 1):
            explict_form += f' {vars[i]}'
        elif (mono_term[i] >= 2):
            explict_form += f' {vars[i]}^{mono_term[i]}'

    return explict_form


def sort_polynomial(poly: dict) -> dict:
    poly_lex = dict(sorted(poly.items(), reverse=True))
    return poly_lex


def polynomial_explicit_form(poly: list, check='l'):
    if (poly[0] == {}):
        return '0'

    poly[0] = sort_polynomial(poly[0])

    vars = poly[1]
    poly = poly[0]
    
    poly_terms = list(poly.keys()) 
    poly_coeffs = list(poly.values())

    explicit_form = ''

    for i in range(len(poly_terms)):
        if (i == 0):
            current_term = poly_terms[i]
            current_coeff = poly_coeffs[i]
            current_mono = {current_term: abs(current_coeff)}
            current_explicit_form = monomial_explicit_form_unsigned((current_mono, vars), check)
            if (current_coeff < 0):
                current_explicit_form = '-' + current_explicit_form
            explicit_form += current_explicit_form
        else:
            current_term = poly_terms[i]
            current_coeff = poly_coeffs[i]
            current_mono = {current_term: abs(current_coeff)}
            current_explicit_form = monomial_explicit_form_unsigned((current_mono, vars), check)
            if (current_coeff < 0):
                # current_explicit_form = '  -  ' + current_explicit_form
                current_explicit_form = ' - ' + current_explicit_form
            else:
                # current_explicit_form = '  +  ' + current_explicit_form
                current_explicit_form = ' + ' + current_explicit_form
            explicit_form += current_explicit_form

    return explicit_form


