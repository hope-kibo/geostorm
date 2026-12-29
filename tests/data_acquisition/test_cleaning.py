from data_acquisition.domain.cleaner import MeasurementCleaner
from data_acquisition.infrastructure.noaa_wind_parser import NoaaWindParser


def row(**changes):
    base = {"time_tag": "2026-12-27T10:00:00", "source": "SOLAR1",
            "active": True, "proton_speed": 420.0, "proton_density": 5.0}
    return {**base, **changes}


def clean(*rows):
    return MeasurementCleaner().clean(NoaaWindParser().parse(list(rows)))


def test_keeps_only_active_spacecraft():
    assert [m.source for m in clean(row(), row(source="ACE", active=False))] == ["SOLAR1"]


def test_removes_duplicates():
    assert len(clean(row(), row())) == 1


def test_sentinel_becomes_missing():
    assert clean(row(proton_speed=-9999))[0].speed_km_s is None


def test_drops_empty_reading():
    assert clean(row(proton_speed=None, proton_density=-9999)) == []


def test_times_are_utc():
    assert clean(row())[0].time.utcoffset().total_seconds() == 0


def test_impossible_field_becomes_missing():
    assert clean(row())[0].bz_nt is None
