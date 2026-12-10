import pytest
from main import next_state, simulate, time_in_state

def test_cycle_red():
    current = "red"
    assert next_state(current) == "green"

def test_cycle_green():
    current = "green"
    assert next_state(current) == "yellow"

def test_cycle_yellow():
    current = "yellow"
    assert next_state(current) == "red"

def test_cycle_invalid_colour():
    with pytest.raises(ValueError):
        current = "black"
        next_state(current)


def test_cycle_empty_input():
    with pytest.raises(ValueError):
        current = ""
        next_state(current)


def test_cycle_empty_input_with_space():
    with pytest.raises(ValueError):
        current = " "
        next_state(current)


def test_simulate_basic():
    assert simulate("red", 4) == ["red", "green", "yellow", "red", "green"]


def test_simulate_one():
    assert simulate("red", 1) == ["red", "green"]


def test_simulate_zero():
    assert simulate("red", 0) == ["red"]


def test_simulate_negative():
    with pytest.raises(ValueError):
        simulate("red", -10) 


def test_time_in_state_red_to_green():
    assert time_in_state("red", 5) == "green"


def test_time_in_state_red_to_green_two():
    assert time_in_state("red", 7) == "green"


def test_time_in_state_red_to_yellow():
    assert time_in_state("red", 10) == "yellow"


def test_time_in_state_red_to_red_more_than_ten():
    assert time_in_state("red", 12) == "red"


def test_time_in_state_red_to_red_less_than_five():
    assert time_in_state("red", 1) == "red"


def test_time_in_state_empty_string():
    assert time_in_state("", 1) == ""


def test_time_in_state_empty_string_with_space():
    assert time_in_state(" ", 1) == ""