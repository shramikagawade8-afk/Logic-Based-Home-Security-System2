
# Flowchart – Logic-Based Home Security System

```text
             START
               |
               v
       Read Sensor Facts
               |
               v
        Initialize Knowledge Base
               |
               v
       Apply Logical Rules
               |
               v
       Check Rule Conditions
               |
          +----+----+
          |         |
         YES        NO
          |         |
          v         v
     Infer New Fact  Check Other Rules
          |
          v
     Update Knowledge Base
          |
          v
     Repeat Until No New Facts
          |
          v
       Check Final Facts
          |
          v
       Is ALARM Present?
          |
       +--+--+
       |     |
      YES    NO
       |     |
       v     v
  Alarm ON  Home Safe
       |     |
       v     v
 Notification
       |
       v
      END
```
