from tiet_kiem import months_to_goal


def run_tests():
    
    assert months_to_goal(5000000, 5000000, 800000) == 0

    
    assert months_to_goal(1000000, 5000000, 800000) == 5

   
    assert months_to_goal(6000000, 5000000, 800000) == 0
    assert months_to_goal(0, 1000000, 300000) == 4

   
    assert months_to_goal(1000000, 5000000, 0) is None
    assert months_to_goal(1000000, 5000000, -100000) is None

   
    assert months_to_goal(0, 100000000, 50000) == 2000
    assert months_to_goal(0, 1000000000, 50000) == 20000

    print("Tat ca 5 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()