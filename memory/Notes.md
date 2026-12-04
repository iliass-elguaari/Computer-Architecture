# Memory (RAM)

- memory = a bunch of words. each word = n bits, and has an address
- **2^k words x n bits** -> k address lines, n data lines
- think of it like lockers: the address is the locker number, the word is what's inside

## sizing (how I do the questions)
- 128K x 32: 128K = 2^7 x 2^10 = 2^17 -> **17 address lines, 32 data lines**
- total bits = words x bits per word
- K = 2^10, M = 2^20, G = 2^30

## inside
- a **decoder** takes the address and turns on exactly one row (one word)
- with a 2D layout: one decoder for the row, a mux for the column, so you need way fewer decoder outputs

## write / read
- write: put the address on the address lines, the data on the data lines, R/W = write, memory stores it on the clock
- read: put the address, R/W = read, the word comes out on the data lines

## my handwritten pages
![RAM sizing](pages/ram-sizing.jpg)
![decoder picking the row](pages/memory-decoder.jpg)
![practice questions](pages/memory-exercises.jpg)
