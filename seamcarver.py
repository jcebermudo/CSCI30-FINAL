#!/usr/bin/env python3

from picture import Picture

class SeamCarver(Picture):
    ## TO-DO: fill in the methods below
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

        smallest_position = min(
            range(width),
            key=lambda x: cumulative[height - 1][x]
        )

        path = [smallest_position]

        for y in range(height - 1, 0, -1):
            candidates = [
                x for x in range(max(0, smallest_position - 1),
                                min(width, smallest_position + 2))
            ]

            smallest_position = min(
                candidates,
                key=lambda x: cumulative[y - 1][x]
            )

            path.append(smallest_position)

        path.reverse()

        return path
        '''
        Return a sequence of indices representing the lowest-energy
        vertical seam

        Milestone 2 (pytest -m m2)
        '''
        '''raise NotImplementedError'''

    def find_horizontal_seam(self) -> list[int]:
        width = self.width()
        height = self.height()

        cumulative = [[0 for x in range(width)] for y in range(height)]

        for y in range(height):
            cumulative[y][0] = self.energy(0, y)

        for x in range(1, width):
            for y in range(height):
                smallest_value = cumulative[y][x - 1]

                if y > 0:
                    smallest_value = min(smallest_value, cumulative[y - 1][x - 1])

                if y < height - 1:
                    smallest_value = min(smallest_value, cumulative[y + 1][x - 1])

                cumulative[y][x] = self.energy(x, y) + smallest_value

        smallest_position = min(
            range(height),
            key=lambda y: cumulative[y][width - 1]
        )

        path = [smallest_position]

        for x in range(width - 1, 0, -1):
            candidates = [
                y for y in range(max(0, smallest_position - 1),
                                min(height, smallest_position + 2))
            ]

            smallest_position = min(
                candidates,
                key=lambda y: cumulative[y][x - 1]
            )

            path.append(smallest_position)

        path.reverse()

        return path
        '''
        Return a sequence of indices representing the lowest-energy
        horizontal seam

        Milestone 3 (pytest -m m3)
        '''
        raise NotImplementedError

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
        '''
        Remove a vertical seam from the picture

        Milestone 4 (pytest -m m4)
        '''

    def remove_horizontal_seam(self, seam: list[int]):
        if self.height() <= 1:
            raise SeamError()

        if len(seam) != self.width():
            raise SeamError()

        for x in range(self.width()):
            if seam[x] < 0 or seam[x] >= self.height():
                raise SeamError()

            if x > 0 and abs(seam[x] - seam[x - 1]) > 1:
                raise SeamError()

        for x in range(self.width()):
            for y in range(seam[x], self.height() - 1):
                self[x, y] = self[x, y + 1]

        for x in range(self.width()):
            del self[x, self.height() - 1]

        self._height -= 1
        '''
        Remove a horizontal seam from the picture

        Milestone 5 (pytest -m m5)
        '''

class SeamError(Exception):
    pass
