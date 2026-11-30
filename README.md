# Computer Architecture

My notes on computer architecture and digital design, from number systems and flip-flops up to how a basic computer runs its instructions. Each topic has its own folder with my notes, pictures of my handwritten pages, and small Python code that simulates it, with tests.

## Concepts learned
- Number systems: decimal, binary, hex, octal, 2's complement, overflow ([notes](number-systems/Notes.md))
- Logic gates, half and full adders, the parallel adder ([notes](logic-gates-and-adders/Notes.md))
- K-maps, SOP and POS ([notes](k-maps/Notes.md))
- Decoders and encoders ([notes](decoders-and-encoders/Notes.md))
- Multiplexers and demultiplexers ([notes](multiplexers/Notes.md))
- Latches and timing diagrams ([notes](latches-and-timing/Notes.md))
- Flip-flops: SR, JK, D, T, excitation tables, converting one into another ([notes](flip-flops/Notes.md))
- Registers with muxes (load, shift, clear, count) and shift registers ([notes](registers/Notes.md))
- Counters (mod-N, up/down, with D, T and JK flip-flops) ([notes](counters/Notes.md))
- State machines (state tables, state diagrams, design procedure) ([notes](state-machines/Notes.md))
- Arithmetic circuits (full adders + muxes) ([notes](arithmetic-circuit/Notes.md))
- RAM and memory sizing (address lines, data lines, decoders) ([notes](memory/Notes.md))
- Register transfer language, the common bus and addressing modes ([notes](rtl-and-bus/Notes.md))
- The basic computer: instruction format, registers, fetch / decode / execute ([notes](basic-computer/Notes.md))
- Input / output and interrupts ([notes](io-and-interrupts/Notes.md))

Every folder has my notes and pictures of the pages that matter. The Python simulations and tests are being added topic by topic (number systems and flip-flops have them already).

## Running the tests
Needs Python 3.

```bash
./run-tests.sh
```

It runs the tests in every topic folder. The same thing runs on GitHub Actions on every push.
