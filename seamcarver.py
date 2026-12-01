#!/usr/bin/env python3

from PIL import Image
from picture import Picture

class SeamCarver(Picture):
    def energy(self, i: int, j: int) -> float:
        width = self.width()
        height = self.height()

        if not (0 <= i < width and 0 <= j < height):
            raise IndexError("Pixel coordinates out of bounds")

        left = self[(i - 1) % width, j]
        right = self[(i + 1) % width, j]

        up = self[i, (j - 1) % height]
        down = self[i, (j + 1) % height]

        dx = sum((right[k] - left[k]) ** 2 for k in range(3))
        dy = sum((down[k] - up[k]) ** 2 for k in range(3))

        return (dx + dy) ** 0.5

    def find_vertical_seam(self) -> list[int]:
        width = self.width()
        height = self.height()

        cumulative = [[0 for x in range(width)] for y in range(height)]

        for x in range(width):
            cumulative[0][x] = self.energy(x, 0)

        for y in range(1, height):
            for x in range(width):
                smallest_value = cumulative[y - 1][x]

                if x > 0:
                    smallest_value = min(smallest_value, cumulative[y - 1][x - 1])

                if x < width - 1:
                    smallest_value = min(smallest_value, cumulative[y - 1][x + 1])

                cumulative[y][x] = self.energy(x, y) + smallest_value

        smallest_position = 0

        for x in range(1, width):
            if cumulative[height - 1][x] < cumulative[height - 1][smallest_position]:
                smallest_position = x

        path = [smallest_position]

        for y in range(height - 1, 0, -1):
            candidates = [
                x for x in range(max(0, smallest_position - 1),
                                 min(width, smallest_position + 2))
            ]

            best_position = candidates[0]

            for x in candidates:
                if cumulative[y - 1][x] < cumulative[y - 1][best_position]:
                    best_position = x

            smallest_position = best_position
            path.append(smallest_position)

        path.reverse()

        return path

    def find_horizontal_seam(self) -> list[int]:
        transposed = self.transposed_copy()
        return transposed.find_vertical_seam()

    def remove_vertical_seam(self, seam: list[int]):
        if self.width() <= 1:
            raise SeamError()

        if len(seam) != self.height():
            raise SeamError()

        for y in range(self.height()):
            if seam[y] < 0 or seam[y] >= self.width():
                raise SeamError()

            if y > 0 and abs(seam[y] - seam[y - 1]) > 1:
                raise SeamError()

        for y in range(self.height()):
            for x in range(seam[y], self.width() - 1):
                self[x, y] = self[x + 1, y]

        for y in range(self.height()):
            del self[self.width() - 1, y]

        self._width -= 1

    def remove_horizontal_seam(self, seam: list[int]):
        transposed = self.transposed_copy()
        transposed.remove_vertical_seam(seam)

        restored = transposed.transposed_copy()
        self.clear()
        self.update(restored)
        self._width = restored.width()
        self._height = restored.height()

    def transposed_copy(self):
        image = self.picture()
        return SeamCarver(image.transpose(Image.Transpose.TRANSPOSE))

class SeamError(Exception):
    pass
