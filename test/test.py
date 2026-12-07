# SPDX-FileCopyrightText: © 2026 Amar Zecevic
# SPDX-License-Identifier: Apache-2.0
# cocotb testbench for the 4-bit counter: reset, count 0..15, wrap to 0, hold when enable = 0.

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge


def count(dut):
    return int(dut.uo_out.value) & 0xF


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset (rst_n is active low)
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0          # enable = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    await FallingEdge(dut.clk)
    assert count(dut) == 0, "counter did not clear on reset"
    dut.rst_n.value = 1

    dut._log.info("Hold with enable = 0")
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)
    assert count(dut) == 0, "counter moved while enable = 0"

    dut._log.info("Count up with enable = 1 (two full cycles, checks the 15 -> 0 wrap)")
    dut.ui_in.value = 1          # enable = 1
    for i in range(1, 33):
        await FallingEdge(dut.clk)
        assert count(dut) == i % 16, f"expected {i % 16}, got {count(dut)}"
    dut._log.info("Counted 0..15 twice, wrap OK")

    dut._log.info("Stop counting: enable = 0")
    dut.ui_in.value = 0
    await FallingEdge(dut.clk)
    held = count(dut)
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)
    assert count(dut) == held, "counter did not hold when enable = 0"

    dut._log.info("Count a few more, then reset in the middle of counting")
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 2)
    await FallingEdge(dut.clk)
    assert count(dut) == 0, "reset did not clear the counter while enabled"
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 3)
    await FallingEdge(dut.clk)
    assert count(dut) == 3, f"expected 3 after reset release, got {count(dut)}"

    dut._log.info("All counter checks passed")
