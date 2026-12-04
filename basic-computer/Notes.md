# The Basic Computer

- memory: **4096 words x 16 bits** (12 address bits since 2^12 = 4096)
- memory is like a shelf of mailboxes. the program and the data both live there

## instruction format (16 bits)
```
 15 | 14 13 12 | 11 ............ 0
 I  |  opcode  |     address
```
- I = 0 direct: `ADD 1004` adds the number in mailbox 004 (hex 1xxx)
- I = 1 indirect: `9004` mailbox 004 holds the address of the number

## the 8 registers
```
PC   12 bits  address of the next instruction
IR   16 bits  the instruction running right now
AR   12 bits  address we want in memory
DR   16 bits  the number we got from memory
AC   16 bits  accumulator, the running result
TR   16 bits  temporary
INPR  8 bits  input character
OUTR  8 bits  output character
```

## instructions
memory reference (hex, first digit is I=0 / I=1):
```
AND 0xxx/8xxx  AND memory word with AC
ADD 1xxx/9xxx  add memory word to AC
LDA 2xxx/Axxx  load memory word into AC
STA 3xxx/Bxxx  store AC into memory
BUN 4xxx/Cxxx  branch unconditionally
BSA 5xxx/Dxxx  branch and save return address
ISZ 6xxx/Exxx  increment and skip if zero
```
register reference (7xxx): CLA 7800, CLE 7400, CMA 7200, CME 7100, CIR 7080, CIL 7040, INC 7020, SPA 7010, SNA 7008, SZA 7004, SZE 7002, HLT 7001

I/O (Fxxx): INP F800, OUT F400, SKI F200, SKO F100, ION F080, IOF F040

## fetch, decode, execute
```
T0: AR <- PC
T1: IR <- M[AR], PC <- PC + 1
T2: decode the opcode, AR <- IR(0-11), I <- IR(15)
T3: if indirect: AR <- M[AR]
```
LDA after that:
```
T4: DR <- M[AR]
T5: AC <- DR, SC <- 0
```
- SC = sequence counter, it's what gives T0, T1, T2 ... and SC <- 0 starts the next instruction

## my handwritten pages
![instruction list](pages/instruction-list.jpg)
![memory as mailboxes and the instruction format](pages/memory-mailboxes.jpg)
![the 8 registers](pages/registers.jpg)
![LDA fetch decode execute](pages/fetch-decode-execute.jpg)
