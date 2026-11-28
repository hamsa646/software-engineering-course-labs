# Use-Case Flow Specification

## UC-03 — Schedule Skill Session

**Primary Actor:** Learner Member  
**Supporting Actors:** Skill Mentor, Calendar Service

### 1. Preconditions

1. The Learner Member is registered and logged into the system.
2. The learner has selected a skill they want to learn.
3. A suitable Skill Mentor is available.
4. The mentor has an available session time slot.

### 2. Postconditions

1. The skill-exchange session is successfully scheduled.
2. The learner and mentor schedules are updated.
3. The session is synchronized with the connected calendar.
4. A booking confirmation is displayed.

### 3. Main Success Scenario

1. Learner Member selects the skill they want to learn.
2. System displays available Skill Mentors who offer the selected skill.
3. Learner selects a Skill Mentor.
4. System displays the mentor's available session time slots.
5. Learner selects a suitable time slot.
6. System checks the learner's available time credits.
7. System creates the skill-exchange session booking.
8. System updates the learner's and mentor's schedules.
9. System synchronizes the session with the connected calendar.
10. System displays a booking confirmation.
11. Use case ends successfully.

### 4. Alternate Flow — Insufficient Time Credits

**6a. Learner has insufficient time credits**

- 6a1. System detects that the learner does not have enough time credits.
- 6a2. System displays an insufficient time-credit message.
- 6a3. System does not create the session booking.
- 6a4. System informs the learner that additional time credits are required before scheduling the session.
