# Knowledge Base and Logical Rules

## 1. Propositional Symbols

| Symbol | Meaning |
|---|---|
| MOTION | Motion detected |
| NIGHT | It is nighttime |
| DAY | It is daytime |
| DOOR_OPEN | Door is open |
| WINDOW_OPEN | Window is open |
| AWAY | Owner is away |
| HOME | Owner is home |
| SMOKE_DETECTED | Smoke detected |
| HIGH_TEMPERATURE | High temperature detected |
| SUSPICIOUS_ACTIVITY | Suspicious activity |
| UNAUTHORIZED_ENTRY | Unauthorized entry |
| INTRUSION | Intrusion detected |
| FIRE_WARNING | Fire warning |
| FIRE_CONFIRMED | Fire confirmed |
| ALARM | Alarm activated |
| NOTIFICATION_SENT | Notification sent |
| NORMAL_MOVEMENT | Normal movement |
| FALSE_POSITIVE | False positive detected |

## 2. Logical Rules

1. IF MOTION AND NIGHT THEN SUSPICIOUS_ACTIVITY.
2. IF DOOR_OPEN AND AWAY THEN UNAUTHORIZED_ENTRY.
3. IF WINDOW_OPEN AND AWAY THEN UNAUTHORIZED_ENTRY.
4. IF SUSPICIOUS_ACTIVITY AND UNAUTHORIZED_ENTRY THEN INTRUSION.
5. IF SMOKE_DETECTED THEN FIRE_WARNING.
6. IF HIGH_TEMPERATURE AND SMOKE_DETECTED THEN FIRE_CONFIRMED.
7. IF INTRUSION THEN ALARM.
8. IF FIRE_WARNING THEN ALARM.
9. IF ALARM THEN NOTIFICATION_SENT.
10. IF MOTION AND DAY THEN NORMAL_MOVEMENT.
11. IF DOOR_OPEN AND HOME THEN FAMILIAR_ACTIVITY.
12. IF NORMAL_MOVEMENT THEN FALSE_POSITIVE.

## 3. Inference Method

The system uses Forward Chaining. It starts with known sensor facts, checks the logical rules, and adds new inferred facts to the knowledge base until no further facts can be generated.