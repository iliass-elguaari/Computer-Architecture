# Arithmetic Circuit

- one circuit that can add, subtract, increment, decrement or just pass A through
- it's just a parallel adder (full adders chained) + a 4:1 mux on every B input

## how it works
- each full adder gets A_i, Y_i and the carry from the one before
- the mux picks what Y is: **B, B', all 0s or all 1s** (select = S2 S1)
- **S0 goes into the first carry in (Cin)**, that's where the +1 comes from

## function table
```
S2 S1 S0 | Y     | result
0  0  0  | B     | A + B          add
0  0  1  | B     | A + B + 1      add with carry
0  1  0  | B'    | A + B'         subtract with borrow
0  1  1  | B'    | A + B' + 1     subtract (A - B, 2's complement)
1  0  0  | 0     | A              transfer A
1  0  1  | 0     | A + 1          increment
1  1  0  | 1111  | A - 1          decrement (adding all 1s = adding -1)
1  1  1  | 1111  | A              transfer A (the -1 and +1 cancel)
```

## overflow
- two positives give a negative, or two negatives give a positive -> overflow
- with signed numbers: V = carry into the last bit xor carry out of it

## my handwritten pages
![arithmetic circuit and overflow](pages/arithmetic-circuit.jpg)
![function table and the circuit](pages/function-table.jpg)
