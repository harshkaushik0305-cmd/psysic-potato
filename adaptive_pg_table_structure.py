# Write a program to implement an adaptive page table structure that minimises memory overhead for sparse address spaces in 64-bit architectures

PAGE_SIZE = 4096
BITS_PER_LEVEL = 9
OFFSET_BITS = 12
LEVELS = 4

def new_node():
    return {}

root = new_node()

def get_indices(virtual_address):
    indices = []
    shift = OFFSET_BITS
    for _ in range(LEVELS):
        index = (virtual_address >> shift) & ((1 << BITS_PER_LEVEL) - 1)
        indices.insert(0, index)
        shift += BITS_PER_LEVEL
    return indices

def map_page(virtual_address, frame_number):
    node = root
    indices = get_indices(virtual_address)
    for i in range(LEVELS):
        idx = indices[i]
        if idx not in node:
            node[idx] = new_node()
        node = node[idx]
    node["frame"] = frame_number

def translate(virtual_address):
    node = root
    indices = get_indices(virtual_address)
    for i in range(LEVELS):
        idx = indices[i]
        if idx not in node:
            return None
        node = node[idx]
    if "frame" not in node:
        return None
    offset = virtual_address & ((1 << OFFSET_BITS) - 1)
    return node["frame"] * PAGE_SIZE + offset

def count_nodes(node):
    count = 1
    for k in node:
        if isinstance(node[k], dict):
            count += count_nodes(node[k])
    return count

def main():
    map_page(0x00007f1234567890, 5)
    map_page(0x00007f1234568890, 8)
    map_page(0x00007f9999999990, 12)

    addr1 = translate(0x00007f1234567890)
    addr2 = translate(0x00007f1234568890)
    addr3 = translate(0x00007f9999999990)
    addr4 = translate(0x0000000000001000)

    print("Translated Address 1:", addr1)
    print("Translated Address 2:", addr2)
    print("Translated Address 3:", addr3)
    print("Translated Address 4:", addr4)

    print("Total nodes allocated:", count_nodes(root))

if __name__ == "__main__":
    main()