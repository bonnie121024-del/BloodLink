# BloodLink

**Regional blood-unit sharing planner**: a Streamlit app that helps hospitals move blood units to where they're needed before they expire.

**Live app:** https://bloodlink-ht69tsayfakg5lohf8vhjq.streamlit.app/

![BloodLink app screenshot](docs/app_screenshot_1.png)

## The problem
Blood units expire within days. A regional blood center needs to decide which units ship first, what goes into a courier's cooler, what happens when a courier link fails, and the shortest delivery loop. We answer these with algorithms in `core.py`.

## What the app does
| Tab | Question | Algorithm | Time |
|---|---|---|---|
| 1 · Records & lookup | Find a unit by barcode; drop duplicate records | Hash table index | O(n) |
| 2 · Sort & search | Which units expire in at least *h* hours? | Merge sort + binary search | O(n log n), O(log n) |
| 3 · Priority queue | Which unit ships next? (soonest expiry, then O-negative, then patients helped) | Binary min-heap | O(log n) |
| 4–5 · Greedy vs DP | Pack one courier cooler to help the most patients | Greedy by ratio vs 0/1 knapsack DP | O(n log n), O(n·C) |
| 6 · Routes & network | Fastest courier routes, cheapest link network, who's cut off when a link fails | Dijkstra, Kruskal MST, BFS | O((V+E) log V), O(E log E), O(V+E) |
| 7 · Text scan | Flag labels that carry recalled lot numbers | KMP | O(n + m) |
| 8 · Route optimizer | Shortest courier loop through the chosen hospitals (TSP, NP-hard) | Brute force vs nearest-neighbor heuristic | O(n!) vs ~ O(n²) |
| Speed report | Does the measured time match the Big-O? | Doubling test | - |

## Team
- **Dominic Dionne**: hash index, merge sort and binary search, min-heap, KMP text scan, TSP route optimizer (Parts 1, 2, 3, 7, 8)
- **Bonnie Yang**: greedy, dynamic programming, graph algorithms (Parts 4, 5, 6)
