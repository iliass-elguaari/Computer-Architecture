# Basic Computer Programs

- now that i know the instructions ([basic computer](../basic-computer/Notes.md)), this is about actually writing small programs with them and tracing them by hand
- programs are written in assembly: one instruction per line, labels for memory spots, and pseudo-instructions that tell the assembler stuff
  - `ORG 100` start putting things at address 100 (hex)
  - `DEC 83` / `HEX 1234` put a number in this spot
  - `END` end of the program
- a label ends with a comma (`A,`) and the program can use it instead of an address

## program 1: add two numbers
```
      ORG 100
100       LDA A      / AC <- M[A]
101       ADD B      / AC <- AC + M[B]
102       STA C      / M[C] <- AC
103       HLT
104   A,  DEC 83     / 0053
105   B,  DEC -23    / FFE9 (2's complement)
106   C,  DEC 0
          END
```
trace:
```
after LDA A   AC = 0053  (83)
after ADD B   AC = 003C  (60)   E = 1, the carry out just falls off, the answer is still right
after STA C   M[106] = 003C
```
- negative numbers are stored in 2's complement, so ADD does subtraction for free

## program 2: a loop with ISZ (add 3 numbers)
- there's no "for loop", you make one with a counter that starts at **minus** the number of times
- `ISZ` adds 1 to a memory word and **skips the next instruction when it hits 0**, so it's the loop exit
- a pointer + indirect addressing (`I`) walks through the list
```
      ORG 100
100       LDA ADS
101       STA PTR      / PTR <- 150 (first number)
102       LDA NBR
103       STA CTR      / CTR <- -3
104       CLA          / AC <- 0
105  LOP, ADD PTR I    / AC <- AC + M[M[PTR]]
106       ISZ PTR      / pointer to the next number
107       ISZ CTR      / count up, skip the BUN when CTR = 0
108       BUN LOP
109       STA SUM
10A       HLT
10B  ADS, HEX 150
10C  PTR, HEX 0
10D  NBR, DEC -3
10E  CTR, HEX 0
10F  SUM, HEX 0
      ORG 150
          DEC 5
          DEC 10
          DEC 7
          END
```
trace:
```
pass   AC    PTR   CTR
 1      5    151    -2   -> not 0, BUN LOP
 2     15    152    -1   -> not 0, BUN LOP
 3     22    153     0   -> skip the BUN, go to STA SUM
SUM = 22
```

## program 3: a subroutine with BSA
- `BSA X` saves the return address in M[X] and jumps to X + 1
- the subroutine comes back with `BUN X I` (jump to the address stored in X)
- this one shifts AC left by 4 bits (like multiplying by 16)
```
      ORG 100
100       LDA X
101       BSA SH4      / M[200] <- 102, PC <- 201
102       STA X        / we come back here
103       HLT
104   X,  HEX 1234
      ORG 200
200  SH4, HEX 0        / return address goes here
201       CIL
202       CIL
203       CIL
204       CIL          / 4 circular shifts left
205       AND MSK      / clear the 4 bits that came in from E
206       BUN SH4 I    / PC <- M[200] = 102
207  MSK, HEX FFF0
          END
```
- result: X goes from 1234 to **2340**
- why the AND: CIL rotates through E, so whatever was in E and the top bits of AC end up in the bottom 4 bits, the mask wipes them

## things that trip me up
- PC already points to the next instruction when BSA runs, that's why the saved address is 102 not 101
- the counter for ISZ has to be negative, starting at +3 would loop way too long
- `ADD PTR I` adds the number PTR **points to**, `ADD PTR` would add the address itself

## quick check
in program 2, what changes to make it add 5 numbers instead of 3?
answer: NBR becomes `DEC -5` and two more numbers go after address 150, nothing else changes
