def reflection_agent(task_done, focus, mood, distraction):

    # Guardrails (input validation)
    valid_task = ["yes", "no"]
    valid_focus = ["high", "medium", "low"]
    valid_mood = ["good", "neutral", "bad"]
    valid_distraction = ["yes", "no"]

    if task_done not in valid_task:
        return "Invalid input: task_done"
    if focus not in valid_focus:
        return "Invalid input: focus"
    if mood not in valid_mood:
        return "Invalid input: mood"
    if distraction not in valid_distraction:
        return "Invalid input: distraction"

    # Decision Tree Logic
    if task_done == "yes":
        if focus == "high":
            return "Excellent day. Maintain consistency."
        else:
            if distraction == "yes":
                return "Reduce distractions tomorrow."
            else:
                return "Improve focus strategies."

    else:
        if mood == "bad":
            return "Rest and reset. Focus on mental well-being."
        elif mood == "neutral":
            if distraction == "yes":
                return "Control distractions."
            else:
                return "Plan tasks more realistically."
        else:
            return "Improve discipline and execution."


# Example run
print(reflection_agent("no", "low", "neutral", "yes"))
