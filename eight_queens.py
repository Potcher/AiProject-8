import time
import tkinter as tk

SIZE = 60
root = tk.Tk()
root.title("8 Queens Visualizer")
canvas = tk.Canvas(root, width=8 * SIZE, height=8 * SIZE)
canvas.pack()
status = tk.Label(root, font=("Consolas", 11))
status.pack(pady=4)
speed = tk.Scale(root, from_=1, to=100, orient="horizontal", label="Speed")
speed.set(75)
speed.pack(fill="x", padx=12, pady=(0, 8))

cells = [
    [
        canvas.create_rectangle(
            c * SIZE,
            r * SIZE,
            (c + 1) * SIZE,
            (r + 1) * SIZE,
            fill="#f0d9b5" if (r + c) % 2 == 0 else "#b58863",
            outline="",
        )
        for c in range(8)
    ]
    for r in range(8)
]


def draw(board, pos=None, color=None, factor=1.0):
    canvas.delete("q")
    for r in range(8):
        for c in range(8):
            base = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"
            canvas.itemconfig(cells[r][c], fill=color if pos == (c, r) and color else base)
            if board[c] == r:
                canvas.create_text(
                    c * SIZE + SIZE // 2,
                    r * SIZE + SIZE // 2,
                    text="♛",
                    font=("Segoe UI Symbol", 28),
                    tags="q",
                )
    status.config(text=f"board = {board}")
    root.update()
    time.sleep(((101 - speed.get()) / 1000) * factor)


def is_safe(board, col, row):
    draw(board, (col, row), "#f59e0b", 0.25) 
    for prev_col in range(col):
        
        if (
            board[prev_col] == row
            or abs(board[prev_col] - row) == col - prev_col
        ):
            draw(board, (col, row), "#ef4444", 0.25)  
            return False
    return True


def solve(board, col=0):
    if col == 8:
        draw(board, factor=0)
        status.config(text=f"Solved! board = {board}")
        return True  

    for row in range(8):
        if is_safe(board, col, row):
            board[col] = row  
            draw(board, (col, row), "#22c55e", 1.5)
            if solve(board, col + 1): 
                return True
            board[col] = -1  
            draw(board, (col, row), "#fb923c", 1.5)

    return False


board = [-1] * 8
try:
    solve(board)
    for r in range(8):
        print(" ".join("Q" if board[c] == r else "." for c in range(8)))
    root.mainloop()
except tk.TclError:
    pass
