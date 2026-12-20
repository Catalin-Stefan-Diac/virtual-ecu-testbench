"""Shared pytest fixtures.

A fixture is setup code that pytest runs before a test and cleans up after
it. Any test that names `tester_bus` or `ecu_bus` as a parameter gets one.
"""

import uuid

import pytest

from vecu.transport.can_bus import open_virtual_bus


@pytest.fixture
def channel() -> str:
    # A unique channel per test, so frames from one test can never leak into another.
    return f"test-{uuid.uuid4().hex[:8]}"


@pytest.fixture
def tester_bus(channel):
    bus = open_virtual_bus(channel)
    yield bus  # the test runs here
    bus.shutdown()  # cleanup runs after the test, even if it failed


@pytest.fixture
def ecu_bus(channel):
    bus = open_virtual_bus(channel)
    yield bus
    bus.shutdown()
