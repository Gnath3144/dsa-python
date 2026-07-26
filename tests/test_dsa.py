from src.dsa_solutions import DSASolutions, ListNode, TreeNode

def test_reverse_list():
    dsa = DSASolutions()
    # 1 -> 2 -> 3 -> None
    n3 = ListNode(3)
    n2 = ListNode(2, n3)
    n1 = ListNode(1, n2)
    
    rev = dsa.reverse_list(n1)
    assert rev.val == 3
    assert rev.next.val == 2
    assert rev.next.next.val == 1
    assert rev.next.next.next is None

def test_path_sum():
    dsa = DSASolutions()
    # Tree:   5
    #        /     #       4   8
    root = TreeNode(5, TreeNode(4), TreeNode(8))
    assert dsa.has_path_sum(root, 9) is True   # 5 + 4
    assert dsa.has_path_sum(root, 13) is True  # 5 + 8
    assert dsa.has_path_sum(root, 5) is False

def test_knapsack():
    dsa = DSASolutions()
    weights = [1, 2, 3]
    values = [60, 100, 120]
    capacity = 5
    max_val = dsa.knapsack_01(weights, values, capacity)
    assert max_val == 220  # item 2 + item 3 (weights 2+3=5, values 100+120=220)
