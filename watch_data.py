from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
import trigger_dag  # this will import your DAG trigger function

class Watcher(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path.endswith("new_data.csv"):
            print("new_data.csv changed, triggering Airflow DAG...")
            trigger_dag.trigger_airflow_dag()

observer = Observer()
observer.schedule(Watcher(), path='./data', recursive=False)
observer.start()

print("Watching for changes in data/new_data.csv...")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
observer.join()
