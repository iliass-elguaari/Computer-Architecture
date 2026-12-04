# K-Maps (SOP and POS)

- a K-map is a truth table drawn as a grid so you can group the 1s and simplify
- rows/columns go in **gray code order: 00, 01, 11, 10** (only 1 bit changes between neighbours)
- edges wrap around (left/right and top/bottom are neighbours, the 4 corners too)

## rules for groups
- groups of 1, 2, 4, 8, 16 (powers of 2), rectangles only
- make them as **big** as possible, use as **few** as possible
- X (don't care) can be used as a 1 if it helps make a bigger group, otherwise ignore it
- a variable that changes inside a group disappears

## SOP vs POS
- **SOP** (sum of products): group the **1s**, each group is an AND term, OR them together
- **POS** (product of sums): group the **0s**, get F', then flip it with De Morgan (or write each group as an OR term directly)
- Σm(...) = where F = 1 (minterms), ΠM(...) = where F = 0 (maxterms), d(...) = don't cares

## prime implicants
- **PI**: a group that can't get any bigger
- **EPI** (essential): a PI that covers a 1 no other group covers. always in the answer
- answer = all the EPIs + whatever else is needed to cover the leftover 1s

## example
F(A,B,C,D) = Σm(1,3,5,12) + d(2,7,8,11,14,15)
- EPI = **A'D** (covers 1, 3, 5 with 7 as a don't care)
- 12 still needs covering -> AC'D' or ABD'
- F = A'D + AC'D'

## NAND only
- take the SOP, double-invert it: F = ((A'D)' (AC'D')')'
- every AND-OR becomes NAND-NAND

## my handwritten pages
![K-map, EPI and NAND](pages/kmap-epi-nand.jpg)
![SOP and POS](pages/sop-pos.jpg)
