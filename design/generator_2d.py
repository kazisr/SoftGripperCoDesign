# design/generator_2d.py
from shapely.geometry import Polygon
from shapely.ops import unary_union
import numpy as np
from .parameter_schema import GripperParams


def generate_finger_profile(params: GripperParams):
    """Generate 2D side profile of one finger with flexure joints"""
    L = params.finger_length_mm
    T = params.finger_thickness_mm
    gap = params.joint_gap_mm
    nj = params.num_joints

    # Start with base rectangle
    base = Polygon([
        (0, 0),
        (L, 0),
        (L, T),
        (0, T)
    ])

    # Create joint cuts
    joint_width = L / (nj + 1)
    cuts = []
    for i in range(1, nj + 1):
        x = i * joint_width
        cut = Polygon([
            (x - gap / 2, 0),
            (x + gap / 2, 0),
            (x + gap / 2, T),
            (x - gap / 2, T)
        ])
        cuts.append(cut)

    # Subtract all cuts and merge back to single Polygon
    profile = base
    for cut in cuts:
        profile = profile.difference(cut)

    # FIX: If multiple pieces, merge into one
    if profile.geom_type == 'MultiPolygon':
        profile = unary_union(profile)

    # Ensure it's a single Polygon
    if profile.geom_type == 'MultiPolygon':
        profile = Polygon(profile.convex_hull)  # fallback
    elif profile.geom_type != 'Polygon':
        raise ValueError(f"Unexpected geometry type: {profile.geom_type}")

    return profile