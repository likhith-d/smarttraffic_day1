from eligible import isEligible

def test_eligibility():
    assert isEligible(2, 0.90) == True
    assert isEligible(1, 0.50) == True
    assert isEligible(3, 0.49) == False
    assert isEligible(0, 0.95) == False