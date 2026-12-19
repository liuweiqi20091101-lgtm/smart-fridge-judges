import os
line = "Fourth visit at 2 AM and the cheesecake is still not going to confess — go to bed, detective."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
