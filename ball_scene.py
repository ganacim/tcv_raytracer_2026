# defines a scene with a ball using implicit function
import math
from src.base import BaseScene, Color
from src.shapes import Ball, Plane
from src.camera import Camera
from src.vector3d import Vector3D
from src.light import PointLight

# class name should be Scene
class Scene(BaseScene):
    def __init__(self):
        super().__init__("Ball Scene")

        # light blue background
        self.background = Color(0.7, 0.8, 1)
        self.camera = Camera(
            eye=Vector3D(1, 0, .3)*10.0,
            look_at=Vector3D(0, 0, 1.8),
            up=Vector3D(0, 0, 1),
            fov=45,
            aspect_ratio=4/3,
            img_width=800,
            img_height=600
        )
        self.lights = [
            # add a point light
            PointLight(position=Vector3D(0, 1, 1)*10, intensity=Color(1, 1, 1))
        ]
        self.add(Ball(center=Vector3D(0, 0, 1), radius=1), Color(0.5, 0, 0))  # Red ball
        self.add(Ball(center=Vector3D(-1, -1, math.sqrt(2)), radius=math.sqrt(2)), Color(0, 0, 0.5))  # Blue ball
        self.add(Plane(point=Vector3D(0, 0, 0), normal=Vector3D(0, 0, 1)), Color(0.8, 0.8, 0.8))  # Gray ground plane