# Number Systems

## decimal -> binary
- **whole part**: keep dividing by 2, write the remainder each time. read the remainders **bottom to top** (last one is the MSB)
- **fraction part**: keep multiplying by 2, take the whole part (0 or 1) each time. read them **top to bottom**
- stop when the fraction hits 0 (or after enough bits, some never end like 0.1)

ex: 45.625
```
45/2 = 22 R1   <- LSB
22/2 = 11 R0
11/2 = 5  R1
5/2  = 2  R1
2/2  = 1  R0
1/2  = 0  R1   <- MSB      45 = 101101

0.625 x 2 = 1.25  -> 1
0.25  x 2 = 0.5   -> 0
0.5   x 2 = 1.0   -> 1     .625 = .101

45.625 = 101101.101
```

## binary -> hex / octal
- hex = groups of **4**, octal = groups of **3**
- start grouping **from the point**, going left for the whole part and right for the fraction. pad with 0s
- 101101.101 -> 0010 1101 . 1010 -> **2D.A**
- 101101.101 -> 101 101 . 101 -> **55.5** (octal)
- other way around: each hex digit -> 4 bits. 2F -> 0010 1111

## binary -> decimal
- add the powers of 2. after the point it's 2^-1 = 0.5, 2^-2 = 0.25 ...
- 110110.1 = 32 + 16 + 4 + 2 + 0.5 = **54.5**

careful: 43.25 = **101011.01** (2B.4 hex, 53.2 octal). on my page I wrote 101101.01, that's 45 not 43

## 2's complement (signed numbers)
- n bits go from **-2^(n-1)** to **2^(n-1) - 1**. 6 bits: -32 to 31. 7 bits: -64 to 63
- MSB = sign bit (1 means negative)
- to get -x: write x, flip every bit, add 1
  - 19 = 010011 -> flip 101100 -> +1 -> **101101** = -19
  - 50 = 0110010 -> flip 1001101 -> +1 -> **1001110** = -50
- reading a negative one: the MSB is worth **-2^(n-1)**, the rest add up normally
  - 1011011 = -64 + 16 + 8 + 2 + 1 = **-37**
  - 1000001 = -64 + 1 = **-63**
- subtraction: A - B = A + (2's complement of B)

## overflow
- the answer doesn't fit in n bits
- how to spot it: **two positives give a negative, or two negatives give a positive**
- (same as: carry into the sign bit != carry out of the sign bit)
- the carry out of the last bit just gets dropped, that alone is NOT overflow

ex (6 bits): A = -19 = 101101, B = 27 = 011011
- A + B = 001000 = 8, fine
- A - B = 101101 + 100101 = 010010 -> came out positive from two negatives -> **overflow** (-46 doesn't fit)

## my handwritten pages
![45.625 conversions](pages/conversions-45.625.jpg)
![43.25 conversions](pages/conversions-43.25.jpg)
![6-bit 2's complement](pages/twos-complement-6-bit.jpg)
![7-bit 2's complement](pages/twos-complement-7-bit.jpg)

## code
[convert.py](convert.py) does all of this (base conversions, 2's complement, overflow check) and [test_convert.py](test_convert.py) checks it on the examples above.
