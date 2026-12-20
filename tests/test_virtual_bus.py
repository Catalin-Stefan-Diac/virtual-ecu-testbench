"""Smoke tests: prove the virtual CAN bus behaves like a real one."""

import pytest

from vecu.transport.can_bus import ECU_TX_ID, TESTER_TX_ID, make_frame


def test_frame_sent_by_tester_reaches_ecu(tester_bus, ecu_bus):
    # 0x02 0x10 0x01 = a UDS "DiagnosticSessionControl - default session" request
    # in a single ISO-TP frame. We only check transport here, not UDS.
    tester_bus.send(make_frame(TESTER_TX_ID, bytes([0x02, 0x10, 0x01])))

    received = ecu_bus.recv(timeout=1.0)

    assert received is not None, "ECU received nothing within 1 s"
    assert received.arbitration_id == TESTER_TX_ID
    assert bytes(received.data) == bytes([0x02, 0x10, 0x01])


def test_ecu_can_answer_tester(tester_bus, ecu_bus):
    tester_bus.send(make_frame(TESTER_TX_ID, bytes([0x02, 0x10, 0x01])))
    ecu_bus.recv(timeout=1.0)

    ecu_bus.send(make_frame(ECU_TX_ID, bytes([0x02, 0x50, 0x01])))
    answer = tester_bus.recv(timeout=1.0)

    assert answer is not None
    assert answer.arbitration_id == ECU_TX_ID


def test_node_does_not_hear_its_own_frames(tester_bus, ecu_bus):
    tester_bus.send(make_frame(TESTER_TX_ID, b"\x01"))

    assert tester_bus.recv(timeout=0.2) is None


def test_silent_bus_returns_none(ecu_bus):
    assert ecu_bus.recv(timeout=0.2) is None


def test_frame_longer_than_8_bytes_is_rejected():
    with pytest.raises(ValueError):
        make_frame(TESTER_TX_ID, bytes(9))
