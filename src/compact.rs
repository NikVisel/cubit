use num_complex::Complex64;

pub struct CompactSpace {
    pub dimensions: usize,
    pub euler_characteristic: i32,
}

impl CompactSpace {
    pub fn new() -> Self {
        // Standard Calabi-Yau manifold used in string theory
        Self {
            dimensions: 6,
            euler_characteristic: -6, // This leads to 3 generations of particles
        }
    }

    /// Calculates the number of Fermion Generations: N = |Chi| / 2
    pub fn calculate_generations(&self) -> usize {
        (self.euler_characteristic.abs() / 2) as usize
    }

    /// The "Volume" of the hidden dimensions as a function of the String Coupling
    pub fn hidden_volume(&self, tau: Complex64) -> f64 {
        // Volume is proportional to Im(tau)^3 in certain models
        tau.im.powi(3)
    }
}
