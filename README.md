#Dynamic Traffic Signal and Intersection Management System

A menu-driven Python simulation of a four-road intersection (N, E, S, W). It advances in one-second steps and handles normal signal rotation, emergency vehicles, road closures and starvation prevention.


##Features
Round-robin signals across the four roads, skipping closed or empty ones
Adaptive green time: min(60, 10 + 3 × vehicles waiting) seconds
Emergency priority: emergency vehicles preempt the normal signal, earliest arrival first
Starvation prevention: a road whose oldest ordinary vehicle has waited at least the threshold gets priority at the next safe opportunity
Road closures and reopenings scheduled in advance, with validation of conflicting events
Input validation for IDs, roads, times and menu choices
Final report with throughput and waiting-time statistics
Requirements
Python 3
No external libraries (only collections.deque)
How to Run


##Menu
Option	Action
1	Add a vehicle (ID, road, arrival time, emergency or not)
2	Schedule a road closure
3	Schedule a road reopening
4	Set simulation end time and starvation threshold
5	View scheduled vehicles
6	View road events
7	Start the simulation
8	View the final report
9	Reset all data
10	Exit

Defaults: end time 100, starvation threshold 40.

After a simulation has run, choose option 9 before entering new data.

###Simulation Rules
Only one vehicle crosses the intersection at a time, and each crossing takes 3 seconds.
A crossing in progress is never interrupted.
At each time step, arrivals are processed first, then road events, then signal decisions.
Vehicles on a closed road stay queued until it reopens. This includes emergency vehicles.
After emergency service, the interrupted green resumes with its remaining time if that road is still open and has vehicles waiting.
Example

Set the end time to 30 (option 4, threshold 40), then add these vehicles:

ID	Road	Arrival	Emergency
V1	N	0	No
V2	E	1	No
A1	S	2	Yes

V1 crosses first. A1 goes next because it is an emergency vehicle, followed by V2.

Result
Vehicles served	3
Average waiting time	2.0 s
Maximum waiting time	5 s
Emergency vehicles handled	1

##Code Structure
Part	Main functions
Input and validation	add_vehicle(), add_road_event(), is_valid_event_list()
Arrivals and road events	release_vehicles(), process_events()
Signal selection	find_emergency_road(), find_starved_road(), select_normal_road()
Crossing	start_crossing(), complete_crossing()
Engine and report	run_simulation(), display_report()

####Limitations
Data is held in memory and is lost when the program exits.
Turning directions and simultaneous movement of non-conflicting lanes are not modelled.
