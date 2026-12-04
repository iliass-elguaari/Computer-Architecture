# Counters

- a counter is a register that goes through a fixed list of states on each clock
- n flip-flops -> up to 2^n states. mod-N = N states then back to 0

## how to design one
1. state diagram (circles = states, arrows = next state)
2. state table: present state -> next state
3. flip-flop inputs from the excitation table (D: D = Q+. T: T = 1 when the bit changes)
4. K-map each input. unused states = don't cares
5. draw it

## synchronous binary up counter with T flip-flops
- a bit flips when all the bits below it are 1
- **T0 = 1, T1 = Q0, T2 = Q1Q0, T3 = Q2Q1Q0**

## mod-6 counter with D flip-flops (000 -> 101 -> 000)
- 110 and 111 never happen -> don't cares
- D_C = C', D_B = A'B'C + BC', D_A = BC + AC'

## up/down counter
- input X: 0 counts up, 1 counts down
- 2 bits with D flip-flops: **D_B = B'** (bit 0 always flips), **D_A = X xor A xor B**

## synchronous vs asynchronous
- synchronous: every flip-flop gets the same clock, all change together
- asynchronous (ripple): each flip-flop is clocked by the one before it, slower and glitchy

## my handwritten pages
![mod-6 counter](pages/mod-6-counter.jpg)
![up/down counter](pages/up-down-counter.jpg)
![4-bit counter with T flip-flops](pages/t-flip-flop-counter.jpg)
