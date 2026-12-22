from collections import deque

# ==================================================
# GLOBAL INPUT DATA
# ==================================================

roads = ['N', 'E', 'S', 'W']

arrivals = []
events = []

end = 100
threshold = 40

simulation_result = None


# ==================================================
# INPUT VALIDATION
# ==================================================

def get_integer(message, minimum=0):

    while True:
        try:
            value = int(input(message))

            if value < minimum:
                print("Enter a value greater than or equal to", minimum)
            else:
                return value

        except ValueError:
            print("Please enter a valid integer.")


def get_road():

    while True:
        road = input("Enter road (N/E/S/W): ").upper()

        if road in roads:
            return road

        print("Invalid road. Choose N, E, S or W.")


def get_yes_no(message):

    while True:
        choice = input(message).lower()

        if choice in ['y', 'yes']:
            return True

        if choice in ['n', 'no']:
            return False

        print("Please enter Y or N.")


# ==================================================
# MENU INPUT FUNCTIONS
# ==================================================

def add_vehicle():

    vehicle_id = input("Enter vehicle ID: ").strip()

    if not vehicle_id:
        print("Vehicle ID cannot be empty.")
        return

    for vehicle in arrivals:
        if vehicle[0] == vehicle_id:
            print("Vehicle ID already exists.")
            return

    road = get_road()
    arrival_time = get_integer("Enter arrival time: ")
    is_emergency = get_yes_no("Is it an emergency vehicle? (Y/N): ")

    arrivals.append(
        (vehicle_id, road, arrival_time, is_emergency)
    )

    print("Vehicle added successfully.")


def is_valid_event_list(candidate_events):
    """Check that every road event changes the road's current state."""
    ordered_events = sorted(candidate_events, key=get_event_time)
    road_closed = {road: False for road in roads}
    previous_event_time = {}

    for event in ordered_events:
        event_time, road, is_closed = event

        # Two events for the same road at the same time are ambiguous.
        if previous_event_time.get(road) == event_time:
            return False

        # Closing an already closed road or reopening an open road is invalid.
        if road_closed[road] == is_closed:
            return False

        road_closed[road] = is_closed
        previous_event_time[road] = event_time

    return True


def add_road_event(road, event_time, is_closed):
    candidate_events = events + [(event_time, road, is_closed)]

    if not is_valid_event_list(candidate_events):
        if is_closed:
            print("Invalid event: this road is already closed at that time.")
        else:
            print("Invalid event: this road is not closed at that time.")
        print("Check the closure and reopening times and try again.")
        return

    events.append((event_time, road, is_closed))
    print("Road event scheduled successfully.")


def schedule_closure():

    road = get_road()
    event_time = get_integer("Enter closure time: ")

    add_road_event(road, event_time, True)


def schedule_reopening():

    road = get_road()
    event_time = get_integer("Enter reopening time: ")

    add_road_event(road, event_time, False)


def set_parameters():

    global end, threshold

    end = get_integer("Enter simulation end time: ", 1)
    threshold = get_integer("Enter starvation threshold: ", 1)

    print("Simulation parameters updated.")


# ==================================================
# DISPLAY INPUT DATA
# ==================================================

def get_arrival_time(vehicle):
    return vehicle[2]


def get_event_time(event):
    return event[0]


def display_vehicles():

    if not arrivals:
        print("No vehicles have been added.")
        return

    sorted_arrivals = sorted(arrivals, key=get_arrival_time)

    print("\n========== SCHEDULED VEHICLES ==========")

    print("{:<12} {:<10} {:<15} {:<12}".format(
        "Vehicle ID", "Road", "Arrival Time", "Emergency"
    ))

    for vehicle in sorted_arrivals:

        print("{:<12} {:<10} {:<15} {:<12}".format(
            vehicle[0],
            vehicle[1],
            vehicle[2],
            "Yes" if vehicle[3] else "No"
        ))


def display_events():

    if not events:
        print("No road events have been scheduled.")
        return

    sorted_events = sorted(events, key=get_event_time)

    print("\n========== ROAD EVENTS ==========")

    for event in sorted_events:

        status = "CLOSED" if event[2] else "REOPENED"

        print(
            "Time:", event[0],
            "| Road:", event[1],
            "| Status:", status
        )


# ==================================================
# SIMULATION FUNCTIONS
# ==================================================

def has_vehicles(road, emergency_queues, ordinary_queues):

    return (
        len(emergency_queues[road])
        + len(ordinary_queues[road])
    ) > 0


def get_oldest_arrival_time(road, ordinary_queues):

    if ordinary_queues[road]:
        return ordinary_queues[road][0][2]

    return None


