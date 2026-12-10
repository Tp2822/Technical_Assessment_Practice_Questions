Challenge 11: Library Loan Tracker

You're building a tiny loan system for a community library.

Input Format

"Dune:Alice:14;1984:Bob:3;Emma:Alice:0" (book : borrower : days overdue)

Step 1: List Overdue Books

overdue(loans) returns the titles of books more than 0 days overdue, in the order given.

python
overdue("Dune:Alice:14;1984:Bob:3;Emma:Alice:0")
# ["Dune", "1984"]

overdue("")
# []



Step 2: Fines

fine(loans) returns total fines owed, at £0.10 per day overdue, rounded to 2 decimal places.

python
fine("Dune:Alice:14;1984:Bob:3;Emma:Alice:0")  # 1.70



Step 3: Fines by Borrower

fines_by_borrower(loans) returns a dict mapping borrower name to their total fine.

python
fines_by_borrower("Dune:Alice:14;1984:Bob:3;Emma:Alice:0")
# {"Alice": 1.40, "Bob": 0.30}


Step 4: Suspend Repeat Offenders

suspended(loans, threshold=5.00) returns a sorted list of borrowers whose total fine is at or above threshold.

Things to think about: a borrower with multiple overdue books, a borrower with zero fines (should they appear in Step 3's dict?), negative days overdue (malformed data — decide a rule), float rounding.