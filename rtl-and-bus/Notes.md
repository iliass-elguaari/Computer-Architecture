# Register Transfer Language and the Common Bus

## RTL
- a short way to write what moves between registers on a clock tick
- `R2 <- R1` copy R1 into R2 (R1 stays the same)
- `P: R2 <- R1` only happens when the control signal P = 1
- `R2 <- R1, R1 <- R2` comma = same clock tick (this is a swap, works because flip-flops change on the edge)
- `R2(0-7)` or `R2(L)` = only the low byte. `R2(H)` = high byte
- `M[AR]` = the memory word at the address in AR

## common bus
- instead of wiring every register to every other one, they all share **one 16-bit bus**
- the select bits **S2 S1 S0** pick who's putting their value on the bus:
```
S2 S1 S0 | on the bus
0  0  1  | AR
0  1  0  | PC
0  1  1  | DR
1  0  0  | AC
1  0  1  | IR
1  1  0  | TR
1  1  1  | Memory
```
- whoever has LD = 1 loads the bus value on the next clock

## addressing modes
- register: the operand is already in a CPU register
- immediate: the operand is in the instruction itself
- direct: the instruction gives the address of the operand
- indirect: the instruction gives an address that holds the address of the operand

## my handwritten pages
![RTL](pages/rtl.jpg)
![common bus and addressing modes](pages/common-bus-addressing-modes.jpg)
![registers and common bus recap](pages/recap.jpg)
