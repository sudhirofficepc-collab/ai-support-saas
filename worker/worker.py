import time
print('Worker placeholder (dev). This process simulates background worker for ingestion/embeddings.')
try:
    while True:
        time.sleep(5)
except KeyboardInterrupt:
    print('Worker stopped.')
