
# ==========================================
# LOGIC-BASED HOME SECURITY SYSTEM
# Propositional Logic + Forward Chaining
# ==========================================

# Knowledge Base: Logical Rules
rules = [
    ({"MOTION", "NIGHT"}, "SUSPICIOUS_ACTIVITY"),
    ({"DOOR_OPEN", "AWAY"}, "UNAUTHORIZED_ENTRY"),
    ({"WINDOW_OPEN", "AWAY"}, "UNAUTHORIZED_ENTRY"),
    ({"SUSPICIOUS_ACTIVITY", "UNAUTHORIZED_ENTRY"}, "INTRUSION"),
    ({"SMOKE_DETECTED"}, "FIRE_WARNING"),
    ({"HIGH_TEMPERATURE", "SMOKE_DETECTED"}, "FIRE_CONFIRMED"),
    ({"INTRUSION"}, "ALARM"),
    ({"FIRE_WARNING"}, "ALARM"),
    ({"ALARM"}, "NOTIFICATION_SENT"),
    ({"MOTION", "DAY"}, "NORMAL_MOVEMENT"),
    ({"DOOR_OPEN", "HOME"}, "FAMILIAR_ACTIVITY"),
    ({"NORMAL_MOVEMENT"}, "FALSE_POSITIVE")
]


# Forward Chaining Algorithm
def forward_chaining(initial_facts):

    facts = set(initial_facts)
    inferred_sequence = []

    print("\nInitial Facts:")
    print(", ".join(sorted(facts)))

    print("\nForward Chaining Started...")
    print("--------------------------------")

    while True:
        new_facts = []

        for conditions, conclusion in rules:

            if conditions.issubset(facts):
                if conclusion not in facts:
                    new_facts.append(conclusion)

        if not new_facts:
            break

        for fact in new_facts:
            if fact not in facts:
                facts.add(fact)
                inferred_sequence.append(fact)
                print("Inferred:", fact)

    print("--------------------------------")
    print("Forward Chaining Completed!")

    return facts, inferred_sequence


# Scenario Testing
def run_scenario(name, initial_facts):

    print("\n\n================================")
    print("SCENARIO:", name)
    print("================================")

    final_facts, sequence = forward_chaining(initial_facts)

    print("\nInferred Facts Sequence:")
    if sequence:
        for fact in sequence:
            print("->", fact)
    else:
        print("No new facts inferred.")

    print("\nFINAL DECISION:")

    if "ALARM" in final_facts:
        print("ALARM TRIGGERED!")
    else:
        print("No Alarm. Home is Safe.")

    if "NOTIFICATION_SENT" in final_facts:
        print("Notification Sent to Owner.")

    if "FALSE_POSITIVE" in final_facts:
        print("False Positive Detected.")

    print("================================")


# Main Program
if __name__ == "__main__":

    print("================================")
    print(" LOGIC-BASED HOME SECURITY SYSTEM")
    print("================================")

    # Scenario 1: All Clear
    run_scenario(
        "ALL CLEAR",
        {"HOME", "DAY"}
    )

    # Scenario 2: Intrusion Attempt
    run_scenario(
        "INTRUSION ATTEMPT",
        {"MOTION", "NIGHT", "DOOR_OPEN", "AWAY"}
    )

    # Scenario 3: Fire Detection
    run_scenario(
        "FIRE DETECTION",
        {"SMOKE_DETECTED", "HIGH_TEMPERATURE"}
    )

    # Scenario 4: False Positive
    run_scenario(
        "FALSE POSITIVE",
        {"MOTION", "DAY", "HOME"}
    )
