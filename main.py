import pyxel

width = 1080//2
height = 720//2
grid_size = 15
offset = grid_size/2
colors = [13, 12, 11, 10, 9]

left_click_msg = "Left click to place positive charges!"
right_click_msg = "Right click to place negative charges!"
scroll_msg = "Scroll -> Increase magnitude"
undo_msg = "Z -> Undo"
reset_msg = "R -> Clear all"


class Color:
    RED = 8
    BLUE = 1


class Charge:
    def __init__(self, x: int, y: int, color: int, magnitude: float) -> None:
        self.x = x
        self.y = y
        self.color = color
        self.magnitude = magnitude


class App:

    def __init__(self) -> None:
        pyxel.init(width, height, title="Test")
        pyxel.mouse(True)

        self.charges: list[Charge] = []
        self.magnitude = 2

        # Set up grid of vectors
        self.grid = []

        cols = width//grid_size
        rows = height//grid_size

        for _ in range(rows):
            row = []
            for _ in range(cols):
                row.append([0, 0])  # X and Y components of vectors
            self.grid.append(row)

    def place_charge(self, charge: Charge) -> None:
        # Append to list to draw and pottentially remove
        self.charges.append(charge)

        # Update grid
        self.update_grid(charge)

    def update_grid(self, charge: Charge) -> None:
        for j, row in enumerate(self.grid):
            for i, cell in enumerate(row):
                cell_center_x = grid_size*i + offset
                cell_center_y = grid_size*j + offset

                dx = cell_center_x - charge.x
                dy = cell_center_y - charge.y

                dist_sq = dx**2 + dy**2

                if dist_sq == 0:
                    continue

                dist = dist_sq**0.5

                mag_factor = 30/dist_sq

                # Update X and Y vectors
                x_comp = mag_factor * (dx/dist) * charge.magnitude  # X
                y_comp = mag_factor * (dy/dist) * charge.magnitude  # Y

                cell[0] += x_comp
                cell[1] += y_comp

    def update(self) -> None:
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            if self.magnitude != 0:
                self.place_charge(
                    Charge(pyxel.mouse_x, pyxel.mouse_y, Color.RED, -self.magnitude))

        if pyxel.btnp(pyxel.MOUSE_BUTTON_RIGHT):
            if self.magnitude != 0:
                self.place_charge(
                    Charge(pyxel.mouse_x, pyxel.mouse_y, Color.BLUE, self.magnitude))

        if pyxel.mouse_wheel > 0:
            self.magnitude += 1

        if pyxel.mouse_wheel < 0 and self.magnitude > 0:
            self.magnitude -= 1

        if pyxel.btnp(pyxel.KEY_Z):
            # Remove most recent charge and update grid by essentially adding a negative version
            self.remove_most_recent()

        if pyxel.btnp(pyxel.KEY_R):
            while self.charges:
                self.remove_most_recent()

    def remove_most_recent(self) -> None:
        if self.charges:
            charge = self.charges.pop()
            anti_charge = Charge(
                x=charge.x, y=charge.y, color=charge.color, magnitude=-1*charge.magnitude)

            self.update_grid(anti_charge)

    def draw(self) -> None:
        pyxel.cls(0)

        if self.charges == []:
            pyxel.text(width//2 - 20, height//2 + 20,
                       left_click_msg, 8)
            pyxel.text(width//2 - 20, height//2 + 40,
                       right_click_msg, 12)
            pyxel.text(width//2 - 20, height//2 + 60,
                       scroll_msg, 7)
            pyxel.text(2*width//6, height//2 + 80,
                       scroll_msg, 7)
            pyxel.text(4*width//6, height//2 + 80,
                       reset_msg, 7)

        # Draw arrows
        for j, row in enumerate(self.grid):
            for i, cell in enumerate(row):
                x_comp = cell[0]
                y_comp = cell[1]

                cell_center_x = grid_size*i + offset
                cell_center_y = grid_size*j + offset

                length_sq = x_comp**2 + y_comp**2

                if length_sq <= 0.00000001:
                    continue
                length = length_sq**0.5

                dx_norm = x_comp/length
                dy_norm = y_comp/length

                max_arrow_length = 20

                arrow_length = length * 100

                # Scale based off of distance
                arrow_length = min(max_arrow_length, arrow_length)

                dx_line = dx_norm * arrow_length/2
                dy_line = dy_norm * arrow_length/2

                color = colors[int(arrow_length//len(colors))]

                pyxel.line(cell_center_x - dx_line, cell_center_y - dy_line,
                           cell_center_x + dx_line, cell_center_y + dy_line, color)

                dx_arrow = dy_norm * arrow_length/4
                dy_arrow = dx_norm * arrow_length/4

                for m in [1, -1]:
                    tip_dx = cell_center_x - m*dx_arrow
                    tip_dy = cell_center_y + m*dy_arrow

                    pyxel.line(cell_center_x - dx_line,
                               cell_center_y - dy_line, tip_dx, tip_dy, color)

        # Draw Charges
        for charge in self.charges:
            x = charge.x
            y = charge.y
            color = charge.color
            magnitude = abs(charge.magnitude)

            pyxel.circ(x=x, y=y, r=magnitude, col=color)

        pyxel.text(pyxel.mouse_x + 10, pyxel.mouse_y, str(self.magnitude), 7)

    def run(self) -> None:
        pyxel.run(self.update, self.draw)


main = App()
main.run()
