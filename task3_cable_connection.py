import heapq


def optimal_cable_connection(cables):
    if len(cables) <= 1:
        return 0
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    
    while len(heap) > 1:
        first_cable = heapq.heappop(heap)
        second_cable = heapq.heappop(heap)
        
        connection_cost = first_cable + second_cable
        total_cost += connection_cost
        
        heapq.heappush(heap, connection_cost)
    
    return total_cost


def optimal_cable_connection_detailed(cables):
    if len(cables) <= 1:
        return 0, []
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    steps = []
    
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        steps.append(f"Connect cables {first} + {second} = {cost}")
        heapq.heappush(heap, cost)
    
    return total_cost, steps


if __name__ == "__main__":
    test_cables_1 = [4, 3, 2, 6]
    result_1 = optimal_cable_connection(test_cables_1)
    print("Task 3 - Optimal Cable Connection")
    print(f"\nTest 1: Cables = {test_cables_1}")
    print(f"Minimum cost: {result_1}")
    
    cost_1, steps_1 = optimal_cable_connection_detailed(test_cables_1)
    print("Steps:")
    for step in steps_1:
        print(f"  {step}")
    
    expected_1 = 29
    assert result_1 == expected_1, f"Test 1 failed: expected {expected_1}, got {result_1}"
    print(f"✓ Test 1 passed")
    
    test_cables_2 = [5, 10, 40, 30, 50]
    result_2 = optimal_cable_connection(test_cables_2)
    print(f"\nTest 2: Cables = {test_cables_2}")
    
    cost_2, steps_2 = optimal_cable_connection_detailed(test_cables_2)
    print(f"Minimum cost: {result_2}")
    print("Steps:")
    for step in steps_2:
        print(f"  {step}")
    expected_2 = 280
    assert result_2 == expected_2, f"Test 2 failed: expected {expected_2}, got {result_2}"
    print(f"✓ Test 2 passed")
    
    test_cables_3 = [10]
    result_3 = optimal_cable_connection(test_cables_3)
    print(f"\nTest 3: Cables = {test_cables_3}")
    print(f"Minimum cost: {result_3}")
    assert result_3 == 0, "Test 3 failed"
    print(f"✓ Test 3 passed")
    
    test_cables_4 = [5, 10]
    result_4 = optimal_cable_connection(test_cables_4)
    print(f"\nTest 4: Cables = {test_cables_4}")
    print(f"Minimum cost: {result_4}")
    assert result_4 == 15, "Test 4 failed"
    print(f"✓ Test 4 passed")
    
    print("\n✓ All Task 3 tests passed")
