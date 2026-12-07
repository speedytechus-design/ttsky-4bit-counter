/*
 * Copyright (c) 2026 Amar Zecevic
 * SPDX-License-Identifier: Apache-2.0
 *
 * ECE 5960 Final Project - 4-bit synchronous up-counter (sequential)
 * Based on Lab 6 of "Verilog to Digital Chip Introductory Lab Manual Part 2".
 * Change from the manual: Tiny Tapeout's rst_n is active LOW, so the counter
 * clears when rst_n = 0 (the manual's version cleared on rst_n = 1).
 */

`default_nettype none

module tt_um_zecevic_amar_counter (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  wire enable = ui_in[0];

  // 4-bit counter register
  reg [3:0] counter_out;

  always @(posedge clk) begin : counter
    // At every rising edge of the clock, check the reset first
    if (!rst_n) begin
      counter_out <= 4'b0000;            // reset (active low) clears the count
    end
    // If enable is high, count up by one (15 wraps around to 0)
    else if (enable) begin
      counter_out <= counter_out + 4'd1;
    end
    // Otherwise hold the current value
  end

  // All output pins must be assigned. If not used, assign to 0.
  assign uo_out[3:0] = counter_out;
  assign uo_out[7:4] = 4'b0000;
  assign uio_out = 0;
  assign uio_oe  = 0;

  // List all unused inputs to prevent warnings
  wire _unused = &{ena, ui_in[7:1], uio_in, 1'b0};

endmodule
