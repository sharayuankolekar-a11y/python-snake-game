import tkinter
import random

ROWS = 25
COLUMNS = 25
TILE_SIZE = 25

WINDOW_WIDTH = TILE_SIZE * ROWS
WINDOW_HEIGHT = TILE_SIZE * COLUMNS


class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

window = tkinter.Tk()
window.title("snake gameeeeee")
window.resizable(True, True)


canvas = tkinter.Canvas(window,bg="black",width=WINDOW_WIDTH,height=WINDOW_HEIGHT,highlightthickness=0,borderwidth=0
)

canvas.pack()

window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(
    f"{window_width}x{window_height}+{window_x}+{window_y}"
)

snake = Tile(5 * TILE_SIZE, 5 * TILE_SIZE)

food = Tile(
    random.randint(0, COLUMNS - 1) * TILE_SIZE,
    random.randint(0, ROWS - 1) * TILE_SIZE
)

snake_body = []

VelocityX = 0
VelocityY = 0

game_over = False
score = 0

def change_direction(e):

    global VelocityX, VelocityY

    if game_over:
        return

    if e.keysym == "Up" and VelocityY != 1:
        VelocityX = 0
        VelocityY = -1

    elif e.keysym == "Down" and VelocityY != -1:
        VelocityX = 0
        VelocityY = 1

    elif e.keysym == "Left" and VelocityX != 1:
        VelocityX = -1
        VelocityY = 0

    elif e.keysym == "Right" and VelocityX != -1:
        VelocityX = 1
        VelocityY = 0

def move():

    global snake, food, snake_body, score, game_over


    if game_over:
        return

    for i in range(len(snake_body)-1, 0, -1):

        snake_body[i].x = snake_body[i-1].x
        snake_body[i].y = snake_body[i-1].y

    if len(snake_body) > 0:

        snake_body[0].x = snake.x
        snake_body[0].y = snake.y

    snake.x += VelocityX * TILE_SIZE
    snake.y += VelocityY * TILE_SIZE


    if (
        snake.x < 0 or
        snake.x >= WINDOW_WIDTH or
        snake.y < 0 or
        snake.y >= WINDOW_HEIGHT
    ):

        game_over = True
        return

    for tile in snake_body:

        if snake.x == tile.x and snake.y == tile.y:

            game_over = True
            return



    # Food collision
    if snake.x == food.x and snake.y == food.y:


        snake_body.append(
            Tile(snake.x, snake.y)
        )


        food.x = random.randint(0, COLUMNS-1) * TILE_SIZE
        food.y = random.randint(0, ROWS-1) * TILE_SIZE


        score += 1

def draw():

    canvas.delete("all")
    move()

    canvas.create_oval(
        food.x,
        food.y,
        food.x + TILE_SIZE,
        food.y + TILE_SIZE,
        fill="red",
        outline="red"
    )

    canvas.create_rectangle(
        snake.x,
        snake.y,
        snake.x + TILE_SIZE,
        snake.y + TILE_SIZE,
        fill="yellow"
    )


    for tile in snake_body:

        canvas.create_rectangle( tile.x, tile.y, tile.x + TILE_SIZE, tile.y + TILE_SIZE, fill="yellow"
        )

    canvas.create_text(50, 20, font=("Arial", 16), text=f"Score: {score}", fill="white"
    )

    if game_over:

        canvas.create_text(WINDOW_WIDTH/2, WINDOW_HEIGHT/2, font=("Arial", 25), text=f"Game Over!! Score: {score}", fill="white"
        )
    else:
        canvas.create_text(30, 20, font = "Arial 10",text = f"Score: {score}", fill="white" )

    window.after(100, draw)


draw()

window.bind("<KeyPress>", change_direction)
window.mainloop()





