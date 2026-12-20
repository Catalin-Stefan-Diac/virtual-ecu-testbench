"""Virtual CAN bus helpers.

A python-can "virtual" bus lives in memory. Every Bus object opened on the
same channel name sees the frames sent by the others, so a tester and a
simulated ECU can talk to each other inside one Python process, with no
hardware and no drivers. That is what lets the tests run on any laptop
and in CI.
"""

from __future__ import annotations

import can

DEFAULT_CHANNEL = "vecu0"

# Classic diagnostic CAN IDs (11-bit), used from week 2 onward.
TESTER_TX_ID = 0x7E0  # tester -> ECU (physical request)
ECU_TX_ID = 0x7E8  # ECU -> tester (response)


def open_virtual_bus(channel: str = DEFAULT_CHANNEL) -> can.BusABC:
    """Open one node on an in-memory CAN bus.

    receive_own_messages=False: a node does not hear its own frames,
    just like a real CAN controller with default settings.
    """
    return can.Bus(interface="virtual", channel=channel, receive_own_messages=False)


def make_frame(arbitration_id: int, data: bytes) -> can.Message:
    """Build a classic 11-bit CAN frame (max 8 data bytes)."""
    if len(data) > 8:
        raise ValueError(f"Classic CAN carries at most 8 bytes, got {len(data)}")
    return can.Message(arbitration_id=arbitration_id, data=data, is_extended_id=False)
