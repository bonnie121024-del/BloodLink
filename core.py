"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    # Written by Dominic Dionne
    index = {}
    duplicates = []
    seen_duplicates = set()  # O(1) membership check; the list keeps the order found

    # Check each record's key and assign to index or duplicates
    for record in records:
        key_value = record[key]

        # Check if key already exists in index
        if key_value in index:
            # Check if key already exists in duplicates
            if key_value not in seen_duplicates:
                seen_duplicates.add(key_value)
                duplicates.append(key_value)

        # Add new key to index
        else:
            index[key_value] = record

    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    # Written by Dominic Dionne

    # If the list has 0 or 1 items, it is already sorted
    if len(items) <= 1:
        # Return a NEW list
        return items.copy()

    # Split the list in half
    mid = len(items) // 2
    left_half = items[:mid]
    right_half = items[mid:]

    # Recursively sort each half
    sorted_left = merge_sort(left_half, key)
    sorted_right = merge_sort(right_half, key)

    # Merge the sorted halves
    merged = []
    left_index = 0
    right_index = 0
    for _ in range(len(items)):
        # If the left half is exhausted, take from the right half
        if left_index >= len(sorted_left):
            merged.append(sorted_right[right_index])
            right_index += 1

        # If the right half is exhausted, take from the left half
        elif right_index >= len(sorted_right):
            merged.append(sorted_left[left_index])
            left_index += 1

        # Compare the keys of the front items of both halves
        elif key(sorted_left[left_index]) <= key(sorted_right[right_index]):
            merged.append(sorted_left[left_index])
            left_index += 1
        else:
            merged.append(sorted_right[right_index])
            right_index += 1

    return merged


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    # Written by Dominic Dionne
    lo = 0
    hi = len(sorted_items)

    while lo < hi:
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) < target:
            lo = mid + 1
        else:
            hi = mid

    return lo


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        # Written by Dominic Dionne

        # Add the new item with its priority and counter
        self._a.append((priority, self._count, item))
        self._count += 1

        index = len(self._a) - 1

        # Bubble up the new item to maintain the heap property
        while index > 0:
            parent_index = (index - 1) // 2

            # If the new item has a smaller priority than its parent, swap them
            if self._a[index] < self._a[parent_index]:
                self._a[index], self._a[parent_index] = self._a[parent_index], self._a[index]
                index = parent_index
            else:
                break

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        # Written by Dominic Dionne

        if not self._a:
            raise IndexError("peek from an empty heap")
        
        priority, _, item = self._a[0]

        return priority, item

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        # Written by Dominic Dionne

        if not self._a:
            raise IndexError("pop from an empty heap")
        
        # Swap the first and last elements
        self._a[0], self._a[-1] = self._a[-1], self._a[0]

        # Remove the last element (which is now the smallest)
        priority, _, item = self._a.pop()

        # Bubble down the new first element
        if self._a:
            index = 0
            while True:
                left_child_index = 2 * index + 1
                right_child_index = 2 * index + 2
                smallest_index = index

                # Check if the left child exists and is smaller than the current smallest
                if left_child_index < len(self._a) and self._a[left_child_index] < self._a[smallest_index]:
                    smallest_index = left_child_index

                # Check if the right child exists and is smaller than the current smallest
                if right_child_index < len(self._a) and self._a[right_child_index] < self._a[smallest_index]:
                    smallest_index = right_child_index

                # If the smallest is still the current index, we're done
                if smallest_index == index:
                    break

                # Swap the current index with the smallest child
                self._a[index], self._a[smallest_index] = self._a[smallest_index], self._a[index]
                index = smallest_index

        return priority, item


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    # A negative key puts the highest ratio first in our stable merge sort.
    ranked = merge_sort(items, key=lambda item: -item["value"] / item["weight"])
    chosen_ids = []
    total_value = 0
    total_weight = 0

    for item in ranked:
        if total_weight + item["weight"] <= capacity:
            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            total_value += item["value"]

    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    best = []
    for i in range(len(items) + 1):
        best.append([0] * (capacity + 1))

    for i in range(1, len(items) + 1):
        item = items[i - 1]
        weight = item["weight"]
        for space in range(capacity + 1):
            # Both choices use the previous row so each item is used at most once.
            best[i][space] = best[i - 1][space]
            if weight <= space:
                take_value = best[i - 1][space - weight] + item["value"]
                if take_value > best[i][space]:
                    best[i][space] = take_value

    chosen_ids = []
    remaining = capacity
    for i in range(len(items), 0, -1):
        if best[i][remaining] != best[i - 1][remaining]:
            item = items[i - 1]
            chosen_ids.append(item["id"])
            remaining -= item["weight"]

    # Backtracking visits items in reverse input order.
    chosen_ids.reverse()
    return chosen_ids, best[len(items)][capacity], capacity - remaining


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    hops = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor, weight in graph[node]:
            if blocked_edge == (node, neighbor) or blocked_edge == (neighbor, node):
                continue
            if neighbor not in hops:
                hops[neighbor] = hops[node] + 1
                queue.append(neighbor)

    return hops


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}
    prev = {start: None}
    heap = MinHeap()
    heap.push(0, start)

    while len(heap) > 0:
        distance, node = heap.pop()
        # An older entry may still be queued after we find a shorter route.
        if distance > dist[node]:
            continue

        for neighbor, weight in graph[node]:
            new_distance = distance + weight
            if neighbor not in dist or new_distance < dist[neighbor]:
                dist[neighbor] = new_distance
                prev[neighbor] = node
                heap.push(new_distance, neighbor)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    parent = {}
    size = {}
    for node in nodes:
        parent[node] = node
        size[node] = 1

    def find_root(node):
        while node != parent[node]:
            node = parent[node]
        return node

    tree_edges = []
    total_cost = 0
    for u, v, cost in merge_sort(edges, key=lambda edge: edge[2]):
        root_u = find_root(u)
        root_v = find_root(v)
        if root_u == root_v:
            continue

        # Join the smaller tree to the larger tree to keep root searches short.
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        tree_edges.append((u, v, cost))
        total_cost += cost

    return tree_edges, total_cost


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    # Written by Dominic Dionne

    # An empty pattern has no matches
    if not pattern:
        return []

    # Step 1: Build the failure table
    m = len(pattern)
    fail = [0] * m
    j = 0  # length of the longest prefix that is also a suffix so far

    # Compare the pattern against itself, starting at the second character
    for i in range(1, m):
        # On a mismatch, fall back to the next shorter prefix that could still match
        while j > 0 and pattern[i] != pattern[j]:
            j = fail[j - 1]

        # If the characters match, the prefix-suffix grows by one
        if pattern[i] == pattern[j]:
            j += 1
            fail[i] = j

    # Step 2: Scan the text
    n = len(text)
    j = 0  # number of pattern characters matched so far
    occurrences = []

    # Move through the text one character at a time, never going backwards
    for i in range(n):
        # On a mismatch, use the failure table to shift the pattern instead of restarting
        while j > 0 and text[i] != pattern[j]:
            j = fail[j - 1]

        # If the characters match, move to the next pattern character
        if text[i] == pattern[j]:
            j += 1

        # If the whole pattern matched, record where the match started
        if j == m:
            occurrences.append(i - m + 1)

            # Fall back so overlapping matches can still be found
            j = fail[j - 1]

    return occurrences


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    # Written by Dominic Dionne
    # With no stops, the tour is just the start
    if not stops:
        return [start], 0

    top_order = None
    top_cost = None

    # Try every possible order of the stops
    for perm in permutations(stops):
        # Every tour begins at start
        order = [start] + list(perm)
        cost = tour_cost(order, dist)

        # Keep this order if it is the shortest seen so far
        if top_cost is None or cost < top_cost:
            top_order = order
            top_cost = cost

    return top_order, top_cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    # Written by Dominic Dionne
    # Step 1: Nearest neighbor
    order = [start]
    unvisited = list(stops)
    current = start

    # Go until all stops are accounted for
    while unvisited:
        # Find the closest unvisited stop
        nearest = unvisited[0]
        for stop in unvisited:
            if dist[current][stop] < dist[current][nearest]:
                nearest = stop

        # Append that stop and mark visited
        order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Step 2: 2-opt improvement
    top_cost = tour_cost(order, dist)
    improved = True

    # Repeat until a full pass finds no reversal that helps
    while improved:
        improved = False

        # Try reversing every segment order[i..j] (i starts at 1 so start stays first)
        for i in range(1, len(order) - 1):
            for j in range(i + 1, len(order)):
                new_order = order[:i] + order[i:j + 1][::-1] + order[j + 1:]
                new_cost = tour_cost(new_order, dist)

                # Keep the reversal if it makes the tour shorter
                if new_cost < top_cost:
                    order = new_order
                    top_cost = new_cost
                    improved = True

    return order, top_cost


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
