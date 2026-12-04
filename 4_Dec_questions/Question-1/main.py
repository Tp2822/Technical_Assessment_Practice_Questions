def overdue(loans: str) -> list[str]:
    """Returns the titles of books more than 0 days overdue."""
    if loans.strip() == "":
        return []

    loans_list = loans.split(";")

    result = []
    for item in loans_list:
        item_list = item.split(":")
        name = item_list[0]
        days = item_list[2]

        if int(days) > 0:
            result.append(name)

    return result


def fines(loans: str) -> float:
    """Returns the total fines owed at £0.10 per day overdue."""
    if loans.strip() == "":
        return 0.00

    loans_list = loans.split(";")

    result = 0.00
    for item in loans_list:
        item_list = item.split(":")
        days = item_list[2]

        if int(days) > 0:
            result += round(int(days) * 0.10, 2)

    return result


def fines_by_borrower(loans: str) -> dict:
    """Returns a dictionary mapping the borrower name to their total fine."""
    if loans.strip() == "":
        return {}

    loans_list = loans.split(";")
    
    result = {}
    for item in loans_list:
        item_list = item.split(":")
        name = item_list[1]
        days = item_list[2]

        if name in result and int(days) > 0:
            result[name] += round(int(days) * 0.10, 2)

        elif name not in result and int(days) > 0:
            result[name] = round(int(days) * 0.10, 2)

    
    return result


def suspended(loans: str, threshold=5.00) -> list:
    """Returns a sorted list of borrowers whose total fine is at or above threshold."""
    if loans.strip() == "":
        return []

    fines = fines_by_borrower(loans)

    result = []
    for name in fines:
        if fines[name] >= threshold:
            result.append(name)

    return result
