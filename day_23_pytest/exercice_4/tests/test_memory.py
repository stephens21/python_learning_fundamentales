from diagnostics import memory

def test_memory_critical():
    assert memory.diagnostic_memory(95) == "CRITICAL"


def test_memory_critical_limit():
    assert memory.diagnostic_memory(90) == "CRITICAL"


def test_memory_warning():
    assert memory.diagnostic_memory(80) == "WARNING"


def test_memory_warning_limit():
    assert memory.diagnostic_memory(75) == "WARNING"


def test_memory_normal():
    assert memory.diagnostic_memory(50) == "NORMAL"