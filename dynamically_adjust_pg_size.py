# Write a program to implement an algorithm to dynamically adjust page size at runtime and evaluate its impact on fragmentation and performance

import random
import time

MIN_PAGE_SIZE = 1024
MAX_PAGE_SIZE = 16384

page_size = 4096
memory = {}
allocations = {}

def allocate(pid, size):
    global memory
    pages = (size + page_size - 1) // page_size
    frames = []
    for i in range(pages):
        frame_id = len(memory) + 1
        memory[frame_id] = page_size
        frames.append(frame_id)
    allocations[pid] = {"size": size, "frames": frames}

def deallocate(pid):
    global memory
    if pid in allocations:
        for f in allocations[pid]["frames"]:
            if f in memory:
                del memory[f]
        del allocations[pid]

def fragmentation():
    internal = 0
    for pid in allocations:
        size = allocations[pid]["size"]
        used = ((size + page_size - 1) // page_size) * page_size
        internal += (used - size)
    return internal

def adjust_page_size():
    global page_size
    frag = fragmentation()
    if frag > 5000 and page_size > MIN_PAGE_SIZE:
        page_size //= 2
    elif frag < 2000 and page_size < MAX_PAGE_SIZE:
        page_size *= 2

def performance_metric():
    return len(memory)

def simulate():
    global page_size
    for i in range(10):
        size = random.randint(500, 10000)
        allocate(i, size)
        adjust_page_size()
        frag = fragmentation()
        perf = performance_metric()
        print("Step:", i, "PageSize:", page_size, "Fragmentation:", frag, "FramesUsed:", perf)
        if i % 3 == 0:
            deallocate(i)

if __name__ == "__main__":
    simulate()