# Computer Architecture

My notes on computer architecture and digital design, from number systems and flip-flops up to how a basic computer runs its instructions. Each topic has its own folder with my notes, pictures of my handwritten pages, and small Python code that simulates it, with tests.

## Concepts learned
- Number systems: decimal, binary, hex, octal, 2's complement, overflow ([notes](number-systems/Notes.md))
- Flip-flops: SR, JK, D, T, excitation tables, converting one into another ([notes](flip-flops/Notes.md))
- Logic gates, adders, K-maps (SOP / POS), decoders, encoders, multiplexers
- Latches and timing diagrams
- Registers with muxes (load, shift, clear, count) and shift registers
- Counters (mod-N, up/down, with D, T and JK flip-flops)
- State machines (state tables, state diagrams, design procedure)
- Arithmetic circuits (full adders + muxes)
- RAM and memory sizing (address lines, data lines, decoders)
- Register transfer language and the common bus
- The basic computer: instruction format, fetch / decode / execute, interrupts

Each topic is getting its own folder with my notes, my pages and a Python simulation. The ones without a link yet are on their way.

## Running the tests
Needs Python 3.

```bash
./run-tests.sh
```

It runs the tests in every topic folder. The same thing runs on GitHub Actions on every push.
