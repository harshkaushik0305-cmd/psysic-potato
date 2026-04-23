# Write a program to analyze worst-case and average-case translation latency for n-level paging and propose asymptotic optimizations

def worst_case_latency(memory_latency, paging_levels):
    return (paging_levels + 1) * memory_latency

def average_case_latency(memory_latency, paging_levels, tlb_hit_ratio, tlb_lookup_time):
    hit_time = tlb_lookup_time + memory_latency
    miss_time = tlb_lookup_time + (paging_levels + 1) * memory_latency
    return tlb_hit_ratio * hit_time + (1 - tlb_hit_ratio) * miss_time

def asymptotic_analysis():
    print("Worst-case latency: O(n)")
    print("Average-case latency with TLB: O(1) when hit ratio is high")
    print("Without TLB: O(n)")
    print("With multi-level TLB or caching: approaches O(1)")
    print("Using inverted page table: reduces space complexity")
    print("Using huge pages: reduces effective n")
    print("Using page walk cache: reduces repeated memory accesses")

def main():
    memory_latency = 100
    paging_levels = 3
    tlb_hit_ratio = 0.9
    tlb_lookup_time = 10

    wc = worst_case_latency(memory_latency, paging_levels)
    avg = average_case_latency(memory_latency, paging_levels, tlb_hit_ratio, tlb_lookup_time)

    print("Worst-case latency:", wc)
    print("Average-case latency:", avg)
    asymptotic_analysis()

if __name__ == "__main__":
    main()