# Test Cases and Results

## Test Case 1: All Clear

**Input Facts:**
- HOME
- DAY

**Expected Output:** No Alarm. Home is Safe.

**Result:** PASS

## Test Case 2: Intrusion Attempt

**Input Facts:**
- MOTION
- NIGHT
- DOOR_OPEN
- AWAY

**Expected Output:** Alarm Triggered and Notification Sent.

**Result:** PASS

## Test Case 3: Fire Detection

**Input Facts:**
- SMOKE_DETECTED
- HIGH_TEMPERATURE

**Expected Output:** Fire Warning, Alarm Triggered and Notification Sent.

**Result:** PASS

## Test Case 4: False Positive

**Input Facts:**
- MOTION
- DAY
- HOME

**Expected Output:** No Alarm. Normal Movement Detected.

**Result:** PASS

## Overall Testing Conclusion

All four test scenarios were executed successfully. The system generated appropriate decisions using propositional logic and forward chaining.