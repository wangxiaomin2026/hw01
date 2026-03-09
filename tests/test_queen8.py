import pytest
from src.queen8 import solve_queens

def test_8_queens_solution_count():
    """测试八皇后问题的解法数量是否为92种"""
    solutions = solve_queens(8)
    assert len(solutions) == 92, f"期望92种解法，实际得到{len(solutions)}种"

def test_4_queens_solution_count():
    """测试四皇后问题的解法数量是否为2种"""
    solutions = solve_queens(4)
    assert len(solutions) == 2, f"期望2种解法，实际得到{len(solutions)}种"

if __name__ == "__main__":
    pytest.main([__file__])

