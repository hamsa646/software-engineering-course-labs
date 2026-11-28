# Requirements Table

## Peer Skill Exchange & Mentorship Network

| Req ID | Type | Description | Priority | Acceptance Criteria | Rationale |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Functional | The system shall maintain a time-credit balance for each member, crediting 1 hour upon verified completion of a teaching session. | High | Pass: Time credit transfers from learner to mentor after session sign-off. Fail: Member with 0 credits books session. | Core functionality of the time-banking platform. |
| FR-002 | Functional | The system shall allow members to create and update profiles containing skills they can teach and skills they want to learn. | High | Pass: Saved teaching and learning skills are displayed on the member profile. | Allows members to identify their teaching and learning skills. |
| FR-003 | Functional | The system shall allow members to search for mentors based on the skill they want to learn. | High | Pass: Searching for a skill displays members who offer that skill. | Helps learners find suitable mentors. |
| FR-004 | Functional | The system shall allow learners to request and schedule skill-exchange sessions with available mentors. | High | Pass: A valid session request creates a booking visible to both learner and mentor. | Enables members to arrange skill-exchange sessions. |
| FR-005 | Functional | The system shall allow members to submit ratings and feedback after completing a skill-exchange session. | Medium | Pass: A submitted rating and feedback are stored against the completed session. | Supports mutual feedback and rating validation. |
| NFR-001 | Non-Functional | The session scheduling calendar shall sync with Google Calendar and Outlook via iCal export feeds. | High | Pass: A scheduled session is correctly exported to the connected calendar through the iCal feed under the specified test conditions. | Supports reliable session scheduling across calendars. |
| NFR-002 | Non-Functional | The system shall restrict member and session information to authorized users. | High | Pass: An unauthorized user cannot access protected member or session information. | Protects member privacy and system data. |
