# Worker placeholder - in production use Celery / RQ to process ingestion, embeddings, etc.
import time
import os

def main():
    print("Worker started (dev placeholder). Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        print("Worker stopped.")

if __name__ == '__main__':
    main()
