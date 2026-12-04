# Input / Output and Interrupts

- keyboard -> INPR -> AC -> memory
- memory -> AC -> OUTR -> printer / screen

## flags
- **FGI** (input flag): 1 = a new character is sitting in INPR. goes back to 0 when the CPU takes it
- **FGO** (output flag): 1 = printer is ready. 0 = it's busy printing, CPU has to wait

## I/O instructions (3 jobs: move a character, check a flag, turn interrupts on/off)
```
INP  AC(0-7) <- INPR, FGI <- 0   grab the typed character
OUT  OUTR <- AC(0-7), FGO <- 0   send a character to the printer
SKI  if FGI = 1 skip next        "is a key waiting?"
SKO  if FGO = 1 skip next        "is the printer free?"
ION  IEN <- 1                    interrupts on
IOF  IEN <- 0                    interrupts off
```

## polling vs interrupts
- polling: the CPU keeps checking the flag over and over, wastes time
- interrupts: the hardware watches the flag, the CPU does real work and only gets pulled away when FGI or FGO becomes 1

## interrupt cycle
- R = interrupt flip-flop. R = 1 when IEN = 1 and (FGI = 1 or FGO = 1)
- normal fetch is R'T0, R'T1, R'T2
- when R = 1:
```
RT0: AR <- 0, TR <- PC
RT1: M[AR] <- TR, PC <- 0          save the return address in mailbox 0
RT2: PC <- PC + 1, IEN <- 0, R <- 0, SC <- 0
```
- so it jumps to mailbox 1 (where the service routine starts) and interrupts are off until it's done

## my handwritten pages
![FGI and FGO](pages/input-output-flags.jpg)
![I/O instructions and polling](pages/io-instructions.jpg)
![interrupt cycle](pages/interrupt-cycle.jpg)
