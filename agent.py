from tools import summarize_events

def timeline_parser(text):

    return summarize_events(text)


def root_cause_investigator(timeline):

    return """
Possible Root Cause

• Database connection timeout

• Server overload

• Delayed service restart

• Missing monitoring alert
"""


def postmortem_writer(timeline,cause):

    report=f"""
# Incident Postmortem

## Timeline

{timeline}

---

## Root Cause

{cause}

---

## Impact

Application experienced downtime affecting users.

---

## Resolution

Infrastructure restarted and services recovered.

---

## Preventive Actions

• Improve Monitoring

• Database Health Checks

• Auto Scaling

• Better Alerting

• Regular Disaster Recovery Testing
"""

    return report