## Part 1 and 2

### State Space
Plane:
- current_airport_iata

### Operators
MOVE(d) = destination, c = current_airport_iata
PRECONDITIONS:
- d in c.neighbors
POSTCONDITIONS:
- c = d
COST:
- Harvesine_distance(c, d)

### Branching factor
b = number of destinations reachable from the current airport

### Function to minimize
total distance (= sum of the distance of the single routes) 

### Part 3

### State Space
Plane:
- current_airport_iata
- last_landing_time

### Operators
MOVE(d, t) d = destination, t = departure_time
PRECONDITIONS:
- t in departures(c, d) = departures from c to d
- t >= last_landing_time + layover
POSTCONDITION:
- current_airport_iata = d
- last_landing_time = departures(c, d).landing_time
COST:
- departures(c, d).landing_time - last_landing_time 

### Branching factor
b = number of destinations reachable from the current airport because we only take the best flight (the one arriving sooner, between all the available ones)

### Function to minimize
amount of time passed from the starting time to the arrival time to the final destination
