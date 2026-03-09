from statistics.stats import get_randomised_samples

def test_get_randomised_samples():
    """Test for the get_randomised_samples function"""
    participants = [
        {'age': 25, 'height': 180},
        {'age': 30, 'height': 170},
        {'age': 35, 'height': 160},
        {'age': 40, 'height': 150},
        {'age': 45, 'height': 140},
        {'age': 50, 'height': 130},
        {'age': 55, 'height': 120},
        {'age': 60, 'height': 110},
        {'age': 65, 'height': 100},
    ]
    samples = get_randomised_samples(participants, sample_size=5, num_samples=10)
    assert len(samples) == 10
    for sample in samples:
        assert len(sample) <= 5
        for participant in sample:
            assert participant['age'] >= 18
            assert participant['age'] <= 65
            assert participant['height'] >= 150
            assert participant['height'] <= 200