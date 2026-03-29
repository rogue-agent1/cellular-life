#!/usr/bin/env python3
"""Conway's Game of Life and other cellular automata."""
import sys

class Life:
    def __init__(self, width=20, height=20):
        self.w, self.h = width, height
        self.grid = set()
    def set_alive(self, x, y): self.grid.add((x % self.w, y % self.h))
    def is_alive(self, x, y): return (x % self.w, y % self.h) in self.grid
    def neighbors(self, x, y):
        count = 0
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0: continue
                if ((x+dx) % self.w, (y+dy) % self.h) in self.grid: count += 1
        return count
    def step(self):
        candidates = set()
        for x, y in self.grid:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    candidates.add(((x+dx) % self.w, (y+dy) % self.h))
        new = set()
        for x, y in candidates:
            n = self.neighbors(x, y)
            if (x, y) in self.grid:
                if n in (2, 3): new.add((x, y))
            else:
                if n == 3: new.add((x, y))
        self.grid = new
    def population(self): return len(self.grid)
    def render(self):
        lines = []
        for y in range(self.h):
            lines.append("".join("#" if (x, y) in self.grid else "." for x in range(self.w)))
        return "\n".join(lines)

def main():
    if len(sys.argv) < 2: print("Usage: cellular_life.py <demo|test>"); return
    if sys.argv[1] == "test":
        # Blinker oscillator
        g = Life(10, 10)
        for x in range(3): g.set_alive(4+x, 5)
        assert g.population() == 3
        g.step()  # horizontal -> vertical
        assert g.is_alive(5, 4) and g.is_alive(5, 5) and g.is_alive(5, 6)
        assert not g.is_alive(4, 5)
        g.step()  # back to horizontal
        assert g.is_alive(4, 5) and g.is_alive(5, 5) and g.is_alive(6, 5)
        # Block (still life)
        g2 = Life(10, 10)
        for x, y in [(1,1),(1,2),(2,1),(2,2)]: g2.set_alive(x, y)
        g2.step(); assert g2.population() == 4
        # Empty
        g3 = Life(5, 5); g3.step(); assert g3.population() == 0
        print("All tests passed!")
    else:
        g = Life(20, 10)
        # Glider
        for x, y in [(1,0),(2,1),(0,2),(1,2),(2,2)]: g.set_alive(x, y)
        for i in range(5): print(f"Gen {i}:"); print(g.render()); print(); g.step()

if __name__ == "__main__": main()
