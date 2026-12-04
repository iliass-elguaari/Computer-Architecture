# Registers and Shift Registers

- a register = a group of flip-flops that share the same clock. n flip-flops = n bits
- a mux in front of each flip-flop picks what that bit does on the next clock

## multi-function register (4:1 mux per bit)
```
S1 S0 | operation
0  0  | no change      D_i = Q_i
0  1  | shift right    D_i = Q_(i+1)  (serial input goes into the top bit)
1  0  | shift left     D_i = Q_(i-1)  (serial input goes into bit 0)
1  1  | parallel load  D_i = I_i
```
- each mux input i is just "where should this bit come from for that operation"
- clear = all D_i = 0. count up = D_i from the counter equations

## how to design one (steps I use)
1. write the function table (S1 S0 -> operation)
2. for each operation write what each flip-flop gets (A2+, A1+, A0+)
3. wire those into the mux inputs **in the same order as the select table** (00 goes into I0 ...) watch the order, I messed this up once
4. with JK flip-flops: use the excitation table to get J and K for each operation instead of D

## shift registers
- SISO: serial in, serial out (1 bit per clock goes in, 1 comes out)
- SIPO: serial in, parallel out
- PIPO: parallel in, parallel out = storage register, loads all bits in 1 clock pulse
- **universal shift register**: does all of it (hold, shift left, shift right, parallel load) with a 4:1 mux per bit

## my handwritten pages
![3-bit multi-function register](pages/multi-function-register.jpg)
![register with D flip-flops and muxes](pages/register-d-flip-flops.jpg)
![PIPO and universal shift register](pages/universal-shift-register.jpg)
