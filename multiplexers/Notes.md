# Multiplexers (MUX) and Demultiplexers

## MUX = data selector
- many inputs, **1 output**. the select lines pick which input goes through
- 2^m inputs need **m select lines** (4:1 mux -> 2 select lines, 8:1 -> 3)
- 2:1 mux: Y = S'I0 + SI1
- 4:1 mux:
```
S1 S0 | Y
0  0  | I0
0  1  | I1
1  0  | I2
1  1  | I3
```

## DEMUX = data distributor
- the reverse: **1 input**, many outputs. select lines pick which output gets the input
- 1:2 demux: Y0 = E S0' I, Y1 = E S0 I

## making a function with a mux
- put the variables on the select lines, then each data input is the value of F for that row
- 8:1 mux for F(A,B,C): S2 = A, S1 = B, S0 = C, D0..D7 = F for rows 0..7 (just 0 or 1)
- smaller trick: 4:1 mux for a 3-variable function. A, B on the selects, then each input is **0, 1, C or C'** depending on what F does in those 2 rows

## custom mux question (the one from my review)
- mux where S1S0 = 00 picks a, 01 picks b, 1X picks c
- for each row figure out which inputs would give the right F, use X when either works, then K-map S1 and S0
- got **S1 = b', S0 = c'**

## my handwritten pages
![mux](pages/mux.jpg)
![demux](pages/demux.jpg)
![function with a mux](pages/function-with-mux.jpg)
