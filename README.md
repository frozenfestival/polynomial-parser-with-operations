This was made in vanilla python with no imports other than Fraction from fractions.

This program accepts inputs of multivariable polynomials in terms of 4 variable types:
1. Constants: This is just a constant term.
2. Regular variables: Stuff like a, b, c, x, y, z. Will accept any lowercase or capital letter, so 52 possibilities.
3. Index variables: Stuff like x0, x5, x23. The x can be any letter, but if you have multiple xi, they must all be the same letter x.
4. Sub index variables: Exactly the same as the index variables, just with x_i instead of xi.

All of these will have their type preserved when a constant is added or multiplied to them.
Other than the constant term, every term in a polynomial must be of the same type.

parser_while_loop_implementation is where you go to actually use this program.
