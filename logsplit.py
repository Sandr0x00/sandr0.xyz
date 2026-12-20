#!/usr/bin/env python3

import os
import re
from collections import defaultdict
from datetime import datetime

with open("access.log", "r") as f:
    log = f.read().splitlines()

fmt = "%Y-%m"

now = datetime.now().strftime(fmt)

os.makedirs("logs", exist_ok=True)

print(now)
lines_by_month = defaultdict(list)
for line in log:
    m = re.match(r"^.*\[(\d{2}/\w{3}/\d{4}:\d\d:\d\d:\d\d \+\d{4})\].*$", line)
    assert m
    date = datetime.strptime(m.group(1), "%d/%b/%Y:%H:%M:%S %z")
    lines_by_month[date.strftime(fmt)].append(line)

for month, lines in lines_by_month.items():
    path = "access.log" if month == now else f"logs/access.{month}.log"
    with open(path, "w") as f:
        f.writelines(f"{line}\n" for line in lines)
