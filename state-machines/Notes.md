# State Machines (sequential circuit design)

## Mealy vs Moore
- **Moore**: output depends only on the **present state** (output written inside the circle)
- **Mealy**: output depends on the present state **and the input** (output written on the arrow, like 1/0)

## analysis (circuit -> what it does)
1. find the flip-flop input equations and the output equation from the circuit
2. state table: present state + input -> next state + output
3. state diagram

## design procedure (the 9 steps)
1. get the state diagram / timing diagram that describes what it should do
2. state table
3. reduce the states (merge states that act the same)
4. state assignment (give each state a binary code, a = 00, b = 01 ...)
5. number of flip-flops = log2(number of states), rounded up
6. pick the flip-flop type
7. excitation table for the flip-flop inputs
8. K-maps -> equations for the flip-flop inputs and the output
9. draw the circuit

## tip
- state reduction: two states are the same if they give the same output **and** go to the same next states for every input

## my handwritten pages
![state diagrams](pages/state-diagrams.jpg)
![Mealy and the 9 steps](pages/mealy-design-steps.jpg)
![design example](pages/design-example.jpg)
