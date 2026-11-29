import json
import pandas as pd

data = []

with open("/var/log/suricata/eve.json") as f:
    for line in f:
        try:
            event = json.loads(line)
            if "src_ip" in event and "dest_ip" in event:
                row = {
                    "src_ip": event.get("src_ip"),
                    "dest_ip": event.get("dest_ip"),
                    "proto": event.get("proto"),
                    "event_type": event.get("event_type"),
                    "label": "attaque" if event.get("event_type") == "alert" else "normal"
                }
                data.append(row)
        except Exception:
            continue

df = pd.DataFrame(data)
df.to_csv("dataset.csv", index=False)

print("Dataset créé :", len(df))
