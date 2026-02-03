import numpy as np
import matplotlib.pyplot as plt

def plot_stars(stars, title="GSO Protected Majorana Stars"):
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # Draw Sphere Wireframe
    u, v = np.mgrid[0:2*np.pi:30j, 0:np.pi:15j]
    x = np.cos(u)*np.sin(v)
    y = np.sin(u)*np.sin(v)
    z = np.cos(v)
    ax.plot_wireframe(x, y, z, color="gray", alpha=0.1)
    
    # Plot Stars
    stars = np.array(stars)
    ax.scatter(stars[:,0], stars[:,1], stars[:,2], s=300, c='gold', edgecolors='black', marker='*', label='Majorana Stars')
    
    # Plot Mean Spin Vector
    mean_dir = np.mean(stars, axis=0)
    mean_dir = mean_dir / np.linalg.norm(mean_dir)
    ax.quiver(0, 0, 0, mean_dir[0], mean_dir[1], mean_dir[2], color='red', length=1.2, arrow_length_ratio=0.1, label='Coherent Spin Direction')

    ax.set_title(title, fontsize=15)
    ax.set_xlim([-1, 1]); ax.set_ylim([-1, 1]); ax.set_zlim([-1, 1])
    ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    # Data from Rust output
    gso_stars = [
        (0.737, 0.622, -0.263),
        (0.739, 0.620, -0.263),
        (0.739, 0.622, -0.260),
        (0.740, 0.620, -0.261),
        (0.737, 0.623, -0.261)
    ]
    plot_stars(gso_stars)
