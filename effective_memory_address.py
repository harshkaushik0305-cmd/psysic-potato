# Write a program to derive a mathematical expression for effective memory access time, incorporating TLB hit ratio, multi-level paging depth, and memory latency

def effective_access_time(tlb_hit_ratio, tlb_lookup_time, memory_latency, paging_levels):
    hit_time = tlb_lookup_time + memory_latency
    miss_time = tlb_lookup_time + (paging_levels * memory_latency) + memory_latency
    eat = (tlb_hit_ratio * hit_time) + ((1 - tlb_hit_ratio) * miss_time)
    return eat

def derive_expression():
    print("EAT = h * (TLB + M) + (1 - h) * (TLB + n*M + M)")
    print("EAT = h*(TLB + M) + (1 - h)*(TLB + (n+1)*M)")

def main():
    h = 0.8
    tlb = 10
    m = 100
    n = 2
    derive_expression()
    result = effective_access_time(h, tlb, m, n)
    print("Effective Access Time =", result)

if __name__ == "__main__":
    main()