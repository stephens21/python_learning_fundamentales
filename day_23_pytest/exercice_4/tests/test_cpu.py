from diagnostics import cpu

def test_cpu_critical():
    assert cpu.diagnostic_cpu(95) == "CRITICAL"


def test_cpu_critical_limit():
    assert cpu.diagnostic_cpu(90) == "CRITICAL"


def test_cpu_warning():
    assert cpu.diagnostic_cpu(75) == "WARNING"


def test_cpu_warning_limit():
    assert cpu.diagnostic_cpu(70) == "WARNING"


def test_cpu_normal():
    assert cpu.diagnostic_cpu(50) == "NORMAL"