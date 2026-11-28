# Peer Skill Exchange & Mentorship Network

## Lab 1: Requirements Engineering & UML Use-Case Modelling

A time-banking skill exchange platform where community members trade skills, such as one hour of Python tutoring for one hour of Guitar lessons, with mutual feedback and rating validation.

### Contents

- `Requirements/Requirements_Table.md` — Functional and non-functional requirements.
- `UML/Use_Case_Diagram.pdf` — UML use-case diagram for the system.
- `UML/Use_Case_Diagram.drawio` — Editable UML diagram source.
- `Use-Case-Flow/UC-03_Schedule_Skill_Session.md` — Use-case flow specification for scheduling a skill session.

## Actors

- Learner Member
- Skill Mentor
- Calendar Service

## Main Use Cases

- UC-01 Manage Skill Profile
- UC-02 Search/Match Mentor
- UC-03 Schedule Skill Session
- UC-04 Complete Skill Session
- UC-05 Manage Time Credits
- UC-06 Submit Feedback & Rating
- UC-07 Sync Calendar
- UC-08 Check Mentor Availability

## UML Relationships

- `«include»`: UC-03 Schedule Skill Session → UC-08 Check Mentor Availability
- `«extend»`: UC-06 Submit Feedback & Rating → UC-04 Complete Skill Session
