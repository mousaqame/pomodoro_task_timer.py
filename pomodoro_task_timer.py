import time
import json
import os
from datetime import datetime

LOG_FILE = "session_log.json"

def load_log():
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_log(log):
    with open(LOG_FILE, "w") as file:
        json.dump(log, file, indent=4)

def countdown(minutes, session_name):
    total_seconds = int(minutes * 60)
    while total_seconds >= 0:
        mins = total_seconds // 60
        secs = total_seconds % 60
        print(f"\r{session_name}: {mins:02}:{secs:02}", end="", flush=True)
        time.sleep(1)
        total_seconds -= 1
    print()

def get_positive_number(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def total_focused_today(log):
    today = datetime.now().strftime("%Y-%m-%d")
    total = 0
    for session in log:
        if session["date"] == today and session["status"] == "Completed":
            total += session["duration"]
    return total

def main():
    print("=" * 40)
    print("      CLI TASK TIMER")
    print("=" * 40)

    work_minutes = get_positive_number("Work duration (minutes): ")
    break_minutes = get_positive_number("Break duration (minutes): ")

    completed_sessions = 0
    session_log = load_log()

    while True:
        start_time = datetime.now()
        try:
            print("\nStarting work session...")
            countdown(work_minutes, "Work")

            completed_sessions += 1

            session_log.append({
                "date": start_time.strftime("%Y-%m-%d"),
                "start_time": start_time.strftime("%H:%M:%S"),
                "duration": work_minutes,
                "status": "Completed"
            })

            save_log(session_log)

            print("\a")
            print("Work session complete!")
            print("Time for a break.")

            print("\nStarting break...")
            countdown(break_minutes, "Break")

            print("\a")
            print("Break finished!")
            print(f"Completed work sessions: {completed_sessions}")

            choice = input("\nStart another session? (Y/N): ").strip().lower()
            if choice != "y":
                break

        except KeyboardInterrupt:
            print("\n\nSession stopped early.")
            session_log.append({
                "date": start_time.strftime("%Y-%m-%d"),
                "start_time": start_time.strftime("%H:%M:%S"),
                "duration": work_minutes,
                "status": "Incomplete"
            })
            save_log(session_log)
            break

    print("\n========== SESSION SUMMARY ==========")
    print(f"Completed sessions: {completed_sessions}")
    print(f"Focused minutes today: {total_focused_today(session_log)}")
    print(f"Session log saved to '{LOG_FILE}'")

if __name__ == "__main__":
    main()
