"""ЛР №4. Инкапсуляция, наследование и полиморфизм."""

from abc import ABC, abstractmethod
from math import hypot, pi


class Figure(ABC):
    def __init__(self, x, y):
        self._position = (x, y)

    @property
    def position(self):
        return self._position

    @abstractmethod
    def draw(self, axes):
        """Добавить фигуру на график."""


class Line(Figure):
    def __init__(self, x, y, end_x, end_y):
        super().__init__(x, y)
        self._end = (end_x, end_y)

    def draw(self, axes):
        x, y = self.position
        end_x, end_y = self._end
        axes.plot([x, end_x], [y, end_y], label="Линия")

    def length(self):
        x, y = self.position
        return hypot(self._end[0] - x, self._end[1] - y)


class Rectangle(Figure):
    def __init__(self, x, y, width, height):
        super().__init__(x, y)
        self._width, self._height = width, height

    def draw(self, axes):
        from matplotlib.patches import Rectangle as Patch
        axes.add_patch(Patch(self.position, self._width, self._height, fill=False))

    def area(self):
        return self._width * self._height


class Ellipse(Figure):
    def __init__(self, x, y, radius_x, radius_y):
        super().__init__(x, y)
        self._radius_x, self._radius_y = radius_x, radius_y

    def draw(self, axes):
        from matplotlib.patches import Ellipse as Patch
        axes.add_patch(Patch(self.position, 2 * self._radius_x, 2 * self._radius_y, fill=False))

    def area(self):
        return pi * self._radius_x * self._radius_y


def main():
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots()
    for figure in (Line(0, 0, 2, 1), Rectangle(2, 1, 3, 2), Ellipse(4, 4, 2, 1)):
        figure.draw(axes)
    axes.autoscale_view()
    axes.set_aspect("equal")
    fig.savefig("figures.png", dpi=150)


if __name__ == "__main__":
    main()
