# CPSC 335 Final Project Report

## 1. Team and project
- Project option: **BloodLink**
- Student A (Parts 1, 2, 3, 7): Dominic Dionne
- Student B (Parts 4, 5, 6): Bonnie Yand
- Why we chose this project: We chose this project because the medical field seemed like the most interesting to contribute to. Any work done to help save lives is important.

## 2. Links
- Live app (Streamlit Community Cloud): https://bloodlink-ht69tsayfakg5lohf8vhjq.streamlit.app/
- GitHub repository: https://github.com/imdomlol/BloodLink

## 3. Self-check result
**TODO:** screenshot of `python check_project.py` showing 8 of 8 and "Rules check: OK".

![check_project.py result](docs/check_project.png)

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | One pass over the n records, and each dict lookup and insert and each set membership check for duplicates is expected O(1). |
| 2 | merge_sort | O(n log n) | Halving the list gives log n levels of recursion, and merging at each level touches all n items once. |
| 2 | lower_bound | O(log n) | Each loop iteration halves the search range [lo, hi), so it ends after about log2 n steps. |
| 3 | MinHeap.push / pop | O(log n) | The heap is a complete binary tree of height log n, and bubble-up or bubble-down moves at most one level per swap. `peek` is O(1). |
| 4 | greedy_select | **TODO** | |
| 5 | dp_select | **TODO** | |
| 6 | bfs_reachable | **TODO** | |
| 6 | dijkstra | **TODO** | |
| 6 | mst_kruskal | **TODO** | |
| 7 | kmp_search | O(n + m) | Building the failure table is O(m) and the scan is O(n): the text index never moves backwards, and each fallback `j = fail[j-1]` undoes an earlier increment of j, so total fallbacks are bounded by total increments. |
| 8 | tour_brute_force | O(n! · n) | It tries all n! orders of the n stops, and computing each tour's cost takes O(n). |
| 8 | tour_heuristic | O(n²) + O(n³) | Nearest neighbor scans the unvisited stops at each of n steps (O(n²)). Each pass does O(n²) segment reversals, and each costs O(n) to build and price. A small number of passes is enough in practice, so it is polynomial. |

## 5. Doubling test (Speed report tab)

### Test 1: merge_sort (n = number of items)
![merge_sort doubling test from the Speed report tab](docs/merge_sort_doubling_test.png)

| n | seconds | ratio vs previous |
|---|---|---|
| 2,000 | 0.0058 | |
| 4,000 | 0.0135 | 2.33 |
| 8,000 | 0.0310 | 2.30 |
| 16,000 | 0.0619 | 2.00 |
| 32,000 | 0.1242 | 2.00 |

- **Ratio when n doubles:** about 2.0–2.3.
- **Does it match the Big-O?** Yes. For O(n log n), doubling n multiplies the time by 2 · log(2n)/log(n), which is slightly more than 2 (about 2.1 at these sizes). The measured ratios are at or just above 2, as predicted. The extra noise at small n comes from Python overhead such as list slicing, function calls and memory allocation.

### Test 2: kmp_search (n = text length, pattern "abbab", m = 5)
| n | seconds | ratio vs previous |
|---|---|---|
| 20,000 | 0.00285 | |
| 40,000 | 0.00550 | 1.93 |
| 80,000 | 0.01132 | 2.06 |
| 160,000 | 0.02251 | 1.99 |
| 320,000 | 0.04483 | 1.99 |

- **Ratio when n doubles:** about 2.0.
- **Does it match the Big-O?** Yes. With m fixed at 5, O(n + m) is linear in n, so doubling the text should double the time, and the measured ratios are 1.93–2.06. This is a cleaner linear signal than merge sort because KMP has no log factor.

## 6. Greedy vs dynamic programming
**TODO (after Parts 4-5 are done):** in the "4–5 · Greedy vs DP" tab, find a cooler capacity where greedy helps fewer patients than DP. Record the capacity, the greedy value, the DP value and which units each picked, then explain why greedy's best-ratio-first choice was worse.

## 7. The NP-hard part
Measured with `tour_brute_force` and `tour_heuristic` using straightline distances between hospital map coordinates.

| Stops | Orders tried (n!) | Brute force time | Exact cost | Heuristic time | Heuristic cost |
|---|---|---|---|---|---|
| 6 | 720 | TODO | TODO | TODO | TODO |
| 7 | 5,040 | TODO | TODO | TODO | TODO |
| 8 | 40,320 | TODO | TODO | TODO | TODO |
| 9 | 362,880 | TODO | TODO | TODO | TODO |

- **Up to how many stops does brute force finish in under 5 seconds?** TODO
- **How far was the heuristic from the exact answer?** TODO
- **Why can't we use brute force for 50 stops?** TODO

*TODO (after Part 6):* fill in the table from tab 8 (Route optimizer) and add a screenshot.

## 8. Limitations
1. **Static, simulated data.** The units, hospitals and courier links are a fixed snapshot. A real system would need live inventory, expiry clocks counting down, and traffic-aware drive times, and the plan would have to be recomputed as they change.
2. **Each decision is solved separately.** The cooler is packed for one courier using a single value (patients helped), and the route is planned separately. A real dispatcher would weigh blood-type compatibility, demand at each hospital and multiple couriers together. Also, brute-force routing only works up to about 9 stops, so larger routes depend on the heuristic, which is not guaranteed to be optimal.

## 9. Contributions
- **Dominic Dionne (Student A):** Implemented Parts 1, 2, 3, 7 and 8: the hash index, merge sort and lower-bound binary search, the min-heap with a counter for FIFO tie-breaking, KMP string search, and the brute-force and nearest-neighbor. Deployed the app to Streamlit Community Cloud and wrote the README.
- **Partner (Student B):** **TODO**
