Challenge 13: Traffic Light Simulator

You're building a simple traffic light controller for a crossing simulation.

Step 1: Next State

next_state(current) returns the next state in the cycle "red" -> "green" -> "yellow" -> "red".

python
next_state("red")     # "green"
next_state("yellow")  # "red"




Step 2: Simulate N Steps

simulate(start, steps) returns a list of the states visited, starting with start, for steps transitions.

python
simulate("red", 4)
# ["red", "green", "yellow", "red", "green"]




Step 3: Timed Durations

Each state has a duration in seconds: red=5, green=4, yellow=1. time_in_state(start, total_seconds) returns which state the light is in after total_seconds have elapsed, starting the clock when start begins.

python
time_in_state("red", 5)   # "green" (red's 5 seconds just finished)
time_in_state("red", 7)   # "green" (2 seconds into green)
time_in_state("red", 10)  # "yellow"




Step 4: Pedestrian Override

Add a pedestrian_waiting flag. If true and the light is "green", it immediately moves to "yellow" rather than waiting out green's full duration. Decide what time_in_state should do with this and write tests for your decision.

Things to think about: total_seconds=0, a full cycle (5+4+1=10 seconds) landing exactly back on the start state, negative seconds (invalid — decide a rule).