# --------------------------------------------------
# ARRIVAL MANAGEMENT
# --------------------------------------------------

def release_vehicles(
    current_time,
    sorted_arrivals,
    arrival_index,
    emergency_queues,
    ordinary_queues
):

    while (
        arrival_index < len(sorted_arrivals)
        and sorted_arrivals[arrival_index][2] <= current_time
    ):

        vehicle = sorted_arrivals[arrival_index]
        road = vehicle[1]

        if vehicle[3]:
            emergency_queues[road].append(vehicle)
        else:
            ordinary_queues[road].append(vehicle)

        print("Vehicle", vehicle[0], "arrived on road", road)

        arrival_index += 1

    return arrival_index


# --------------------------------------------------
# ROAD EVENT MANAGEMENT
# --------------------------------------------------

def process_events(
    current_time,
    sorted_events,
    event_index,
    road_status
):

    while (
        event_index < len(sorted_events)
        and sorted_events[event_index][0] <= current_time
    ):

        event = sorted_events[event_index]

        road = event[1]
        is_closed = event[2]

        road_status[road] = is_closed

        if is_closed:
            print("ROAD CLOSED:", road)
        else:
            print("ROAD REOPENED:", road)

        event_index += 1

    return event_index


# --------------------------------------------------
# EMERGENCY MANAGEMENT
# --------------------------------------------------

def find_emergency_road(emergency_queues, road_status):

    selected_road = None
    earliest_arrival = float('inf')

    for road in roads:

        if not road_status[road] and emergency_queues[road]:

            arrival_time = emergency_queues[road][0][2]

            if arrival_time < earliest_arrival:
                earliest_arrival = arrival_time
                selected_road = road

    return selected_road


# --------------------------------------------------
# STARVATION PREVENTION
# --------------------------------------------------

def find_starved_road(
    current_time,
    threshold,
    road_status,
    ordinary_queues,
    rotation
):

    selected_road = None
    maximum_wait = -1

    # Check roads in circular order to resolve equal waiting times fairly.
    for count in range(4):

        road = roads[(rotation + count) % 4]

        if not road_status[road] and ordinary_queues[road]:

            arrival_time = get_oldest_arrival_time(
                road, ordinary_queues
            )

            waiting_time = current_time - arrival_time

            if waiting_time >= threshold and waiting_time > maximum_wait:
                maximum_wait = waiting_time
                selected_road = road

    return selected_road


# --------------------------------------------------
# NORMAL SIGNAL SELECTION
# --------------------------------------------------

def select_normal_road(
    current_time,
    threshold,
    road_status,
    ordinary_queues,
    rotation
):

    starved_road = find_starved_road(
        current_time,
        threshold,
        road_status,
        ordinary_queues,
        rotation
    )

    if starved_road is not None:

        print("Starvation priority:", starved_road)

        rotation = (roads.index(starved_road) + 1) % 4

        return starved_road, rotation

    for count in range(4):

        road = roads[rotation]

        rotation = (rotation + 1) % 4

        if not road_status[road] and ordinary_queues[road]:

            return road, rotation

    return None, rotation


# --------------------------------------------------
# GREEN SIGNAL DURATION
# --------------------------------------------------

def calculate_green_time(
    road,
    emergency_queues,
    ordinary_queues
):

    total_vehicles = (
        len(emergency_queues[road])
        + len(ordinary_queues[road])
    )

    return min(60, 10 + 3 * total_vehicles)


# --------------------------------------------------
# VEHICLE CROSSING
# --------------------------------------------------

def start_crossing(
    road,
    current_time,
    is_emergency,
    emergency_queues,
    ordinary_queues
):

    if is_emergency:

        if not emergency_queues[road]:
            return None

        vehicle = emergency_queues[road].popleft()

    else:

        if not ordinary_queues[road]:
            return None

        vehicle = ordinary_queues[road].popleft()

    print(
        "Vehicle", vehicle[0],
        "STARTED crossing from", road
    )

    crossing_end = current_time + 3

    return vehicle, current_time, crossing_end


def complete_crossing(
    active_vehicle,
    crossing_start,
    current_time,
    crossing_records,
    emergency_count
):

    if active_vehicle is None:
        return None, emergency_count

    vehicle = active_vehicle

    vehicle_id = vehicle[0]
    road = vehicle[1]
    arrival_time = vehicle[2]
    is_emergency = vehicle[3]

    waiting_time = crossing_start - arrival_time

    crossing_records.append(
        (
            vehicle_id,
            road,
            arrival_time,
            crossing_start,
            waiting_time,
            is_emergency
        )
    )

    if is_emergency:
        emergency_count += 1

    print(
        "Vehicle", vehicle_id,
        "COMPLETED crossing from", road
    )

    return None, emergency_count


