def next_state(current:str) -> str:
    """Function that returns the next colour in the traffic light."""
    if current.strip() == "":
        raise ValueError("There must be an input!")

    normalized_current = current.strip().lower()

    if normalized_current not in ["red", "green", "yellow"]:
        raise ValueError("The colour must be `red`, `green` or `yellow`!")

    if normalized_current == "red":
        return "green"
    elif normalized_current == "green":
        return "yellow"
    elif normalized_current == "yellow":
        return "red"


def simulate(start: str, steps: int) -> list[str]:
    """Returns a list of the colors visited for the steps specified."""

    if steps < 0:
        raise ValueError("Steps cannot be negative!")

    result = []
    result.append(start)

    while len(result) < steps + 1:
        color = result[-1]
        new_color = next_state(color)

        result.append(new_color)

    return result


def time_in_state(start:str, total_seconds: int) -> str:
    """Returns which state the light is in after total_seconds have passed."""
    if start.strip() == "":
        return ""

    if start:
        pass