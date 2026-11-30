# Подсчёт OSPF Hello в файле захвата
# Запуск: python3 count_hello.py capture.pcap
# Нужна библиотека scapy: pip install scapy

import sys
from scapy.all import rdpcap, IP

if len(sys.argv) < 2:
    print("Использование: python3 count_hello.py файл.pcap")
    sys.exit(1)

packets = rdpcap(sys.argv[1])

times = []
sizes = []
sources = []

for p in packets:
    if not p.haslayer(IP):
        continue
    if p[IP].proto != 89:          # 89 - номер протокола OSPF
        continue
    data = bytes(p[IP].payload)
    if len(data) < 2 or data[1] != 1:   # второй байт заголовка OSPF - тип, 1 = Hello
        continue
    times.append(float(p.time))
    sizes.append(len(p))
    if p[IP].src not in sources:
        sources.append(p[IP].src)

count = len(times)
print("Файл:", sys.argv[1])
print("OSPF Hello:", count)

if count == 0:
    print("Hello-пакетов нет")
    sys.exit(0)

print("Источники:", ", ".join(sources))
print("Размер пакета, байт:", min(sizes), "-", max(sizes))

if count > 1:
    duration = times[-1] - times[0]
    print("От первого до последнего, с:", round(duration, 1))
    interval = duration / (count - 1)
    print("Средний интервал, с:", round(interval, 2))
    print("Пакетов в минуту:", round(60 / interval, 1))
