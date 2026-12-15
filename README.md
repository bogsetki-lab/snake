#SNAKE
Snake game made in Python with pygame

![Snake gameplay](screenshot.png)


#How to play

The snake moves on its own. Click somewhere in the window and it turns towards your cursor.

If it's going left or right, click above or below it. If it's going up or down, click to its left or right. That also means it can't turn around and bite itself on the spot.

Eat the red squares to grow and get a point. Yellow ones are poison: they take a point away and disappear after 5 seconds, so you can just leave them alone.

You lose if you hit a wall or your score goes below zero. The score is shown at the bottom of the window.

#Running it

You need Python 3 and pygame:

pip install pygame

Then:

python snake.py

This is a small learning project, so the code is simple and not very polished. Suggestions are welcome.s
