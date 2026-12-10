def transpose(matrix: list[list]) -> list[list]:
    """Function that swaps rows and columns of grids."""
    if matrix == [] or matrix == [[], []]:
        return []

    result = []

    for grid in matrix:
        