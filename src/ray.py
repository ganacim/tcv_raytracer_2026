class Ray:
    def __init__(self, origin, direction):
        self.origin = origin
        self.direction = direction.normalize()
        self.depth = 0  # for recursion depth if needed
        self.max_depth = 5  # default max depth

    def point_at_parameter(self, t):
        return self.origin + self.direction * t