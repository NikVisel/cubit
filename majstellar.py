import torch
import numpy as np
import matplotlib.pyplot as plt
from e3nn import o3
from scipy.special import binom

class MajoranaVisualizer:
    def __init__(self, spin_j: float):
        """
        Tools to visualize Spin-J states as points on a sphere.
        spin_j: The spin (e.g., 0.5, 1.5, 2.5).
        """
        self.J = spin_j
        self.N = int(2 * spin_j)  # Number of stars (degree of polynomial)
        
        # Define the Irrep for this spin
        # Note: e3nn usually deals with real representations for integer L, 
        # but for general spin logic, we work in the complex basis.
        self.dim = self.N + 1

    def veronese_map(self, alpha: complex, beta: complex) -> torch.Tensor:
        """
        Projects a fundamental Spin-1/2 state [alpha, beta] into the 
        Spin-J "Collinear" subspace.
        
        This implements the logic: High Spin = Symmetrized product of 2J copies.
        Mathematically, the coefficients are:
        c_m = sqrt(Binomial(N, k)) * alpha^(N-k) * beta^k
        """
        coeffs = []
        # Loop from m = -J to +J (mapped to k = 0 to N)
        for k in range(self.N + 1):
            # Binomial coefficient weighting is required for the tensor product
            weight = np.sqrt(binom(self.N, k))
            
            # The "Collinear" constraint term
            term = weight * (alpha ** (self.N - k)) * (beta ** k)
            coeffs.append(term)
            
        return torch.tensor(coeffs, dtype=torch.cfloat)

    def extract_stars(self, state_vector: torch.Tensor):
        """
        Given a generic Spin-J vector (complex), find its Majorana Stars.
        
        Algorithm:
        1. Construct the Majorana Polynomial P(z).
        2. Find roots of P(z).
        3. Inverse Stereographic project roots to Sphere.
        """
        coeffs = state_vector.numpy()
        
        # The Majorana Polynomial Coefficients a_k
        # P(z) = sum_{k=0}^{2J} (-1)^(k) * sqrt(binom(2J, k)) * c_{J-k} * z^k
        # Note: The mapping between vector indices and polynomial powers 
        # requires careful phase and binomial normalization.
        
        poly_coeffs = []
        
        # We iterate to build the polynomial c_0 + c_1 z + ... + c_n z^n
        # The standard formula relates vector component m to z-power.
        # Let's use the explicit form derived from the overlap <z|psi> = 0
        
        for k in range(self.N + 1):
            # c_k corresponds to the vector component
            # We need to un-weight the binomial prefactor used in the basis
            prefactor = (-1)**k * np.sqrt(binom(self.N, k))
            
            # In standard physics basis |J, m>, m goes from J down to -J
            # vector index 0 -> m = J
            # vector index N -> m = -J
            vector_val = coeffs[self.N - k] 
            
            poly_term = prefactor * vector_val
            poly_coeffs.append(poly_term)

        # numpy.roots expects coefficients from highest power to lowest: [z^N, ..., z^0]
        # Our loop built them 0..N, so we reverse
        roots = np.roots(poly_coeffs[::-1])
        
        stars = []
        for z in roots:
            stars.append(self.inverse_stereographic(z))
            
        return np.array(stars)

    def inverse_stereographic(self, z):
        """Maps complex number z to (x, y, z) on unit sphere."""
        if np.isinf(z):
            return np.array([0.0, 0.0, -1.0]) # South pole (convention varies)
            
        x = 2 * z.real / (1 + np.abs(z)**2)
        y = 2 * z.imag / (1 + np.abs(z)**2)
        Z_coord = (1 - np.abs(z)**2) / (1 + np.abs(z)**2)
        return np.array([x, y, Z_coord])

    def plot_stars(self, stars, title="Majorana Stars"):
        fig = plt.figure(figsize=(8, 8))
        ax = fig.add_subplot(111, projection='3d')
        
        # Draw Sphere Wireframe
        u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
        x = np.cos(u)*np.sin(v)
        y = np.sin(u)*np.sin(v)
        z = np.cos(v)
        ax.plot_wireframe(x, y, z, color="gray", alpha=0.1)
        
        # Plot Stars
        # We add small random jitter just in case they overlap perfectly (to see them)
        jitter = np.random.normal(0, 0.02, stars.shape)
        ax.scatter(stars[:,0], stars[:,1], stars[:,2], s=200, c='red', marker='*', label='Stars')
        
        # Plot the "Mean" direction arrow
        mean_dir = np.mean(stars, axis=0)
        mean_dir = mean_dir / np.linalg.norm(mean_dir)
        ax.quiver(0, 0, 0, mean_dir[0], mean_dir[1], mean_dir[2], color='blue', length=1.2, label='Spin Vector')

        ax.set_title(title)
        ax.set_xlim([-1, 1]); ax.set_ylim([-1, 1]); ax.set_zlim([-1, 1])
        plt.legend()
        plt.show()

# --- DEMONSTRATION ---

def run_demo():
    print("--- 1. Initializing Spin 2.5 (Dimension 6) ---")
    viz = MajoranaVisualizer(spin_j=2.5)
    
    print("\n--- 2. Generating 'Collinear' Weight ---")
    # We create a random Spin-1/2 spinor (alpha, beta)
    # This represents ONE direction in space.
    alpha = np.random.randn() + 1j * np.random.randn()
    beta = np.random.randn() + 1j * np.random.randn()
    
    # Normalize
    norm = np.sqrt(abs(alpha)**2 + abs(beta)**2)
    alpha /= norm; beta /= norm
    
    print(f"Source Spinor: a={alpha:.2f}, b={beta:.2f}")
    
    # Map it to Spin 2.5 using Veronese map
    # This creates a vector of size 6
    high_dim_vector = viz.veronese_map(alpha, beta)
    
    print(f"Generated High-Dim Vector (Size {len(high_dim_vector)}):")
    print(high_dim_vector)
    
    print("\n--- 3. Extracting Stars ---")
    # If the theory holds, ALL 5 stars should be at the exact same location
    # because we constructed it from a single source.
    stars = viz.extract_stars(high_dim_vector)
    
    print("Star Coordinates (x, y, z):")
    print(stars)
    
    # Verify Collinearity
    std_dev = np.std(stars, axis=0)
    print(f"\nSpread of stars (Standard Deviation): {np.mean(std_dev):.6f}")
    if np.mean(std_dev) < 1e-5:
        print("SUCCESS: Stars are perfectly collinear (Single Point).")
    else:
        print("NOTE: Stars are spread out (Complex State).")

    print("\nVisualizing...")
    viz.plot_stars(stars, title=f"Spin 2.5 generated from single Spin-1/2\n(Collinear Check)")

if __name__ == "__main__":
    run_demo()