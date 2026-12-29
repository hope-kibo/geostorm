from data_acquisition.application.periodic_collector import PeriodicCollector


def test_failing_job_does_not_stop_the_others():
    done = []
    PeriodicCollector([lambda: 1 / 0, lambda: done.append(True)], 1).run_once()
    assert done == [True]
