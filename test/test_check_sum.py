from src.check_sum import modulo_11_сheck_sum


def test_good():
    assert modulo_11_сheck_sum("2-266-11156-8")


def test_bad():
    assert not modulo_11_сheck_sum("2-266-11156-3")
