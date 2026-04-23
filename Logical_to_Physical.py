import random
import threading
import time

# -----------------------------
# GLOBAL CONFIGURATION
# -----------------------------
FRAME_SIZE = 1024   # bytes
NUM_FRAMES = 16     # physical memory frames

# Physical memory (frame allocation)
physical_memory = [None] * NUM_FRAMES

# Lock for concurrency control
memory_lock = threading.Lock()

# -----------------------------
# PROCESS STATE
# -----------------------------
# Each process has:
# - page table: page -> frame
# - logical address requests

processes = {
    1: {
        "page_table": {0: 2, 1: 5, 2: 8},
        "requests": [(0, 100), (1, 200), (2, 50)]
    },
    2: {
        "page_table": {0: 3, 1: 7, 2: 10},
        "requests": [(1, 300), (0, 400), (2, 20)]
    }
}

# -----------------------------
# STATE TRANSITION FUNCTION
# -----------------------------
def translate_address(process_id, page, offset):
    """
    Transition: (process_state, logical_address) -> physical_address
    """
    page_table = processes[process_id]["page_table"]

    if page not in page_table:
        print(f"[Process {process_id}] PAGE FAULT at page {page}")
        return None

    frame = page_table[page]
    physical_address = frame * FRAME_SIZE + offset

    print(f"[Process {process_id}] Logical ({page}, {offset}) -> Physical {physical_address}")
    return physical_address


# -----------------------------
# PROCESS EXECUTION (THREAD)
# -----------------------------
def execute_process(process_id):
    requests = processes[process_id]["requests"]

    for (page, offset) in requests:
        with memory_lock:   # critical section
            translate_address(process_id, page, offset)

        time.sleep(random.uniform(0.1, 0.5))  # simulate interleaving


# -----------------------------
# CONCURRENT EXECUTION
# -----------------------------
def run_system():
    threads = []

    for pid in processes:
        t = threading.Thread(target=execute_process, args=(pid,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    run_system()