from tkinter import *
import random
 

GAME_WIDTH = 700
GAME_HEIGHT = 550
SPEED = 105
SPACE_SIZE = 50
BODY_PARTS = 3

SNAKE_BODY_COLORS = ["#000000"]  
SNAKE_HEAD_COLOR = "#FFFF00"    
FOOD_COLOR = "#FFFFFF"          
BACKGROUND_COLOR = "#99FF99"    


highscore = 0


class Snake:
    def _init_(self, canvas):
        self.canvas = canvas
        self.coordinates = []
        self.squares = []

        start_x = (GAME_WIDTH // 2) // SPACE_SIZE * SPACE_SIZE
        start_y = (GAME_HEIGHT // 2) // SPACE_SIZE * SPACE_SIZE

       
        for i in range(BODY_PARTS):
            self.coordinates.append([start_x - i * SPACE_SIZE, start_y])

        
        for x, y in self.coordinates:
            rect = canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE,
                fill=random.choice(SNAKE_BODY_COLORS), tag="snake"
            )
            self.squares.append(rect)

        
        head_id = self._create_snake_head(self.coordinates[0], "right")
        canvas.delete(self.squares[0])
        self.squares[0] = head_id

   
    def _create_snake_head(self, coord, direction):
        x, y = coord
        mid = SPACE_SIZE // 2

        if direction == "up":
            points = [
                x + mid, y,       
                x, y + SPACE_SIZE,
                x + SPACE_SIZE, y + SPACE_SIZE
            ]
        elif direction == "down":
            points = [
                x, y, 
                x + SPACE_SIZE, y,
                x + mid, y + SPACE_SIZE
            ]
        elif direction == "left":
            points = [
                x, y + mid,
                x + SPACE_SIZE, y,
                x + SPACE_SIZE, y + SPACE_SIZE
            ]
        else:  # right
            points = [
                x + SPACE_SIZE, y + mid,
                x, y,
                x, y + SPACE_SIZE
            ]

        return self.canvas.create_polygon(
            points,
            fill=SNAKE_HEAD_COLOR,
            outline="black",
            width=2,
            tag="head"
        )


class Food:
    def _init_(self, canvas):
        self.canvas = canvas
        self.spawn()

    def spawn(self):
        x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
        self.coordinates = [x, y]
        self.canvas.delete("food")
        self.id = self.canvas.create_oval(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE,
            fill=FOOD_COLOR, tag="food"
        )


def next_turn(snake, food):
    global direction, score, game_running, highscore

    if not game_running:
        return

    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, [x, y])
    new_head_id = snake._create_snake_head([x, y], direction)
    snake.squares.insert(0, new_head_id)


    if len(snake.coordinates) > 1:
        hx, hy = snake.coordinates[1]
        rect_id = canvas.create_rectangle(
            hx, hy, hx + SPACE_SIZE, hy + SPACE_SIZE,
            fill=random.choice(SNAKE_BODY_COLORS), tag="snake"
        )
        old_head_id = snake.squares[1]
        canvas.delete(old_head_id)
        snake.squares[1] = rect_id

    if x == food.coordinates[0] and y == food.coordinates[1]:
        score += 1
        if score > highscore:
            highscore = score
        score_label.config(text=f"Score: {score}   |   Highscore: {highscore}")
        food.spawn()
    else:
        tail_id = snake.squares[-1]
        canvas.delete(tail_id)
        del snake.squares[-1]
        del snake.coordinates[-1]

    if check_collisions(snake):
        game_over()
    else:
        window.after(SPEED, next_turn, snake, food)

def change_direction(new_direction):
    global direction
    if new_direction == "left" and direction != "right":
        direction = new_direction
    elif new_direction == "right" and direction != "left":
        direction = new_direction
    elif new_direction == "up" and direction != "down":
        direction = new_direction
    elif new_direction == "down" and direction != "up":
        direction = new_direction

def check_collisions(snake):
    x, y = snake.coordinates[0]

    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True

    for part in snake.coordinates[1:]:
        if x == part[0] and y == part[1]:
            return True

    return False

def game_over():
    global game_running
    game_running = False
    canvas.delete(ALL)
    canvas.create_text(GAME_WIDTH/2, GAME_HEIGHT/2 - 30,
                       font=('consolas', 50),
                       text="GAME OVER", fill="red")
    canvas.create_text(GAME_WIDTH/2, GAME_HEIGHT/2 + 30,
                       font=('consolas', 20),
                       text="Tekan R untuk main lagi",
                       fill="black")

def restart_game(event=None):
    global score, direction, snake, food, game_running, highscore

    score = 0
    direction = "right"
    game_running = True

    score_label.config(text=f"Score: {score}   |   Highscore: {highscore}")
    canvas.delete(ALL)

    snake = Snake(canvas)
    food = Food(canvas)

    window.after(SPEED, next_turn, snake, food)


window = Tk()
window.title("Snake Game - Realistic Head")
window.resizable(False, False)

score = 0
direction = "right"
game_running = True

score_label = Label(window, text=f"Score: {score}   |   Highscore: {highscore}", font=('consolas', 20))
score_label.pack()

canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

window.update()


w = window.winfo_width()
h = window.winfo_height()
ws = window.winfo_screenwidth()
hs = window.winfo_screenheight()
x = int((ws/2) - (w/2))
y = int((hs/2) - (h/2))
window.geometry(f"{w}x{h}+{x}+{y}")


window.bind("<Left>", lambda e: change_direction("left"))
window.bind("<Right>", lambda e: change_direction("right"))
window.bind("<Up>", lambda e: change_direction("up"))
window.bind("<Down>", lambda e: change_direction("down"))
window.bind("r", restart_game)
window.bind("R", restart_game)

snake = Snake(canvas)
food = Food(canvas)

window.after(SPEED, next_turn, snake, food)
window.mainloop()