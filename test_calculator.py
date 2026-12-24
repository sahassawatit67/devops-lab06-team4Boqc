def test_percent():
    assert percent(25, 200) == 12.5
    with pytest.raises(ValueError):
        percent(1, 0)