from .base import Color, CastEpsilon, Material
from .ray import Ray
from .vector3d import Vector3D

class SimpleMaterial(Material):
    def __init__(self,
                ambient_coefficient: float,
                diffuse_coefficient: float,
                diffuse_color: Color,
                specular_coefficient: float,
                specular_color: Color,
                specular_shininess: float = 32
    ):
        super().__init__()
        self.ambient_coefficient = ambient_coefficient
        self.diffuse_coefficient = diffuse_coefficient
        self.diffuse_color = diffuse_color
        self.specular_coefficient = specular_coefficient
        self.specular_color = specular_color
        self.specular_shininess = specular_shininess

    def shade(self, hit_record, scene):
        shaded_color = Color(0, 0, 0)
        # Ambient component
        amb_color = scene.ambient_light * self.ambient_coefficient 
        for light in scene.lights:
            light_vector = light.position - hit_record.point

            # Diffuse component
            light_dir = light_vector.normalize()
            diff_intensity = max(hit_record.normal.dot(light_dir), 0)
            diff_color = (self.diffuse_color @ light.color) * (self.diffuse_coefficient * diff_intensity)

            # Specular component
            view_dir = (scene.camera.eye - hit_record.point).normalize()
            reflect_dir = (hit_record.normal * 2 * hit_record.normal.dot(light_dir) - light_dir).normalize()
            spec_intensity = max(view_dir.dot(reflect_dir), 0) ** self.specular_shininess
            spec_color = (self.specular_color @ light.color) * self.specular_coefficient * spec_intensity

            # Accumulate color contributions
            shaded_color += (amb_color + diff_color + spec_color) * light.intensity

        return shaded_color

class SimpleMaterialWithShadows(SimpleMaterial):
    def __init__(self, ambient_coefficient: float, diffuse_coefficient: float, diffuse_color: Color, specular_coefficient: float, specular_color: Color, specular_shininess: float = 32):
        super().__init__(ambient_coefficient, diffuse_coefficient, diffuse_color, specular_coefficient, specular_color, specular_shininess)

    def shade(self, hit_record, scene):
        shaded_color = Color(0, 0, 0)
        # Ambient component
        amb_color = scene.ambient_light * self.ambient_coefficient 
        for light in scene.lights:
            light_vector = light.position - hit_record.point

            # add ambient component once
            shaded_color += amb_color * light.intensity

            # Shadow check
            shadow_ray = Ray(hit_record.point + hit_record.normal * CastEpsilon, light_vector.normalize())
            shadow_hit = scene.hit(shadow_ray)
            if shadow_hit.hit and shadow_hit.t < light_vector.length():
                continue  # In shadow, skip this light

            # Diffuse component
            light_dir = light_vector.normalize()
            diff_intensity = max(hit_record.normal.dot(light_dir), 0)
            diff_color = (self.diffuse_color @ light.color) * (self.diffuse_coefficient * diff_intensity)

            # Specular component
            view_dir = (scene.camera.eye - hit_record.point).normalize()
            reflect_dir = (hit_record.normal * 2 * hit_record.normal.dot(light_dir) - light_dir).normalize()
            spec_intensity = max(view_dir.dot(reflect_dir), 0) ** self.specular_shininess
            spec_color = (self.specular_color @ light.color) * self.specular_coefficient * spec_intensity

            # Accumulate color contributions
            shaded_color += (diff_color + spec_color) * light.intensity

        return shaded_color