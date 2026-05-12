import heapq


def connect_lines(lines_arr) -> int:
    if len(lines_arr) <= 1:
        return 0
    
    heapq.heapify(lines_arr)
    total_cost = 0
    
    while len(lines_arr) > 1:
        first = heapq.heappop(lines_arr)
        second = heapq.heappop(lines_arr)
        cost = first + second
        heapq.heappush(lines_arr, cost)
        total_cost += cost
    return total_cost

def main():
    lines_arr = [4, 10, 3, 5, 1]
    print(lines_arr)
    print(f"Total cost: {connect_lines(lines_arr)}")


if __name__ == '__main__':
    main()