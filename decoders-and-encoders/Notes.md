# Decoders and Encoders

## decoder (n inputs -> 2^n outputs)
- turns a binary number into "which one line is ON"
- 2-to-4 decoder: inputs A B, outputs D0..D3. D0 = A'B', D1 = A'B, D2 = AB', D3 = AB
- each output is one **minterm**
- built with AND gates (active high)

## enable
- EN = 0 -> all outputs off no matter what the inputs are
- EN = 1 -> works normally
- you can build bigger decoders from smaller ones with the enable (ex: two 2-to-4 -> one 3-to-8, the extra input picks which one is on)

## active high vs active low
- **active high**: the chosen output is 1, the rest 0. built with AND gates
- **active low**: the chosen output is 0, the rest 1. built with NAND gates

## making a function with a decoder
- decoder gives you every minterm for free, you just pick the ones you need
- **SOP**: active high decoder, OR the minterm outputs where F = 1
- **POS**: active low decoder, AND the outputs where F = 0
- ex: F(a,b,c) = Σm(1,3,7) -> OR together D1, D3, D7

## encoder (2^n inputs -> n outputs)
- the opposite: one input line is ON, the output is its number in binary
- 4-to-2: if I2 is on, output = 10
- built with OR gates

## priority encoder
- if more than one input is ON, the **highest** one wins
- has a valid bit V that says "at least one input is on"

## magnitude comparator (1 bit)
- A > B = AB', A < B = A'B, A = B = (A xor B)'

## my handwritten pages
![decoders, encoders, comparator](pages/decoders-encoders.jpg)
![enable and active low](pages/enable-active-low.jpg)
![decoder implementation](pages/decoder-implementation.jpg)
