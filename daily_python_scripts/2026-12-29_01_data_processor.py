# Daily script: data_processor
# Generated: 2026-12-29T16:52:51.837822

import random
data=[random.randint(1,100) for _ in range(10)]
print(f"Data: {data}")
print(f"Sum: {sum(data)}, Avg: {sum(data)/len(data):.2f}")
