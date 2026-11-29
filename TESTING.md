# CampusPark - Testing and Rectification

**Name:** Soumalya Roy  
**Enrollment Number:** S26CSEU0641  
**Role:** Learning, Testing and Rectification

## Test Results

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Valid vehicle entry | Assign parking slot | Slot B01 assigned | PASS |
| Duplicate vehicle entry | Reject duplicate entry | Vehicle already inside campus | PASS |
| Invalid passenger count | Display error | Enter a valid number of members | PASS |
| Empty vehicle number | Reject input | Invalid vehicle number | PASS |
| Unverified permission | Deny entry | Permission verification required | PASS |
| Vehicle exit | Release parking slot | Slot B01 released | PASS |
| Reload saved records | Retain vehicle history | Previous record retained | PASS |
| Repeat vehicle visit | Save separate visit | Two visits recorded | PASS |

## Error Handling and Validation

- Duplicate vehicle entries are prevented.
- Invalid passenger counts are rejected.
- Empty vehicle numbers are not accepted.
- Student and logistics vehicles require permission verification.
- Parking slots become available after vehicle exit.
- Previous vehicle records are preserved using JSON file handling.

## Learning Outcomes

- Understanding Python functions and loops.
- Understanding conditional statements.
- Learning file handling using JSON.
- Understanding input validation and exception handling.
- Learning software testing and debugging.

## Conclusion

All eight checks passed during an automated test run on the basic CampusPark source code using sample vehicle records. The tested functions correctly handled vehicle entry, exit, parking allocation, validation and record storage.
