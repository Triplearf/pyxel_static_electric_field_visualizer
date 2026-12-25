import pyxel

width = 1000
height = 800
t = 0.25


class App:
    def __init__(self) -> None:
        pyxel.init(width, height, title="Test")
        pyxel.mouse(True)

        self.circle_r = 20
        self.chain_length = 10
        self.chain_prev_pos = []
        # self.time = 0

    def update(self) -> None:
        pass

    def draw(self) -> None:
        pyxel.cls(0)

        r = self.circle_r
        x, y = pyxel.mouse_x, pyxel.mouse_y
        self.chain_prev_pos.append((x, y))
        p = 5

        for i in range(self.chain_length):
            pos = self.chain_prev_pos[0 if p*i >
                                      len(self.chain_prev_pos) else -p*i]
            pyxel.circ(pos[0], pos[1], r, 1)

        # self.time += 1

    def run(self) -> None:
        pyxel.run(self.update, self.draw)


main = App()
main.run()
