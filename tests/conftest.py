"""Shared test fixtures."""

import pytest


@pytest.fixture(autouse=True)
def deterministic_tcp_transaction_ids(monkeypatch: pytest.MonkeyPatch, request: pytest.FixtureRequest) -> None:
    """Start Modbus TCP transaction IDs at 1 so canned responses in tests keep matching.

    Tests that check the random start itself are marked with `random_transaction_id`.
    """
    if request.node.get_closest_marker("random_transaction_id"):
        return
    monkeypatch.setattr("tmodbus.transport.async_tcp.random.randint", lambda _a, _b: 1)


def pytest_configure(config: pytest.Config) -> None:
    """Register custom markers."""
    config.addinivalue_line("markers", "random_transaction_id: use the real random initial transaction ID")