# ==================================================
# MAIN SIMULATION ENGINE
# ==================================================

def run_simulation():

    emergency_queues = {
        'N': deque(), 'E': deque(),
        'S': deque(), 'W': deque()
    }

    ordinary_queues = {
        'N': deque(), 'E': deque(),
        'S': deque(), 'W': deque()
    }

    road_status = {
        'N': False, 'E': False,
        'S': False, 'W': False
    }

    sorted_arrivals = sorted(arrivals, key=get_arrival_time)
    sorted_events = sorted(events, key=get_event_time)

    arrival_index = 0
    event_index = 0

    rotation = 0

    current_signal = None
    green_end = 0

    signal_mode = 'normal'

    normal_signal = None
    saved_green_time = 0

    active_vehicle = None
    crossing_start = 0
    crossing_end = 0

    crossing_records = []
    emergency_count = 0

    print("\n========== SIMULATION STARTED ==========")

    for current_time in range(end + 1):

        print("\n---------- TIME:", current_time, "----------")

        # 1. Process vehicle arrivals

        arrival_index = release_vehicles(
            current_time,
            sorted_arrivals,
            arrival_index,
            emergency_queues,
            ordinary_queues
        )

        # 2. Process road events

        event_index = process_events(
            current_time,
            sorted_events,
            event_index,
            road_status
        )

        # 3. Complete previous crossing if finished

        if active_vehicle is not None:

            if current_time >= crossing_end:

                active_vehicle, emergency_count = complete_crossing(
                    active_vehicle,
                    crossing_start,
                    current_time,
                    crossing_records,
                    emergency_count
                )

        # 4. Do not change signals during a crossing

        if active_vehicle is not None:
            continue

        # 5. Check emergency requests

        emergency_road = find_emergency_road(
            emergency_queues,
            road_status
        )

        if emergency_road is not None:

            if signal_mode != 'emergency':

                normal_signal = current_signal

                if current_signal is not None:
                    saved_green_time = max(
                        0, green_end - current_time
                    )
                else:
                    saved_green_time = 0

                signal_mode = 'emergency'

                print("EMERGENCY PREEMPTION")

            current_signal = emergency_road

        # 6. Resume normal signal after emergency service

        elif signal_mode == 'emergency':

            signal_mode = 'normal'

            if (
                normal_signal is not None
                and not road_status[normal_signal]
                and ordinary_queues[normal_signal]
                and saved_green_time > 0
            ):

                current_signal = normal_signal

                green_end = current_time + saved_green_time

                print("RESUMING NORMAL SIGNAL:", current_signal)

            else:

                current_signal = None

            normal_signal = None
            saved_green_time = 0

        # 7. Recheck starvation after every completed crossing.
        # A vehicle already crossing is never interrupted. Once it finishes,
        # a starved road can receive the next safe signal opportunity.
        if signal_mode == 'normal' and current_signal is not None:
            starved_road = find_starved_road(
                current_time,
                threshold,
                road_status,
                ordinary_queues,
                rotation
            )

            if starved_road is not None and starved_road != current_signal:
                print("Switching to starved road:", starved_road)
                current_signal = None

        # 8. Normal signal management

        if signal_mode == 'normal':

            if current_signal is not None:

                if (
                    road_status[current_signal]
                    or not ordinary_queues[current_signal]
                    or current_time >= green_end
                    or current_time + 3 > green_end
                ):

                    print("Normal green signal ended:", current_signal)

                    current_signal = None

            # Select a new normal road

            if current_signal is None:

                selected_road, rotation = select_normal_road(
                    current_time,
                    threshold,
                    road_status,
                    ordinary_queues,
                    rotation
                )

                if selected_road is not None:

                    current_signal = selected_road

                    green_time = calculate_green_time(
                        selected_road,
                        emergency_queues,
                        ordinary_queues
                    )

                    green_end = current_time + green_time

                    print(
                        "NORMAL GREEN:", current_signal,
                        "| Duration:", green_time, "seconds"
                    )

        # 9. Start vehicle crossing

        if current_signal is not None:

            if signal_mode == 'emergency':

                if emergency_queues[current_signal]:

                    result = start_crossing(
                        current_signal,
                        current_time,
                        True,
                        emergency_queues,
                        ordinary_queues
                    )

                else:
                    result = None

            else:

                if (
                    ordinary_queues[current_signal]
                    and current_time + 3 <= green_end
                ):

                    result = start_crossing(
                        current_signal,
                        current_time,
                        False,
                        emergency_queues,
                        ordinary_queues
                    )

                else:
                    result = None

            if result is not None:

                active_vehicle = result[0]
                crossing_start = result[1]
                crossing_end = result[2]

    # 10. Count vehicles remaining at the end

    remaining_vehicles = 0

    for road in roads:

        remaining_vehicles += len(emergency_queues[road])
        remaining_vehicles += len(ordinary_queues[road])

    if active_vehicle is not None:
        remaining_vehicles += 1

    print("\n========== SIMULATION ENDED ==========")

    not_arrived = 0
    for vehicle in sorted_arrivals:
        if vehicle[2] > end:
            not_arrived += 1

    return {
        'records': crossing_records,
        'emergency_count': emergency_count,
        'remaining': remaining_vehicles,
        'not_arrived': not_arrived
    }


