def test_reference_coordinates_are_valid():
    lat, lon = 26.9124, 75.7873
    assert -90 <= lat <= 90
    assert -180 <= lon <= 180

def test_speed_range():
    import random
    speed = random.uniform(0, 45)
    assert 0 <= speed <= 45
