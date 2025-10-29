# app/main.py
import argparse
from design.parameter_schema import GripperParams, PARAM_BOUNDS
from design.generator_2d import generate_finger_profile
from design.extruder_3d import extrude_finger
from design.exporter import export_gripper
from app.viz import plot_2d_profile
import os


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--visual-test', action='store_true')
    parser.add_argument('--length', type=float, default=80)
    parser.add_argument('--thickness', type=float, default=8)
    parser.add_argument('--joints', type=int, default=3)
    args = parser.parse_args()

    if args.visual_test:
        # Test with custom or default params
        params = GripperParams(
            finger_length_mm=args.length,
            finger_thickness_mm=args.thickness,
            num_joints=args.joints
        )

        print(f"Generating gripper: {params}")

        # 2D
        profile = generate_finger_profile(params)
        plot_2d_profile(profile, params, save_path="outputs/plots/profile_2d.png")

        # 3D
        mesh = extrude_finger(params)
        stl_path = export_gripper(mesh, params)

        print(f"Milestone 1 COMPLETE: {stl_path}")
        print("Open STL in MeshLab/Blender to verify!")


if __name__ == "__main__":
    main()