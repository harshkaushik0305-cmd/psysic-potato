# Write a program to implement a proposed hardware-software co-design model for accelerating address translation using parallel lookup mechanisms

import concurrent.futures
import random
import time

FRAME_SIZE = 4096
OFFSET_BITS = 12
BITS_PER_LEVEL = 9
LEVELS = 4

tlb = {}
l1_cache = {}
l2_cache = {}
page_table = {}

def get_indices(virtual_address):
    indices = []
    shift = OFFSET_BITS
    for _ in range(LEVELS):
        index = (virtual_address >> shift) & ((1 << BITS_PER_LEVEL) - 1)
        indices.insert(0, index)
        shift += BITS_PER_LEVEL
    return tuple(indices)

def map_page(virtual_address, frame):
    page_table[get_indices(virtual_address)] = frame

def tlb_lookup(vaddr):
    key = vaddr >> OFFSET_BITS
    if key in tlb:
        return ("TLB", tlb[key])
    return None

def l1_lookup(vaddr):
    key = vaddr >> OFFSET_BITS
    if key in l1_cache:
        return ("L1", l1_cache[key])
    return None

def l2_lookup(vaddr):
    key = vaddr >> OFFSET_BITS
    if key in l2_cache:
        return ("L2", l2_cache[key])
    return None

def page_table_walk(vaddr):
    idx = get_indices(vaddr)
    if idx in page_table:
        return ("PT", page_table[idx])
    return None

def parallel_lookup(vaddr):
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [
            executor.submit(tlb_lookup, vaddr),
            executor.submit(l1_lookup, vaddr),
            executor.submit(l2_lookup, vaddr),
            executor.submit(page_table_walk, vaddr)
        ]
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result is not None:
                return result
    return None

def update_caches(vaddr, frame):
    key = vaddr >> OFFSET_BITS
    tlb[key] = frame
    l1_cache[key] = frame
    l2_cache[key] = frame

def translate(vaddr):
    res = parallel_lookup(vaddr)
    if res is None:
        print("PAGE FAULT", hex(vaddr))
        return None
    source, frame = res
    update_caches(vaddr, frame)
    offset = vaddr & (FRAME_SIZE - 1)
    physical = frame * FRAME_SIZE + offset
    print(source, "->", hex(vaddr), "=>", physical)
    return physical

def simulate():
    addresses = [random.randint(0, 2**32) for _ in range(10)]
    for i, addr in enumerate(addresses):
        map_page(addr, i + 1)

    for addr in addresses:
        translate(addr)
        time.sleep(0.1)

if __name__ == "__main__":
    simulate()