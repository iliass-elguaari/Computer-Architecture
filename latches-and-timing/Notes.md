# Latches and Timing Diagrams

## sequential vs combinational
- combinational: output only depends on the inputs right now
- sequential: output depends on the inputs **and the past** (it has memory)
- synchronous: changes only on the clock. asynchronous: changes whenever the inputs change

## SR latch
- 2 cross-coupled NOR gates (or NAND gates)
- NOR version: S=1 sets, R=1 resets, 00 = memory, **11 not allowed**
- NAND version is the opposite: inputs are active low, **00 not allowed**, 11 = memory

## D latch
- add an enable (C) and make R = S' so the "not allowed" case can't happen
- C = 1: Q follows D. C = 0: Q holds
- a latch is **level** triggered (changes the whole time C is 1)
- a flip-flop is **edge** triggered (changes only on the clock edge)

## timing diagrams
- draw CLK, then for each edge look at the inputs **right before the edge** and use the table
- positive edge = when CLK goes 0 -> 1. negative edge = 1 -> 0
- between edges Q doesn't move
- D flip-flop: Q copies D at each edge
- T flip-flop: Q flips at each edge where T = 1, stays when T = 0

ex: positive edge D flip-flop, D at each edge = 0 1 0 1 -> Q = 0 1 0 1 (each change happens right at the edge)

## my handwritten pages
![latches](pages/latches.jpg)
![timing diagrams](pages/timing-diagrams.jpg)
