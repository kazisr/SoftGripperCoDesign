# app/viz.py
import os

import matplotlib.pyplot as plt
from shapely.geometry import Polygon, MultiPolygon


def plot_2d_profile(profile, params, save_path=None):
    fig, ax = plt.subplots()

    # Handle MultiPolygon
    if isinstance(profile, MultiPolygon):
        for poly in profile.geoms:
            x, y = poly.exterior.xy
            ax.fill(x, y, alpha=0.6, fc='lightblue', ec='black')
    else:
        x, y = profile.exterior.xy
        ax.fill(x, y, alpha=0.6, fc='lightblue', ec='black', label='Finger Profile')

    ax.set_title(f"Gripper Finger (L={params.finger_length_mm}mm, J={params.num_joints})")
    ax.set_xlabel("Length (mm)")
    ax.set_ylabel("Thickness (mm)")
    ax.set_aspect('equal')
    ax.grid(True)
    ax.legend()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"2D plot saved: {save_path}")
    else:
        plt.show()
    plt.close()