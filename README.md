# Computer Architecture

My notes on computer architecture and digital design, from number systems and flip-flops up to how a basic computer runs its instructions. Each topic has its own folder with my notes, pictures of my handwritten pages, and code that actually runs (VHDL for the hardware parts, Python for the math).

## Concepts learned
- Number systems ([notes](number-systems/Notes.md))
  - decimal, binary, hex and octal, with fractions
  - 2's complement and spotting overflow
- Flip-flops ([notes](flip-flops/Notes.md))
  - SR, JK, D and T, characteristic and excitation tables
  - building one flip-flop out of another (D from JK, D from SR, T from SR)

## To be added
- Registers with muxes (load, shift, clear, count)
- Counters (mod-N, up/down, with D and T flip-flops)
- Arithmetic circuits (adders + muxes)
- RAM and memory sizing (address lines, data lines, decoders)
- Register transfer language and the common bus
- The basic computer: instruction format, fetch/decode/execute, interrupts

## Running the tests
Needs Python 3 and [GHDL](https://github.com/ghdl/ghdl).

```bash
./run-tests.sh
```

It runs the Python tests and every VHDL testbench (`tb_*.vhd`). The same thing runs on GitHub Actions on every push.
