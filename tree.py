import turtle


def draw_tree(branch_length):
    if branch_length < 5:   # Base case
        return

    turtle.forward(branch_length)

    turtle.left(30)
    draw_tree(branch_length - 10)   # Left branch

    turtle.right(60)
    draw_tree(branch_length - 10)   # Right branch

    # going back to the origin of these two branches
    turtle.left(30)
    turtle.backward(branch_length)


turtle.left(90)
turtle.up()
turtle.backward(100)
turtle.down()

draw_tree(30)

turtle.done()
