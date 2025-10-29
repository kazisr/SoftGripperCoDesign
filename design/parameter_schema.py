# design/parameter_schema.py
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class GripperParams:
    finger_length_mm: float = 80.0
    finger_thickness_mm: float = 8.0
    num_joints: int = 3
    joint_gap_mm: float = 2.0
    finger_width_mm: float = 20.0
    spread_angle_deg: float = 30.0
    material_E_MPa: float = 1.0  # Soft material

    def to_vector(self) -> List[float]:
        return [
            self.finger_length_mm,
            self.finger_thickness_mm,
            self.num_joints,
            self.joint_gap_mm,
            self.finger_width_mm,
            self.spread_angle_deg,
            self.material_E_MPa
        ]

    @staticmethod
    def from_vector(vec: List[float]) -> 'GripperParams':
        return GripperParams(
            finger_length_mm=vec[0],
            finger_thickness_mm=vec[1],
            num_joints=int(vec[2]),
            joint_gap_mm=vec[3],
            finger_width_mm=vec[4],
            spread_angle_deg=vec[5],
            material_E_MPa=vec[6]
        )

# Bounds for RL (min, max)
PARAM_BOUNDS = {
    'finger_length_mm': (50, 120),
    'finger_thickness_mm': (4, 15),
    'num_joints': (1, 5),
    'joint_gap_mm': (1, 4),
    'finger_width_mm': (10, 30),
    'spread_angle_deg': (10, 60),
    'material_E_MPa': (0.1, 5.0)
}