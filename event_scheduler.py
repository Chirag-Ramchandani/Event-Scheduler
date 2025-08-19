from datetime import datetime, timedelta

events = {}
user_events = {}

def add_event():
    event_id = input("Enter event_id: ")
    title = input("Enter title: ")
    start_time = datetime.strptime(input("Enter start time (HH:MM): "), "%H:%M")
    end_time = datetime.strptime(input("Enter end time (HH:MM): "), "%H:%M")
    participants = input("Enter participants (comma separated): ").split(",")

    new_event = {
        "event_id": event_id,
        "title": title,
        "start_time": start_time,
        "end_time": end_time,
        "participants": participants
    }

    duration = (end_time - start_time).total_seconds()

    for user in participants:
        if user not in user_events:
            user_events[user] = []

        for e in user_events[user]:
            if not (end_time <= e["start_time"] or start_time >= e["end_time"]):
                existing_duration = (e["end_time"] - e["start_time"]).total_seconds()

                if duration < existing_duration:
                    print("New event rejected.")
                    return
                elif duration > existing_duration:
                    cancel_event(e["event_id"])
                else:
                    if event_id < e["event_id"]:
                        cancel_event(e["event_id"])
                    else:
                        print("New event rejected.")
                    return

    events[event_id] = new_event
    for user in participants:
        user_events[user].append(new_event)
        user_events[user].sort(key=lambda x: x["start_time"])

    print("Event added successfully!")


def list_events():
    user = input("Enter user_id: ")
    if user in user_events:
        for e in user_events[user]:
            print(f"{e['event_id']} | {e['title']} | {e['start_time'].strftime('%H:%M')} - {e['end_time'].strftime('%H:%M')}")
    else:
        print("No events found.")


def cancel_event(event_id=None):
    if not event_id:
        event_id = input("Enter event_id to cancel: ")

    if event_id not in events:
        print("Event not found.")
        return

    event = events.pop(event_id)
    for user in event["participants"]:
        user_events[user] = [e for e in user_events[user] if e["event_id"] != event_id]
    print("Event cancelled.")


def find_free_slot():
    participants = input("Enter participants (comma separated): ").split(",")
    duration_minutes = int(input("Enter duration (minutes): "))
    duration = timedelta(minutes=duration_minutes)

    start_work = datetime.strptime("09:00", "%H:%M")
    end_work = datetime.strptime("18:00", "%H:%M")

    busy = []
    for user in participants:
        for e in user_events.get(user, []):
            busy.append((e["start_time"], e["end_time"]))
    busy.sort()

    merged = []
    for s, e in busy:
        if not merged or s > merged[-1][1]:
            merged.append([s, e])
        else:
            merged[-1][1] = max(merged[-1][1], e)

    prev_end = start_work
    for s, e in merged:
        if s - prev_end >= duration:
            print(f"Free slot: {prev_end.strftime('%H:%M')} - {(prev_end+duration).strftime('%H:%M')}")
            return
        prev_end = max(prev_end, e)

    if end_work - prev_end >= duration:
        print(f"Free slot: {prev_end.strftime('%H:%M')} - {(prev_end+duration).strftime('%H:%M')}")
    else:
        print("No free slot found.")

while True:
    print("\n=== Smart Event Scheduler ===")
    print("1. Add Event")
    print("2. List Events for User")
    print("3. Cancel Event")
    print("4. Find Free Slot")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_event()
    elif choice == "2":
        list_events()
    elif choice == "3":
        cancel_event()
    elif choice == "4":
        find_free_slot()
    elif choice == "5":
        break
    else:
        print("Invalid choice. Try again.")