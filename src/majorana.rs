use num_complex::Complex64;
use num_traits::Zero;
use num_complex::ComplexFloat;

pub struct MajoranaStar {
    pub x: f64,
    pub y: f64,
    pub z: f64,
}

pub fn inverse_stereographic(z: Complex64) -> MajoranaStar {
    if z.is_nan() || z.re.is_infinite() || z.im.is_infinite() {
        return MajoranaStar { x: 0.0, y: 0.0, z: -1.0 };
    }
    
    let norm_sq = z.re * z.re + z.im * z.im;
    let x = 2.0 * z.re / (1.0 + norm_sq);
    let y = 2.0 * z.im / (1.0 + norm_sq);
    let z_coord = (1.0 - norm_sq) / (1.0 + norm_sq);
    
    MajoranaStar { x, y, z: z_coord }
}

/// Simple Durand-Kerner algorithm to find all complex roots of a polynomial.
/// p(z) = a_n*z^n + ... + a_1*z + a_0
pub fn find_roots(coeffs: &[Complex64]) -> Vec<Complex64> {
    let n = coeffs.len() - 1;
    if n == 0 { return vec![]; }
    
    // Normalize coefficients so a_n = 1
    let a_n = coeffs[n];
    let poly: Vec<Complex64> = coeffs.iter().map(|&c| c / a_n).collect();
    
    // Initial guesses for roots: dispersed around unit circle
    let mut roots: Vec<Complex64> = (0..n)
        .map(|i| {
            let angle = 2.0 * std::f64::consts::PI * (i as f64) / (n as f64);
            Complex64::from_polar(0.4, angle + 0.5) // radius 0.4 with offset
        })
        .collect();
    
    // Iteration
    for _ in 0..100 {
        let mut max_diff = 0.0;
        let mut new_roots = roots.clone();
        
        for i in 0..n {
            let mut p_z = Complex64::zero();
            for (j, &c) in poly.iter().enumerate() {
                p_z += c * roots[i].powi(j as i32);
            }
            
            let mut denominator = Complex64::new(1.0, 0.0);
            for j in 0..n {
                if i != j {
                    denominator *= roots[i] - roots[j];
                }
            }
            
            let delta = p_z / denominator;
            new_roots[i] = roots[i] - delta;
            let d_norm = delta.norm();
            if d_norm > max_diff { max_diff = d_norm; }
        }
        roots = new_roots;
        if max_diff < 1e-10 { break; }
    }
    
    roots
}

pub fn extract_stars(state_vector: &[Complex64]) -> Vec<MajoranaStar> {
    let n = state_vector.len() - 1;
    let mut poly_coeffs = Vec::with_capacity(n + 1);
    
    for k in 0..=n {
        let binomial = binomial_coeff(n, k);
        let prefactor = if k % 2 == 1 { -1.0 } else { 1.0 } * binomial.sqrt();
        // In Python: vector_val = coeffs[self.N - k]
        let vector_val = state_vector[n - k];
        poly_coeffs.push(vector_val * prefactor);
    }
    
    let roots = find_roots(&poly_coeffs);
    roots.into_iter().map(inverse_stereographic).collect()
}

fn binomial_coeff(n: usize, k: usize) -> f64 {
    if k > n { return 0.0; }
    let mut res = 1.0;
    for i in 0..k {
        res = res * (n - i) as f64 / (i + 1) as f64;
    }
    res
}
