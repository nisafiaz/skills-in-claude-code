"""
Behavior Tracking Script
Tracks child behavior patterns and suggests interventions
"""

import csv
import datetime
from collections import defaultdict

def log_behavior(child_name, date, behavior, intensity=1, notes=""):
    """
    Log a behavior event
    :param child_name: Name of the child
    :param date: Date of the event
    :param behavior: Description of the behavior
    :param intensity: Scale 1-5 (1=mild, 5=severe)
    :param notes: Additional observations
    """
    with open(f"{child_name}_behaviors.csv", "a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, behavior, intensity, notes])

    print(f"Logged behavior for {child_name}: {behavior}")

def analyze_patterns(child_name):
    """
    Analyze behavior patterns for a child
    :param child_name: Name of the child to analyze
    """
    try:
        behaviors = []
        with open(f"{child_name}_behaviors.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                behaviors.append(row)

        # Count occurrences of each behavior
        behavior_counts = defaultdict(int)
        for behavior_row in behaviors:
            behavior_counts[behavior_row[1]] += 1

        print(f"\nBehavior Analysis for {child_name}:")
        print("="*40)
        for behavior, count in sorted(behavior_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"{behavior}: {count} occurrences")

    except FileNotFoundError:
        print(f"No behavior data found for {child_name}")

def suggest_intervention(behavior):
    """
    Suggest interventions based on common behaviors
    :param behavior: Description of the behavior
    """
    interventions = {
        "hitting": "Teach alternative ways to express frustration, use time-in instead of time-out",
        "not sharing": "Practice sharing through structured activities, model sharing behavior",
        "disruptive talking": "Teach raising hands, provide alternative ways to get attention",
        "refusing to follow directions": "Give warnings before transitions, offer limited choices",
        "lying": "Focus on creating safe environment for honesty, praise truthful admissions"
    }

    behavior_lower = behavior.lower()
    for key, suggestion in interventions.items():
        if key in behavior_lower:
            print(f"Suggested intervention for '{behavior}': {suggestion}")
            return

    print(f"No specific intervention found for '{behavior}'. Consider positive reinforcement for opposite behavior.")

if __name__ == "__main__":
    print("Child Behavior Tracking System")
    print("Commands: log, analyze, suggest, quit")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "log":
            child = input("Child name: ")
            behavior = input("Behavior observed: ")
            intensity = input("Intensity (1-5, default 1): ") or "1"
            notes = input("Additional notes (optional): ")

            log_behavior(child, str(datetime.date.today()), behavior, int(intensity), notes)

        elif command == "analyze":
            child = input("Child name to analyze: ")
            analyze_patterns(child)

        elif command == "suggest":
            behavior = input("Describe the behavior: ")
            suggest_intervention(behavior)

        elif command == "quit":
            break

        else:
            print("Unknown command. Use: log, analyze, suggest, or quit")