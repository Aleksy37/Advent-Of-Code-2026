from functools import partial
from itertools import product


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
    elif button[2] == ">" :
        return partial(button_replace, button)
    
def main():
    
    start = "0"
    depth = 3

    with open("input.txt", "r") as f:
        buttons = [item.strip("[]") for item in f.read().split()]
        
    ops = {b: make_op(b) for b in buttons}

    results = set()

    for combo in product(ops, repeat=depth):
        x = start
        for name in combo:
            x = ops[name](x)
            if x is None:
                break
            else:
                results.add(int(x))
    print(sum(results))
main()