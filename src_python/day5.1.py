import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Append: digits: str
@dataclass(frozen=True)
class Mul: n: int
@dataclass(frozen=True)
class Div: n: int
@dataclass(frozen=True)
class Replace: old: str; new: str
@dataclass(frozen=True)
class Oct: pass
@dataclass(frozen=True)
class Bksp: pass

Button = Append | Mul | Div | Replace | Oct | Bksp

def parse(data):
    buttons = []
    tokens = re.findall(r"\[([^\]]+)\]", data)
    
    for tok in tokens:
        if tok == 'oct': buttons.append(Oct())
        elif tok == 'bksp': buttons.append(Bksp())
        elif tok[0] == '*': buttons.append(Mul(int(tok[1:])))
        elif tok[0] == '/': buttons.append(Div(int(tok[1:])))
        elif "->" in tok: 
            (a, b) = tok.split('->')
            buttons.append(Replace(a, b))
        else: buttons.append(Append(tok))

    return buttons
            
def press(value, button):
    s = str(value)
    
    match button:
        case Append(d): 
            return int(d) if value == 0 else int(s + d)
        case Mul(n):
            return value * n
        case Div(n):
            return value // n
        case Replace(a, b):
            return int(s.replace(a, b))
        case Oct():
            return int(oct(value)[2:])
        case Bksp():
            return int(s[:-1]) if len(s) > 1 else 0
        
def solve(buttons, presses: int = 3) -> int:
    seen = {0}
    frontier = {0}
    
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        seen |= frontier
    
    return sum(seen)
    
    
data = open('day5_input.txt').read().strip()
answer = solve(parse(data))

print(answer)

