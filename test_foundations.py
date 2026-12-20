"""A typed data contract, validation failures and vectorization checks."""
from dataclasses import dataclass
import numpy as np
import pytest
from benchmark import by_loop, vectorized


@dataclass(frozen=True)
class Day:
    incidents: int
    recorded: int

    def __post_init__(self):
        if not 0 <= self.recorded <= self.incidents:
            raise ValueError("Inconsistent counts")

    @property
    def coverage(self) -> float | None:
        return self.recorded / self.incidents if self.incidents else None


def test_no_observations():
    assert Day(0, 0).coverage is None
    assert Day(10, 7).coverage == .7


@pytest.mark.parametrize("counts", [(2, 3), (-1, 0), (2, -1)])
def test_invalid(counts):
    with pytest.raises(ValueError):
        Day(*counts)


def test_threshold():
    x = np.array([0., 12., 13.])
    for fn in (by_loop, vectorized):
        np.testing.assert_allclose(fn(x), [0., 0., 1.5])
