# Logic Gates and Adders

## half adder
- adds 2 bits A + B
- **S = A xor B**, **C = AB**
- one XOR gate + one AND gate

## full adder
- adds 3 bits: A + B + Cin (the carry coming in)
- **S = A xor B xor Cin**
- **Cout = AB + ACin + BCin** (majority: 1 when at least 2 inputs are 1)
- can be built from 2 half adders + an OR gate

```
A B Cin | Cout S
0 0 0   |  0   0
0 1 1   |  1   0
1 1 1   |  1   1
```

## 4-bit parallel adder (ripple carry)
- 4 full adders in a row, each carry out goes into the next one's carry in
- first Cin = 0
- result is 5 bits: C3 S3 S2 S1 S0 (the last carry is the 5th bit)
- slow part: each adder waits for the carry from the one before it

## half / full subtractor
- half: D = A xor B, **Borrow = A'B**
- full: D = A xor B xor Bin, **Bout = A'B + A'Bin + BBin**
- in practice: A - B = A + B' + 1 (2's complement), so the same adder does subtraction

## overflow (signed numbers)
- positive + positive = negative -> overflow
- negative + negative = positive -> overflow
- in the circuit: **V = C3 xor C4** (carry into the sign bit vs carry out of it)

## my handwritten pages
![adders](pages/adders.jpg)
![subtractor and overflow](pages/subtractor-overflow.jpg)
![parallel adder](pages/parallel-adder.jpg)
