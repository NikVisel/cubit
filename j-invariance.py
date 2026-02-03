import cmath

def j_invariant(tau):
    # 1. Check valid input (Imaginary part must be positive)
    if tau.imag <= 0:
        raise ValueError("Tau must have a positive imaginary part")

    # 2. Calculate q (The Nome)
    # q = e^(2 * pi * i * tau)
    q = cmath.exp(2 * cmath.pi * 1j * tau)

    # 3. Handle the pole (if q is too close to 0)
    if abs(q) == 0:
        return float('inf')

    # 4. The Series Expansion (Truncated for approximation)
    # j(q) = 1/q + 744 + 196884*q + ...
    
    term_neg1 = 1 / q
    term_0    = 744
    term_1    = 196884 * q
    term_2    = 21493760 * (q**2)
    term_3    = 864299970 * (q**3)
    
    # Sum them up
    j_val = term_neg1 + term_0 + term_1 + term_2 + term_3
    
    return j_val

# Example Usage:
# i (sqrt(-1)) corresponds to a square lattice. 
# The j-invariant of i is known to be exactly 1728.
tau = 1j 
print(f"j(i) = {j_invariant(tau)}")