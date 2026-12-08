import temperature_diagnostic

def test_temperature_critical():
    assert temperature_diagnostic.diagnostic_temperature(85) == "CRITICAL"

def test_temperature_critical_limit():
    assert temperature_diagnostic.diagnostic_temperature(80) == "CRITICAL"

def test_temperature_warning():
    assert temperature_diagnostic.diagnostic_temperature(70) == "WARNING"

def test_temperature_warning_limit():
    assert temperature_diagnostic.diagnostic_temperature(65) == "WARNING"

def test_temperature_normal():
    assert temperature_diagnostic.diagnostic_temperature(60) == "NORMAL"

def test_temperature_normal_limit():
    assert temperature_diagnostic.diagnostic_temperature(0) == "NORMAL"

