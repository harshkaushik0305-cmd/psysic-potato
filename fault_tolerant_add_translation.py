# Write a program to implement a design of a fault-tolerant address translation system capable of detecting and recovering from corrupted page table entries

import random
import copy

PAGE_SIZE = 4096
OFFSET_BITS = 12

page_table = {}
backup_table = {}

def compute_parity(frame):
    return bin(frame).count("1") % 2

def map_page(virtual_address, frame):
    page_number = virtual_address >> OFFSET_BITS
    parity = compute_parity(frame)
    entry = {"frame": frame, "parity": parity}
    page_table[page_number] = entry
    backup_table[page_number] = copy.deepcopy(entry)

def corrupt_entry(page_number):
    if page_number in page_table:
        page_table[page_number]["frame"] ^= 1

def detect_and_recover(page_number):
    if page_number not in page_table:
        return None
    entry = page_table[page_number]
    expected_parity = compute_parity(entry["frame"])
    if expected_parity != entry["parity"]:
        if page_number in backup_table:
            page_table[page_number] = copy.deepcopy(backup_table[page_number])
            return "RECOVERED"
        return "CORRUPTED_NO_BACKUP"
    return "OK"

def translate(virtual_address):
    page_number = virtual_address >> OFFSET_BITS
    offset = virtual_address & (PAGE_SIZE - 1)
    status = detect_and_recover(page_number)
    if status is None:
        print("PAGE FAULT", hex(virtual_address))
        return None
    entry = page_table[page_number]
    physical = entry["frame"] * PAGE_SIZE + offset
    print(status, "->", hex(virtual_address), "=>", physical)
    return physical

def simulate():
    addresses = [random.randint(0, 2**32) for _ in range(5)]
    for i, addr in enumerate(addresses):
        map_page(addr, i + 1)

    corrupt_entry(list(page_table.keys())[2])

    for addr in addresses:
        translate(addr)

if __name__ == "__main__":
    simulate()