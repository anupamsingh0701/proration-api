from main import calculate_proration
import math

def run_tests():
    # Test v1 April
    res1 = calculate_proration({"old_price": 19, "new_price": 59, "days_remaining": 8, "days_in_actual_month": 30, "spec": "v1"})
    expected1 = (59 - 19) * (8 / 30)
    assert math.isclose(res1, expected1), f"Expected {expected1}, got {res1}"
    print("Test 1 (v1 April): PASS - Charge =", res1)

    # Test v2 Feb (28 days)
    res2 = calculate_proration({"old_price": 19, "new_price": 59, "days_remaining": 6, "days_in_actual_month": 28, "spec": "v2"})
    expected2 = (59 - 19) * (6 / 28)
    assert math.isclose(res2, expected2), f"Expected {expected2}, got {res2}"
    print("Test 2 (v2 Feb 28): PASS - Charge =", res2)

    # Test v1 Feb (28 days actual, but divisor 30)
    res3 = calculate_proration({"old_price": 19, "new_price": 59, "days_remaining": 6, "days_in_actual_month": 28, "spec": "v1"})
    expected3 = (59 - 19) * (6 / 30)
    assert math.isclose(res3, expected3), f"Expected {expected3}, got {res3}"
    print("Test 3 (v1 Feb 28): PASS - Charge =", res3)

    # Test v2 July (31 days)
    res4 = calculate_proration({"old_price": 50, "new_price": 100, "days_remaining": 15, "days_in_actual_month": 31, "spec": "v2"})
    expected4 = (100 - 50) * (15 / 31)
    assert math.isclose(res4, expected4), f"Expected {expected4}, got {res4}"
    print("Test 4 (v2 July 31): PASS - Charge =", res4)

    print("\nALL UNIT TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    run_tests()
