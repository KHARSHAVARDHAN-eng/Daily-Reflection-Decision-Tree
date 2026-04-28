# Daily Reflection – Deterministic Decision Tree

## Objective
Build a deterministic decision system that reflects on a user's day based on structured inputs.

---

## Inputs
- Task Completion: yes / no
- Focus Level: high / medium / low
- Mood: good / neutral / bad
- Distractions: yes / no

---

## Decision Tree Logic

START

IF task_done = yes:
    IF focus = high:
        → Excellent day. Maintain consistency.
    ELSE:
        IF distraction = yes:
            → Reduce distractions tomorrow.
        ELSE:
            → Improve focus strategies.

ELSE:
    IF mood = bad:
        → Rest and reset. Focus on mental well-being.
    ELIF mood = neutral:
        IF distraction = yes:
            → Control distractions.
        ELSE:
            → Plan tasks more realistically.
    ELSE:
        → Improve discipline and execution.

END

---

## Deterministic Nature
- Same input always produces same output
- No randomness
- Pure rule-based logic

---

## Guardrails Against AI Hallucination
- Strict input validation
- No free-text inputs
- No external data dependency
- Fixed output mapping
- No probabilistic or generative logic

---

## Why Not AI/ML Model?
The requirement explicitly demands deterministic logic. Hence, rule-based approach is used instead of probabilistic AI models.

---

## Limitations
- No personalization
- No learning capability
- Static rules

---

## Future Improvements
- Add user history tracking
- Convert into adaptive model
- Integrate feedback loop
