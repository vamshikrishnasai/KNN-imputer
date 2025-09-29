import random
import json

def generate_packet(packet_id):
    def randf(a, b): return round(random.uniform(a, b), 2)

    packet = {
        "id": packet_id,
        "langitude": randf(10.0, 20.0),
        "longitude": randf(30.0, 40.0),
        "temperature": randf(20.0, 40.0),
        "pressure": randf(950.0, 1050.0),
        "ct": randf(0, 100),
        "ppm": randf(300, 800),
        "altitude": randf(100, 500),
        "axis": {
            "x": randf(-10, 10),
            "y": randf(-10, 10),
            "z": randf(-10, 10)
        },
        "rotation": {
            "acc_x": randf(-1, 1),
            "acc_y": randf(-1, 1),
            "acc_z": randf(-1, 1)
        }
    }

    # Randomly remove 1–3 fields to simulate partial missingness
    fields_to_null = random.sample([
        "langitude", "longitude", "temperature", "pressure", "ct", "ppm", "altitude",
        "axis.x", "axis.y", "axis.z",
        "rotation.acc_x", "rotation.acc_y", "rotation.acc_z"
    ], k=random.randint(1, 3))

    for field in fields_to_null:
        parts = field.split(".")
        if len(parts) == 1:
            packet[parts[0]] = None
        else:
            packet[parts[0]][parts[1]] = None

    return packet

# Total packets
total_packets = 200
missing_packet_ids = set(random.sample(range(total_packets), 50))  # 50 full missing

# Final list
packets = []

for i in range(total_packets):
    if i in missing_packet_ids:
        packets.append(None)  # Entire packet is missing
    else:
        packets.append(generate_packet(i + 1))

# Save to file
with open("packets_with_missing.json", "w") as f:
    json.dump(packets, f, indent=2)

print("✅ 200 packets created with ~50 missing packets saved to 'packets_with_missing.json'")
