import json
from datetime import datetime, timezone

events = [
    {"event":"process_start","process":"backup-client.exe","parent":"explorer.exe","host":"LAB-01"},
    {"event":"network_connection","process":"backup-client.exe","destination":"telemetry.example.invalid","port":443,"host":"LAB-01"},
    {"event":"login_failed","user":"demo","source_ip":"192.0.2.50","host":"LAB-01"},
    {"event":"login_failed","user":"demo","source_ip":"192.0.2.50","host":"LAB-01"},
    {"event":"login_failed","user":"demo","source_ip":"192.0.2.50","host":"LAB-01"},
]
for event in events:
    event["timestamp"] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(event))
