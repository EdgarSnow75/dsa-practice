def is_valid_sudoku(board: list[list[str]]) -> bool:
    rows = {}
    cols = {}
    boxs = {}
    for i in range(len(board)):
        for j in range(len(board[i])):
            num = board[i][j]
            if num == ".":
                continue
            if i not in rows:
                rows[i] = {num}
            else:
                if num in rows[i]:
                    return False
                else:
                    rows[i].add(num)
            if j not in cols:
                cols[j] = {num}
            else:
                if num in cols[j]:
                    return False
                else:
                    cols[j].add(num)
            box_num = (i // 3, j // 3)
            if box_num not in boxs:
                boxs[box_num] = {num}
            else:
                if num in boxs[box_num]:
                    return False
                else:
                    boxs[box_num].add(num)
    return True


# Time: O(n^2) For a n x n grid. It should also be O(N) where N is 81.
# Space: O(n^2) For a n x n grid, For each dict, it gonna take n x n space. It should also be O(N) where N is 81.
# Could be O(1) for both space and time since the grid size does not change and the space taken as well. Its always 81.
