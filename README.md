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

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 4
Enter simulation end time: 35
Enter starvation threshold: 12
Simulation parameters updated.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C01
Enter road (N/E/S/W): N
Enter arrival time: 0
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C02
Enter road (N/E/S/W): N
Enter arrival time: 2
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C03
Enter road (N/E/S/W): E
Enter arrival time: 3
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: AMB1
Enter road (N/E/S/W): E
Enter arrival time: 5
Is it an emergency vehicle? (Y/N): Y
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C04
Enter road (N/E/S/W): S
Enter arrival time: 6
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C05
Enter road (N/E/S/W): W
Enter arrival time: 8
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C06
Enter road (N/E/S/W): N
Enter arrival time: 11
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: FIRE1
Enter road (N/E/S/W): W
Enter arrival time: 15
Is it an emergency vehicle? (Y/N): Y
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C07
Enter road (N/E/S/W): S
Enter arrival time: 22
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 1
Enter vehicle ID: C08
Enter road (N/E/S/W): E
Enter arrival time: 38
Is it an emergency vehicle? (Y/N): N
Vehicle added successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 2
Enter road (N/E/S/W): S
Enter closure time: 10
Road event scheduled successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 3
Enter road (N/E/S/W): S
Enter reopening time: 20
Road event scheduled successfully.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 5

========== SCHEDULED VEHICLES ==========
Vehicle ID   Road       Arrival Time    Emergency   
C01          N          0               No          
C02          N          2               No          
C03          E          3               No          
AMB1         E          5               Yes         
C04          S          6               No          
C05          W          8               No          
C06          N          11              No          
FIRE1        W          15              Yes         
C07          S          22              No          
C08          E          38              No          

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 6

========== ROAD EVENTS ==========
Time: 10 | Road: S | Status: CLOSED
Time: 20 | Road: S | Status: REOPENED

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 7

========== SIMULATION STARTED ==========

---------- TIME: 0 ----------
Vehicle C01 arrived on road N
NORMAL GREEN: N | Duration: 13 seconds
Vehicle C01 STARTED crossing from N

---------- TIME: 1 ----------

---------- TIME: 2 ----------
Vehicle C02 arrived on road N

---------- TIME: 3 ----------
Vehicle C03 arrived on road E
Vehicle C01 COMPLETED crossing from N
Vehicle C02 STARTED crossing from N

---------- TIME: 4 ----------

---------- TIME: 5 ----------
Vehicle AMB1 arrived on road E

---------- TIME: 6 ----------
Vehicle C04 arrived on road S
Vehicle C02 COMPLETED crossing from N
EMERGENCY PREEMPTION
Vehicle AMB1 STARTED crossing from E

---------- TIME: 7 ----------

---------- TIME: 8 ----------
Vehicle C05 arrived on road W

---------- TIME: 9 ----------
Vehicle AMB1 COMPLETED crossing from E
NORMAL GREEN: E | Duration: 13 seconds
Vehicle C03 STARTED crossing from E

---------- TIME: 10 ----------
ROAD CLOSED: S

---------- TIME: 11 ----------
Vehicle C06 arrived on road N

---------- TIME: 12 ----------
Vehicle C03 COMPLETED crossing from E
Normal green signal ended: E
NORMAL GREEN: W | Duration: 13 seconds
Vehicle C05 STARTED crossing from W

---------- TIME: 13 ----------

---------- TIME: 14 ----------

---------- TIME: 15 ----------
Vehicle FIRE1 arrived on road W
Vehicle C05 COMPLETED crossing from W
EMERGENCY PREEMPTION
Vehicle FIRE1 STARTED crossing from W

---------- TIME: 16 ----------

---------- TIME: 17 ----------

---------- TIME: 18 ----------
Vehicle FIRE1 COMPLETED crossing from W
NORMAL GREEN: N | Duration: 13 seconds
Vehicle C06 STARTED crossing from N

---------- TIME: 19 ----------

---------- TIME: 20 ----------
ROAD REOPENED: S

---------- TIME: 21 ----------
Vehicle C06 COMPLETED crossing from N
Switching to starved road: S
Starvation priority: S
NORMAL GREEN: S | Duration: 13 seconds
Vehicle C04 STARTED crossing from S

---------- TIME: 22 ----------
Vehicle C07 arrived on road S

---------- TIME: 23 ----------

---------- TIME: 24 ----------
Vehicle C04 COMPLETED crossing from S
Vehicle C07 STARTED crossing from S

---------- TIME: 25 ----------

---------- TIME: 26 ----------

---------- TIME: 27 ----------
Vehicle C07 COMPLETED crossing from S
Normal green signal ended: S

---------- TIME: 28 ----------

---------- TIME: 29 ----------

---------- TIME: 30 ----------

---------- TIME: 31 ----------

---------- TIME: 32 ----------

---------- TIME: 33 ----------

---------- TIME: 34 ----------

---------- TIME: 35 ----------

========== SIMULATION ENDED ==========

========================================
       FINAL TRAFFIC SIMULATION REPORT
========================================
Total vehicles served: 9
Vehicles served per road:
N : 3
E : 2
S : 2
W : 2
Average waiting time: 4.0 seconds
Maximum waiting time: 15 seconds
Emergency vehicles handled: 2
Vehicles remaining (arrived but not served): 0
Scheduled vehicles not yet arrived: 1
========================================

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 9
This will clear all current data. Continue? (Y/N): Y
All simulation data has been reset.
You can now enter a new set of vehicles and road events.

========================================
 DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM
========================================
 1.⁠ ⁠Add Vehicle
 2.⁠ ⁠Schedule Road Closure
 3.⁠ ⁠Schedule Road Reopening
 4.⁠ ⁠Set Simulation Parameters
 5.⁠ ⁠View Scheduled Vehicles
 6.⁠ ⁠View Road Events
 7.⁠ ⁠Start Simulation
 8.⁠ ⁠View Final Report
 9.⁠ ⁠Reset and Start a New Simulation
10.⁠ ⁠Exit

Enter your choice: 10
Exiting Traffic Signal Management System.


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
