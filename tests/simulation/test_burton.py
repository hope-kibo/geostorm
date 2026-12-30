import pytest

from simulation.domain.burton_model import BurtonModel
from simulation.domain.parameters import SimulationParameters


def run(bz, speed=700, hours=6):
    return BurtonModel().run(SimulationParameters(speed, 15, bz, hours))


def test_southward_field_causes_a_storm():
    assert run(-15).storm_level == "intense"


def test_northward_field_does_not():
    assert run(15).storm_level == "quiet"


def test_stronger_field_gives_deeper_minimum():
    assert run(-20).minimum < run(-10).minimum


def test_one_value_per_hour_plus_start():
    assert len(run(-5, hours=12).dst_nt) == 13


def test_rejects_impossible_parameters():
    with pytest.raises(ValueError):
        run(-5, speed=10)
