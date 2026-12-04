from main import overdue, fines, fines_by_borrower, suspended
import pytest

def test_overdue_basic():
    loans = "Dune:Alice:14;1984:Bob:3;Emma:Alice:0"
    assert overdue(loans) == ["Dune", "1984"]


def test_overdue_empty():
    loans = ""
    assert overdue(loans) == []



def test_overdue_empty_with_space():
    loans = " "
    assert overdue(loans) == []


def test_overdue_negative_days():
    loans = "Dune:Alice:-14;1984:Bob:3;Emma:Alice:0"
    assert overdue(loans) == ["1984"]


def test_fines_basic():
    loans = "Dune:Alice:14;1984:Bob:3;Emma:Alice:0"
    assert fines(loans) == 1.70


def test_fines_empty():
    loans = ""
    assert fines(loans) == 0.00


def test_fines_empty_with_spaces():
    loans = " "
    assert fines(loans) == 0.00


def test_fines_negative_days():
    loans = "Dune:Alice:-14;1984:Bob:3;Emma:Alice:0"
    assert fines(loans) == 0.30


def test_fines_by_borrower_basic():
    loans = "Dune:Alice:14;1984:Bob:3;Emma:Alice:0"
    assert fines_by_borrower(loans) == {"Alice": 1.40, "Bob": 0.30}


def test_fines_by_borrower_empty():
    loans = ""
    assert fines_by_borrower(loans) == {}


def test_fines_by_borrower_empty_with_spaces():
    loans = " "
    assert fines_by_borrower(loans) == {}


def test_fines_by_borrower_negative_days():
    loans = "Dune:Alice:14;1984:Bob:-3;Emma:Alice:0"
    assert fines_by_borrower(loans) == {"Alice": 1.40}


def test_suspended_no_matches():
    assert suspended("Dune:Alice:14;1984:Bob:-3;Emma:Alice:0", threshold=5.00) == []


def test_suspended_empty():
    assert suspended("", threshold=5.00) == []


def test_suspended_empty_with_spaces():
    assert suspended(" ", threshold=5.00) == []


def test_suspended_basic():
    assert suspended("Dune:Alice:50;1984:Bob:0;Emma:Alice:10", threshold=5.00) == ["Alice"]