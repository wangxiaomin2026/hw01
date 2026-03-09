def solve_queens(n=8):
    """
    求解n皇后问题，返回所有合法的棋盘布局。
    每个布局是一个列表，索引代表行，值代表该行皇后所在的列。
    """
    def backtrack(row, queens, xy_diff, xy_sum):
        if row == n:
            result.append(queens.copy())
            return
        for col in range(n):
            if col not in queens and (row - col) not in xy_diff and (row + col) not in xy_sum:
                queens.append(col)
                xy_diff.append(row - col)
                xy_sum.append(row + col)
                backtrack(row + 1, queens, xy_diff, xy_sum)
                queens.pop()
                xy_diff.pop()
                xy_sum.pop()

    result = []
    backtrack(0, [], [], [])
    return result


def print_board(solution):
    """打印单个棋盘布局"""
    n = len(solution)
    for row in range(n):
        line = ['.'] * n
        line[solution[row]] = 'Q'
        print(' '.join(line))
    print()


if __name__ == "__main__":
    solutions = solve_queens(8)
    print(f"八皇后问题共有 {len(solutions)} 种解法。")
    # 打印前3种解法作为示例
    for i, sol in enumerate(solutions[:3]):
        print(f"解法 {i+1}:")
        print_board(sol)