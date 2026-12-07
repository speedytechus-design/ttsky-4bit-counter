<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

A 4-bit synchronous up-counter built from four flip-flops and an incrementer. On every rising edge of `clk`:

- if `rst_n` is low, the count is cleared to 0 (Tiny Tapeout's reset is active low);
- otherwise, if `enable` (ui[0]) is high, the count goes up by one;
- otherwise the count holds its value.

The output count[3:0] on uo[3:0] runs 0, 1, 2, ... 15 and then wraps back to 0.

| rst_n | enable | Next count        |
|-------|--------|-------------------|
| 0     | X      | 0                 |
| 1     | 0      | count (hold)      |
| 1     | 1      | count + 1 (mod 16)|

## How to test

Hold `rst_n` low for a few clocks, then release it. With `enable` = 0 the outputs stay at 0. Set `enable` = 1 and
the count increases by one per clock, wrapping from 15 to 0. Set `enable` = 0 again and the count freezes.
The cocotb testbench in `test/test.py` checks reset, two full counting cycles (including the wrap), hold, and a
reset in the middle of counting.

## External hardware

None. One switch on ui[0] and four LEDs on uo[0..3] are enough; use a slow clock to see it count.
