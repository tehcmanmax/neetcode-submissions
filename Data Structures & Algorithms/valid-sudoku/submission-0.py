class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r, row in enumerate(board):
            for c, digit in enumerate(row):
                if digit == ".":
                    continue
                if (
                    digit in rows[r]
                    or digit in columns[c]
                    or digit in boxes[(r // 3) * 3 + (c // 3)]
                ):
                    return False
                else:
                    rows[r].add(digit)
                    columns[c].add(digit)
                    boxes[(r // 3) * 3 + (c // 3)].add(
                        digit
                    )  # without formula, won't find the boxes
        return True
