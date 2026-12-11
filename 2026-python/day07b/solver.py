from fractions import Fraction


def frac(n: float | Fraction, d: float | Fraction = 1) -> Fraction:
    if isinstance(n, float):
        n = Fraction(repr(n))
    if isinstance(d, float):
        d = Fraction(repr(d))
    return Fraction(n, d)


type Vec = tuple[Fraction, Fraction]


def vec(x: float | Fraction, y: float | Fraction) -> Vec:
    return (frac(x), frac(y))


def vec_add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1])


def vec_scale(c: Fraction, v: Vec) -> Vec:
    return (c * v[0], c * v[1])


def vec_round(v: Vec) -> tuple[int, int]:
    return (round(v[0]), round(v[1]))


# A linear combination equation with vector values. A pair of:
#   - left side: variable names mapped to their coefficients/scale factors.
#   - right side: constant vector value
type Equation = tuple[dict[str, Fraction], Vec]


def equation_scale(c: Fraction, eq: Equation) -> Equation:
    return ({k: c * v for k, v in eq[0].items()}, vec_scale(c, eq[1]))


def equation_add(a: Equation, b: Equation) -> Equation:
    keys = set(a[0].keys()) | set(b[0].keys())
    lhs: dict[str, Fraction] = {}
    for k in keys:
        lhs[k] = a[0].get(k, frac(0)) + b[0].get(k, frac(0))

    rhs = vec_add(a[1], b[1])

    return (lhs, rhs)


def equation_prune(eq: Equation) -> Equation:
    """
    Remove any zero terms from the lhs.
    """
    lhs, rhs = eq
    lhs = {k: v for k, v in lhs.items() if v != 0}
    return (lhs, rhs)


def solve(
    equations: list[Equation],
) -> tuple[dict[str, Vec], set[str]]:
    """
    Solve a linear system of equations with vector values. Allows for free
    variables.

    This algorithm uses zero values to determine whether variables are free or
    not. For precision reasons, we use Fraction values rather than POD.

    Args:
        equations: a list of linear equations. Assumes that no coefficients
        are zero.

    Returns:
        a pair of:
            - a mapping of variable names to constant values
            - a set of variables whose value can't be determined
    """

    # This contains reduced equations, one for each variable. These are
    # essentially pivot rows in Gauss-Jordan elimination, i.e., for each
    # variable, the lhs of the corresponding entry in this dict will consist of:
    #
    # - the coefficient 1 for the key variable (the pivot)
    # - coefficients for free variables, if any. Once elimination is complete,
    #   there should be no more free variables, but some may remain if there
    #   aren't enough equations to satisfy all unknowns.
    all_reduced: dict[str, Equation] = {}

    for eq in equations:
        # Substitute known values into this equation.
        variables = list(eq[0])
        for var in variables:
            # Example:
            # Suppose the current equation is 3a + 2b = 5, and the entry in
            # `all_reduced` for `b` that is b + 3c = 6. (The coefficient for
            # `b` is guaranteed to be 1).
            #
            # We want to update this equation to be 3a - 6c = -7.
            #
            # This is the same as:
            # - look up the equation for b (`other`)
            # - multiply `other` by the coefficient of `b` from first equation (`eq`)
            # - subtract the result from `eq`
            other = all_reduced.get(var, None)
            if other is None:
                continue

            coeff = eq[0][var]
            eq = equation_prune(equation_add(eq, equation_scale(-coeff, other)))

        # Sanity check: the equation might now be 0 = 0 if it's redundant,
        # or 0 = nonzero for contradictory equations:
        if not eq[0]:
            if eq[1] != vec(0, 0):
                raise RuntimeError("contradiction")

            # Skip this equation, it turned out to be redundant
            continue

        # Turn `eq` into an entry of `all_reduced`. We pick one of the free
        # variables currently in the equation; for consistency, let's just
        # always pick the one with coefficient of largest abs value. Because of
        # the substitution loop above, we are guaranteed that any of the free
        # variables will not be present in `all_reduced`.
        #
        # After making this choice, we normalize the equation by the coefficient
        # for that free variable.
        pivot_var = max(eq[0], key=lambda v: abs(eq[0][v]))
        eq = equation_scale(1 / eq[0][pivot_var], eq)

        # Now we need to make sure that this variable doesn't appear elsewhere
        # in `all_reduced`. We do this by Gaussian elimination.
        for other_var, other_eq in list(all_reduced.items()):
            other_pivot_coeff = other_eq[0].get(pivot_var, None)
            if not other_pivot_coeff:
                continue

            all_reduced[other_var] = equation_prune(
                equation_add(equation_scale(-other_pivot_coeff, eq), other_eq)
            )

        all_reduced[pivot_var] = eq

    known: dict[str, Vec] = {}
    for var, (lhs, rhs) in all_reduced.items():
        if len(lhs) == 1:
            known[var] = rhs

    all_vars = {v for eq in equations for v in eq[0]}
    unknown = all_vars - set(known.keys())

    return (known, unknown)


if __name__ == "__main__":
    # p = (q + r)/2,  s = (50, 10),  t = q + (25, 0),  q = (10, 4)
    eqs: list[Equation] = [
        (
            {"p": frac(1), "q": Fraction(-1, 2), "r": Fraction(-1, 2)},
            vec(0, 0),
        ),
        (
            {"s": frac(1)},
            vec(50, 10),
        ),
        (
            {"t": frac(1), "q": frac(-1)},
            vec(25, 0),
        ),
        (
            {"q": frac(1)},
            vec(10, 4),
        ),
    ]
    # r is unknown, so p is too
    print(solve(eqs))

    # Set r, so p is known too
    print(solve(eqs + [({"r": frac(1)}, vec(1, 1))]))

    # Indirect system:
    # t - u = (1, 0)
    # t + u = (3, 3)
    # -> t = (2, 3/2), u = (1, 3/2).
    print(
        solve(
            [
                ({"t": frac(1), "u": frac(-1)}, vec(1, 0)),
                ({"t": frac(1), "u": frac(1)}, vec(3, 3)),
            ]
        )
    )

    # Redundant system
    print(solve([({"a": frac(1)}, vec(3, 4)), ({"a": frac(2)}, vec(6, 8))]))

    # Contradicting system
    try:
        solve([({"a": frac(1)}, vec(3, 4)), ({"a": frac(1)}, vec(3, 5))])
    except RuntimeError as e:
        print("Expected error:", e)
