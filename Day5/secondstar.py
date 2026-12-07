from collections import deque
from functools import partial


def button_add(button, cur):
    return button if cur == "0" else cur + button

def button_mult(button, cur):
    return str(int(cur) * int(button[1]))

def button_div(button, cur):
    if int(cur) == 0:
        return cur
    return str(int(cur) // int(button[1]))

def button_replace(button, cur):
    return cur.replace(button[0], button[3])

def button_oct(button, cur):
    return format(int(cur), "o")

def button_back(button, cur):
    return cur[:-1] if len(cur) > 1 else "0"

def make_op(button):
    if button.startswith("o"):
        return partial(button_oct, button) 
    elif button.startswith("b"):
        return partial(button_back, button)
    elif button.startswith("/"):
        return partial(button_div, button)
    elif button.startswith("*"):
        return partial(button_mult, button)
    elif len(button) == 1 :
        return partial(button_add, button)
    elif button[1:2] == "->" :
        return partial(button_replace, button)

def explore(buttons, start = "0", max_digits= 4):
    ops = {b: make_op(b) for b in buttons}
    seen = {start: None}
    queue = deque([start])

    while queue:
        cur = queue.popleft()
        for name, op in ops.items():
            nxt = op(cur)
            nxt = str(int(nxt))
            if len(nxt) > max_digits:
                continue
            if nxt not in seen:
                seen[nxt] = (cur, name)
                queue.append(nxt)
    return seen
    
def main():
    with open("input.txt", "r") as f:
        buttons = [item.strip("[]") for item in f.read().split()]
        
    seen = explore(buttons)
    result = set(seen.keys())

    print(sum(map(int, result)))
main()