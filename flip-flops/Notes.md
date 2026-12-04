# Flip-Flops

- a flip-flop stores **1 bit**. it only changes on the clock edge
- Q = what it holds now, Q+ (or Qn+1) = what it'll hold after the next clock

## the 4 types
| | inputs | what it does |
|---|---|---|
| SR | S, R | S=1 set, R=1 reset, 00 hold, **11 not allowed** |
| JK | J, K | same as SR but **11 toggles** |
| D | D | Q+ = D (just copies it) |
| T | T | T=1 toggles, T=0 holds. Q+ = T xor Q |

## characteristic table vs excitation table
- **characteristic**: "I give these inputs, what's Q+?"
- **excitation**: "I want Q to go from this to that, which inputs do I apply?" (X = don't care)

SR excitation
```
Q Q+ | S R
0 0  | 0 X
0 1  | 1 0
1 0  | 0 1
1 1  | X 0
```
JK excitation
```
Q Q+ | J K
0 0  | 0 X
0 1  | 1 X
1 0  | X 1
1 1  | X 0
```

## converting one flip-flop to another
steps:
1. figure out which one you **have** (available) and which one you **need** (required)
2. characteristic table for the **required** one
3. add the excitation table of the **available** one next to it
4. K-map each input of the available one -> boolean expression
5. draw it

ex: D out of a JK
```
Q D | Q+ | J K
0 0 | 0  | 0 X
0 1 | 1  | 1 X
1 0 | 0  | X 1
1 1 | 1  | X 0
```
K-maps give **J = D, K = D'**. so D goes straight into J and through a NOT into K

other ones I did:
- D out of SR -> **S = D, R = D'**
- T out of SR -> **S = Q'T, R = QT** (Q has to go back into the inputs)

## my handwritten pages
![steps + JK to D](pages/converting-jk-to-d.jpg)
![D from SR](pages/d-from-sr.jpg)
![T from SR](pages/t-from-sr.jpg)

## code
- [flip_flops.py](flip_flops.py): SR, JK, D and T as small Python classes. `clock(...)` is one clock edge
- the same file builds D from JK, D from SR and T from SR with the equations above
- [test_flip_flops.py](test_flip_flops.py): checks every row of each table, checks the converted ones act like the real thing, and rebuilds the excitation tables to make sure mine are right
