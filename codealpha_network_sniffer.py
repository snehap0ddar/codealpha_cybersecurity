
from scapy.all import sniff, get_if_list, conf
from datetime import datetime

print("\n===== NETWORK INTERFACES =====")

interfaces = get_if_list()

for i, interface in enumerate(interfaces):
    print(f"{i}: {interface}")

print("\nDefault interface:", conf.iface)

choice = int(input("\nSelect interface number: "))
selected = interfaces[choice]

print("\nSelected:", selected)
print("Capturing packets for 10 seconds...")
print("Open a website to generate network traffic.\n")

count = 0

def show_packet(packet):
    global count
    count += 1

    print("\nPacket:", count)
    print("Time:", datetime.now().strftime("%H:%M:%S"))
    print("Summary:", packet.summary())

try:
    sniff(
        iface=selected,
        prn=show_packet,
        store=False,
        timeout=10
    )

except Exception as e:
    print("ERROR:", e)

print("\nTotal packets captured:", count)
