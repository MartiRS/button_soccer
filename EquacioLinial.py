import math


class EquacioLinial:
    @staticmethod
    def angle_from_first_point_to_second_point(x0,y0, x, y):
        dx = x - x0
        dy = y - y0
        return math.degrees(math.atan2(dy, dx))