# ==================================================
# FINAL REPORT
# ==================================================

def display_report():

    if simulation_result is None:
        print("Please start the simulation first.")
        return

    records = simulation_result['records']

    total_served = len(records)

    served_count = {
        'N': 0, 'E': 0, 'S': 0, 'W': 0
    }

    total_waiting_time = 0
    maximum_waiting_time = 0

    for record in records:

        road = record[1]
        waiting_time = record[4]

        served_count[road] += 1

        total_waiting_time += waiting_time

        if waiting_time > maximum_waiting_time:
            maximum_waiting_time = waiting_time

    if total_served > 0:

        average_waiting_time = (
            total_waiting_time / total_served
        )

    else:
        average_waiting_time = 0

    print("\n========================================")
    print("       FINAL TRAFFIC SIMULATION REPORT")
    print("========================================")

    print("Total vehicles served:", total_served)

    print("Vehicles served per road:")

    for road in roads:
        print(road, ":", served_count[road])

    print("Average waiting time:", round(average_waiting_time, 2), "seconds")

    print("Maximum waiting time:", maximum_waiting_time, "seconds")

    print(
        "Emergency vehicles handled:",
        simulation_result['emergency_count']
    )

    print(
        "Vehicles remaining (arrived but not served):",
        simulation_result['remaining']
    )

    print(
        "Scheduled vehicles not yet arrived:",
        simulation_result['not_arrived']
    )

    print("========================================")


# ==================================================
# RESET PROJECT DATA
# ==================================================

def reset_simulation_data():
    global arrivals, events, end, threshold, simulation_result

    arrivals = []
    events = []
    end = 100
    threshold = 40
    simulation_result = None

    print("All simulation data has been reset.")
    print("You can now enter a new set of vehicles and road events.")


# ==================================================
# MAIN MENU
# ==================================================

def main():

    global simulation_result

    while True:

        print("\n========================================")
        print(" DYNAMIC TRAFFIC SIGNAL MANAGEMENT SYSTEM")
        print("========================================")

        print("1. Add Vehicle")
        print("2. Schedule Road Closure (validated)")
        print("3. Schedule Road Reopening (validated)")
        print("4. Set Simulation Parameters")
        print("5. View Scheduled Vehicles")
        print("6. View Road Events")
        print("7. Start Simulation")
        print("8. View Final Report")
        print("9. Reset and Start a New Simulation")
        print("10. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':

            if simulation_result is not None:
                print("Cannot add vehicles after simulation.")
            else:
                add_vehicle()

        elif choice == '2':

            if simulation_result is not None:
                print("Cannot modify events after simulation.")
            else:
                schedule_closure()

        elif choice == '3':

            if simulation_result is not None:
                print("Cannot modify events after simulation.")
            else:
                schedule_reopening()

        elif choice == '4':

            if simulation_result is not None:
                print("Cannot change parameters after simulation.")
            else:
                set_parameters()

        elif choice == '5':
            display_vehicles()

        elif choice == '6':
            display_events()

        elif choice == '7':

            if simulation_result is not None:
                print("Simulation has already been completed.")

            elif not arrivals:
                print("Please add at least one vehicle first.")

            else:
                simulation_result = run_simulation()
                display_report()

        elif choice == '8':
            display_report()

        elif choice == '9':
            if get_yes_no("This will clear all current data. Continue? (Y/N): "):
                reset_simulation_data()

        elif choice == '10':
            print("Exiting Traffic Signal Management System.")
            break

        else:
            print("Invalid choice. Please try again.")

# ==================================================
# PROGRAM EXECUTION
# ==================================================
main()
