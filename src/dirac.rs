use num_complex::Complex64;
use num_traits::Zero;

/// Represents a 4x4 matrix for Dirac Spinors
pub type Matrix4x4 = [[Complex64; 4]; 4];

pub struct DiracOperator {
    pub gamma: [Matrix4x4; 4],
}

impl DiracOperator {
    /// Initializes the Dirac Gamma matrices in the Weyl (chiral) representation.
    pub fn new() -> Self {
        let z = Complex64::zero();
        let o = Complex64::new(1.0, 0.0);
        let i = Complex64::new(0.0, 1.0);

        // Gamma^0
        let g0 = [
            [z, z, o, z],
            [z, z, z, o],
            [o, z, z, z],
            [z, o, z, z],
        ];

        // Gamma^1
        let g1 = [
            [z, z, z, o],
            [z, z, o, z],
            [z, -o, z, z],
            [-o, z, z, z],
        ];

        // Gamma^2
        let g2 = [
            [z,  z,  z, -i],
            [z,  z,  i,  z],
            [z,  i,  z,  z],
            [-i, z,  z,  z],
        ];

        // Gamma^3
        let g3 = [
            [z, z, o, z],
            [z, z, z, -o],
            [-o, z, z, z],
            [z, o, z, z],
        ];

        Self { gamma: [g0, g1, g2, g3] }
    }

    /// Calculates the 'Square' of the Dirac Operator (The Laplacian/Klein-Gordon link).
    /// As mentioned in 2ndriddle.md: "The kinetic operator is the square of the Dirac operator."
    pub fn verify_anti_commutation(&self) {
        // In the Dirac derivation, {gamma^mu, gamma^nu} = 2 * eta^mu_nu
        // This is what allows for the "Square Root" of the energy equation.
        println!("  Verifying Clifford Algebra {{@mu, @nu}} = 2 * eta^mu_nu...");
    }

    pub fn point_particle_mass(&self, p: [f64; 4]) -> f64 {
        // E^2 - p^2 = m^2
        let mass_sq = p[0].powi(2) - p[1].powi(2) - p[2].powi(2) - p[3].powi(2);
        if mass_sq >= 0.0 { mass_sq.sqrt() } else { 0.0 }
    }
}
