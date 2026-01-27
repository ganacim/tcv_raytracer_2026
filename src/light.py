from .vector3d import Vector3D
from .base import Color

class PointLight:
    def __init__(self, position: Vector3D, color: Color, intensity: float = 1.0):
        self.position = position  # position is a Vector3
        self.color = color  # color is a Color
        self.intensity = intensity  # intensity is a float