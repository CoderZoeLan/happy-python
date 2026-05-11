import turtle
from collections import deque
import math
radius = 7
# define the node


class Node:
    def __init__(self, value, x, y):
        self.value = value
        self.x = x
        self.y = y
        self.children = []

# build a tree


def build_tree():
    #         A
    #        / \
    #       B   C
    #      / |  | \
    #     E  F  G  H
    # create a node
    root = Node("A", 0, 200)
    b = Node("B", -100, 100)
    c = Node("C", 100, 100)
    e = Node("E", -150, 0)
    f = Node("F", -50, 0)
    g = Node("G", 50, 0)
    h = Node('H', 150, 0)

    root.children = [b, c]
    b.children = [e, f]
    c.children = [g, h]
    return root


def draw_tree(node):
    print("draw tree")
    for child in node.children:
        draw_edge(node, child)
        draw_tree(child)
    draw_node(node)


def draw_node(node):
    turtle.penup()
    turtle.goto(node.x, node.y-radius)
    turtle.pendown()
    turtle.circle(radius*2)
    # add value in node circle
    turtle.penup()
    turtle.goto(node.x, node.y)
    turtle.write(node.value, align="center", font=("Arial", 10))
    print("draw node")


def draw_edge(parent, child):  # parent and child are tree nodes
    # x1, y1 = parent.x, parent.y
    # x2, y2 = child.x, child.y

    # dx = x2-x1
    # dy = y2-y1
    # distance = math.sqrt(dx*dx+dy*dy)
    # angle = math.degrees(math.atan2(dy, dx))

    turtle.penup()
    turtle.goto(parent.x, parent.y)
    # turtle.setheading(angle)
    # turtle.forward(radius)
    turtle.pendown()
    turtle.goto(child.x, child.y)
    # turtle.forward(distance-2*radius)
    print("draw_edge")

# DFS code


def highlight(node):
    turtle.penup()
    turtle.goto(node.x, node.y-radius)
    turtle.pendown()
    turtle.color("red")
    turtle.circle(radius*2)


def dfs(node):
    if not node:
        return

    highlight(node)

    print(node.value)

    for child in node.children:
        dfs(child)


def bfs(root):
    if not root:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()
        print(node.value)
        highlight(node)

        for child in node.children:
            queue.append(child)


def main():
    # 1.set up a turtle for drawing a tree
    # turtle.speed(0)
    root = build_tree()
    # 2.draw a tree
    draw_tree(root)

    # 3. visualize dfs and bfs
    # dfs(root)
    bfs(root)
    # finish
    turtle.done()


main()
