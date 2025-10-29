# design/extruder_3d.py
import trimesh
import numpy as np
from .parameter_schema import GripperParams
from .generator_2d import generate_finger_profile

def extrude_finger(params: GripperParams):
    """Extrude 2D profile into 3D finger"""
    profile_2d = generate_finger_profile(params)
    width = params.finger_width_mm

    # Get exterior coords
    coords = np.array(profile_2d.exterior.coords)
    x, y = coords[:, 0], coords[:, 1]

    # Create extrusion path along Z (width)
    mesh = trimesh.creation.extrude_polygon(profile_2d, height=width)
    return mesh