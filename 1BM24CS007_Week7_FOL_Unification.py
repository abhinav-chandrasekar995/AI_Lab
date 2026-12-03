# Implementation of Unification Algorithm in FOL


# Check whether a term is a variable
def is_variable(x):
    return isinstance(x, str) and x.startswith("?")


# Split arguments while considering nested functions
def split_args(s):

    if not s.strip():
        return []

    args = []
    start = 0
    depth = 0

    for i, ch in enumerate(s):

        if ch == '(':
            depth += 1

        elif ch == ')':
            depth -= 1

        elif ch == ',' and depth == 0:
            args.append(s[start:i].strip())
            start = i + 1

    args.append(s[start:].strip())

    return args


# Parse predicate and function expressions
def parse(expr):

    expr = expr.strip()

    if '(' not in expr:
        return expr

    name, rest = expr.split('(', 1)
    rest = rest[:-1]

    return tuple(
        [name.strip()] +
        [parse(x) for x in split_args(rest)]
    )


# Apply existing substitutions
def apply_substitution(expr, subst):

    if is_variable(expr):

        if expr in subst:
            return apply_substitution(subst[expr], subst)

        return expr

    if isinstance(expr, tuple):
        return (expr[0],) + tuple(
            apply_substitution(x, subst) for x in expr[1:]
        )

    return expr


# Occurs check
def occurs(var, expr, subst):

    expr = apply_substitution(expr, subst)

    if var == expr:
        return True

    if isinstance(expr, tuple):
        return any(occurs(var, x, subst) for x in expr[1:])

    return False


# Recursively unify two expressions
def unify_terms(x, y, subst):

    x = apply_substitution(x, subst)
    y = apply_substitution(y, subst)

    # If both expressions are identical
    if x == y:
        return True

    # If x is a variable
    if is_variable(x):

        if occurs(x, y, subst):
            return False

        subst[x] = y
        return True

    # If y is a variable
    if is_variable(y):

        if occurs(y, x, subst):
            return False

        subst[y] = x
        return True

    # If both are compound expressions
    if isinstance(x, tuple) and isinstance(y, tuple):

        # Check names and number of arguments
        if x[0] != y[0] or len(x) != len(y):
            return False

        # Recursively unify corresponding arguments
        for a, b in zip(x[1:], y[1:]):

            if not unify_terms(a, b, subst):
                return False

        return True

    return False


# Main Unification Algorithm
def unify(p1, p2):

    subst = {}

    if not unify_terms(p1, p2, subst):
        return "FAILURE"

    if not subst:
        return "NIL"

    return {
        var: apply_substitution(value, subst)
        for var, value in subst.items()
    }


# Convert internal representation into readable expression
def format_expr(expr):

    if isinstance(expr, tuple):
        return expr[0] + "(" + ", ".join(
            format_expr(x) for x in expr[1:]
        ) + ")"

    return expr


# Main Program
print("UNIFICATION ALGORITHM")

p1 = parse(input("Enter first predicate: "))
p2 = parse(input("Enter second predicate: "))

result = unify(p1, p2)

print("\nUnification Result:")

if result == "FAILURE":
    print("FAILURE")

elif result == "NIL":
    print("NIL")

else:
    for variable, value in result.items():
        print(variable, "=", format_expr(value))
