# design/exporter.py
import os
import trimesh
from datetime import datetime


def export_gripper(mesh, params, output_dir="outputs/stl"):
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"gripper_L{params.finger_length_mm}_T{params.finger_thickness_mm}_J{params.num_joints}_{timestamp}.stl"
    path = os.path.join(output_dir, filename)

    mesh.export(path)
    print(f"Exported: {path}")
    return path