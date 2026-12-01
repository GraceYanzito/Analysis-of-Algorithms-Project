import argparse
import heapq
import random
import time
from collections import Counter
from itertools import count

from testDictionary import trail_data


# ----------------------------------------------------------------------
# Graph & Matrix Helpers
# ----------------------------------------------------------------------
def build_matrix_from_dict(data):
    """Builds an adjacency matrix and ID maps from the trail data dictionary."""
    nodes = list(data.keys())
    node_to_idx = {name: i for i, name in enumerate(nodes)}
    idx_to_node = {i: name for i, name in enumerate(nodes)}
    n = len(nodes)
    matrix = [[0] * n for _ in range(n)]

    for u_name, props in data.items():
        for v_name, ep in props.get("connections", {}).items():
            if v_name in node_to_idx:
                matrix[node_to_idx[u_name]][node_to_idx[v_name]] = ep["distance"]

    return n, matrix, node_to_idx, idx_to_node


def validate_graph(data):
    """Returns a list of human-readable warnings about likely data-entry problems."""
    warnings = []
    for u, props in data.items():
        for v, ep in props.get("connections", {}).items():
            if v == u:
                warnings.append(f"{u} has a self-loop ({ep['distance']} mi).")
            elif v not in data:
                warnings.append(f"{u} -> {v}: '{v}' is not defined, edge is ignored.")
            else:
                back = data[v].get("connections", {}).get(u)
                if back is None:
                    warnings.append(f"{u} -> {v} is one-way (no edge back).")
                elif back["distance"] != ep["distance"] and u < v:
                    warnings.append(
                        f"{u} <-> {v} distances differ "
                        f"({ep['distance']} vs {back['distance']} mi)."
                    )
    return warnings


def dijkstra_to(matrix, target):
    """Shortest distance from every node TO `target` (handles directed matrices)."""
    n = len(matrix)
    rev = list(zip(*matrix))
    dist = [float("inf")] * n
    dist[target] = 0
    pq = [(0, target)]

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v in range(n):
            w = rev[u][v]
            if w and d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))

    return dist


def dijkstra_path(matrix, start, goal):
    n = len(matrix)
    dist = [float("inf")] * n
    parent = [None] * n
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)
        if u == goal:
            break
        if d > dist[u]:
            continue
        for v in range(n):
            w = matrix[u][v]
            if w and d + w < dist[v]:
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    if dist[goal] == float("inf"):
        return None, float("inf")

    path = []
    curr = goal
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    return path[::-1], dist[goal]

# ----------------------------------------------------------------------
# Scoring & Search
# ----------------------------------------------------------------------
def score_route(path, matrix, start_node, history):
    """Returns scoring metrics for evaluating the quality of a trail."""
    seen_nodes, seen_edges = {start_node}, set()
    new_nodes = fresh = repeat = 0

    for u, v in zip(path, path[1:]):
        w = matrix[u][v]
        if v not in seen_nodes:
            seen_nodes.add(v)
            if v not in history:
                new_nodes += 1

        e = frozenset((u, v))
        if e not in seen_edges and not (u in history and v in history):
            fresh += w
        else:
            repeat += w
        seen_edges.add(e)

    total = fresh + repeat
    return (new_nodes, fresh, -repeat), total, new_nodes, fresh, repeat

def is_valid_path(path, matrix, max_distance, start_node, return_to_start, max_node_visits):
    """Verifies edges exist, constraints are respected, and total distance fits budget."""
    if len(path) < 2 or path[0] != start_node:
        return False
    if return_to_start and path[-1] != start_node:
        return False

    visits = Counter([start_node])
    used_dir_edges = set()
    total_dist = 0.0

    for i, (u, v) in enumerate(zip(path, path[1:])):
        w = matrix[u][v]
        if w <= 0:
            return False
        if (u, v) in used_dir_edges:
            return False
        used_dir_edges.add((u, v))

        # Allow returning to start_node on the final step even if max_node_visits == 1
        is_final_return = return_to_start and (i == len(path) - 2) and (v == start_node)
        visits[v] += 1
        if not is_final_return and visits[v] > max_node_visits:
            return False

        total_dist += w

    return total_dist <= max_distance


# ----------------------------------------------------------------------
# GRASP and local search
# ----------------------------------------------------------------------

def grasp_construct(num_nodes, matrix,max_distance,start_node,return_to_start,history,max_node_visits,neighbors,home,alpha,):
    path = [start_node]
    node_visits = Counter({start_node: 1})
    used_dir_edges = set()
    dist = 0.0

    while True:
        curr = path[-1]

        # If loop mode and we returned to start after moving, decide whether to stop or keep going
        if return_to_start and curr == start_node and len(path) > 1:
            # Stop with 60% probability once a valid loop is completed, or if we hit visit limit
            if node_visits[start_node] > max_node_visits or random.random() < 0.6:
                break

        prev = path[-2] if len(path) > 1 else None
        is_true_dead_end = (
            prev is not None
            and len(neighbors[curr]) == 1
            and neighbors[curr][0][0] == prev
        )

        candidates = []
        for nxt, w in neighbors[curr]:
            if nxt == prev and not is_true_dead_end:
                continue
            if (curr, nxt) in used_dir_edges:
                continue

            is_closing_loop = return_to_start and nxt == start_node and len(path) > 1
            if not is_closing_loop and node_visits[nxt] >= max_node_visits:
                continue
            if dist + w > max_distance:
                continue
            if return_to_start and dist + w + home[nxt] > max_distance:
                continue

            # Greedy heuristic score for candidate edge (curr -> nxt)
            is_new_node = 1.0 if (node_visits[nxt] == 0 and nxt not in history) else 0.0
            edge_key = frozenset((curr, nxt))
            is_fresh_edge = (
                edge_key not in {frozenset(e) for e in used_dir_edges}
                and not (curr in history and nxt in history)
            )
            # Prioritize new nodes heavily, then fresh mileage, penalize repeating edges
            h_score = (is_new_node * 100.0) + (w if is_fresh_edge else -w * 0.5)
            candidates.append((h_score, nxt, w))

        if not candidates:
            break

        # Build Restricted Candidate List (RCL) based on alpha (0 = pure greedy, 1 = pure random)
        scores = [c[0] for c in candidates]
        s_max, s_min = max(scores), min(scores)
        threshold = s_max - alpha * (s_max - s_min)
        rcl = [c for c in candidates if c[0] >= threshold - 1e-9]

        _, chosen_nxt, chosen_w = random.choice(rcl)
        used_dir_edges.add((curr, chosen_nxt))
        node_visits[chosen_nxt] += 1
        path.append(chosen_nxt)
        dist += chosen_w

    # Ensure loop routes end at start_node using shortest path back if construction stalled early
    if return_to_start and path[-1] != start_node:
        back_path, back_dist = dijkstra_path(matrix, path[-1], start_node)
        if back_path and dist + back_dist <= max_distance:
            candidate_path = path + back_path[1:]
            if is_valid_path(
                candidate_path, matrix, max_distance, start_node, True, max_node_visits
            ):
                path = candidate_path

    return path

def grasp_local_search(path, num_nodes, matrix, max_distance, start_node, return_to_start, history, max_node_visits, neighbors):
    if len(path) < 2:
        return path

    best_path = list(path)
    best_key = score_route(best_path, matrix, start_node, history)[0]
    improved = True

    while improved:
        improved = False

        for i in range(len(best_path) - 1):
            u, v = best_path[i], best_path[i + 1]
            for mid, w1 in neighbors[u]:
                if mid in best_path or mid in history:
                    continue
                w2 = matrix[mid][v]
                if w2 > 0:
                    cand = best_path[: i + 1] + [mid] + best_path[i + 1 :]
                    if is_valid_path(
                        cand, matrix, max_distance, start_node, return_to_start, max_node_visits
                    ):
                        cand_key = score_route(cand, matrix, start_node, history)[0]
                        if cand_key > best_key:
                            best_path = cand
                            best_key = cand_key
                            improved = True
                            break
            if improved:
                break

        if improved:
            continue

        # Neighborhood 2: 2-opt Sub-segment Reversal
        for i in range(1, len(best_path) - 2):
            for j in range(i + 1, len(best_path) - 1):
                cand = best_path[:i] + best_path[i : j + 1][::-1] + best_path[j + 1 :]
                if is_valid_path(
                    cand, matrix, max_distance, start_node, return_to_start, max_node_visits
                ):
                    cand_key = score_route(cand, matrix, start_node, history)[0]
                    if cand_key > best_key:
                        best_path = cand
                        best_key = cand_key
                        improved = True
                        break
            if improved:
                break

    return best_path


def find_ranked_trails_grasp(
    num_nodes,
    matrix,
    max_distance,
    start_node=0,
    return_to_start=True,
    history=None,
    max_node_visits=2,
    top_k=25,
    dedupe_reverse=True,
    iterations=1500,
    alpha=0.35,
    time_limit=None,
):
    """
    GRASP metaheuristic over trails within budget, ranked by (new nodes, fresh miles, -repeat miles).

    iterations  Number of Construct + Local Search cycles to execute.
    alpha       Greediness factor in [0, 1] (0 = strictly greedy, 1 = purely random).
    time_limit  Stop after this many seconds.
    """
    history = set(history or [])
    home = dijkstra_to(matrix, start_node) if return_to_start else None
    neighbors = [
        [(v, matrix[u][v]) for v in range(num_nodes) if matrix[u][v]]
        for u in range(num_nodes)
    ]

    heap, tie, seen = [], count(), set()
    deadline = time.perf_counter() + time_limit if time_limit else None
    stats = {"iterations": 0, "improvements": 0, "truncated": False}

    def record(p):
        if not is_valid_path(
            p, matrix, max_distance, start_node, return_to_start, max_node_visits
        ):
            return

        if return_to_start and dedupe_reverse:
            rev_p = p[::-1]
            rev_valid = all(
                matrix[u][v] == matrix[v][u] and matrix[u][v] > 0
                for u, v in zip(rev_p, rev_p[1:])
            )
            canon = min(tuple(p), tuple(rev_p)) if rev_valid else tuple(p)
        else:
            canon = tuple(p)

        if canon in seen:
            return
        seen.add(canon)

        key, total, nn, fresh, rep = score_route(p, matrix, start_node, history)
        item = (key, total, next(tie), p, nn, fresh, rep)

        if len(heap) < top_k:
            heapq.heappush(heap, item)
        elif item[:2] > heap[0][:2]:
            heapq.heapreplace(heap, item)

    for it in range(iterations):
        if deadline is not None and it % 64 == 0 and time.perf_counter() > deadline:
            stats["truncated"] = True
            break

        stats["iterations"] += 1

        # Phase 1: Randomized Greedy Construction
        raw_path = grasp_construct(
            num_nodes,
            matrix,
            max_distance,
            start_node,
            return_to_start,
            history,
            max_node_visits,
            neighbors,
            home,
            alpha,
        )

        # Phase 2: Local Search Improvement
        improved_path = grasp_local_search(
            raw_path,
            num_nodes,
            matrix,
            max_distance,
            start_node,
            return_to_start,
            history,
            max_node_visits,
            neighbors,
        )

        if improved_path != raw_path:
            stats["improvements"] += 1

        record(improved_path)

    return sorted(heap, reverse=True), stats


def show(title, results, id_to_name, stats=None, limit=10):
    print(f"\n--- {title} ---")
    if not results:
        print("No trails found within budget.")
    for key, total, _, path, nn, fresh, rep in results[:limit]:
        names = " -> ".join(id_to_name[n] for n in path)
        print(
            f"[{total:>5.1f} mi | new nodes {nn} | fresh {fresh:>5.1f} | repeat {rep:>5.1f}] \n{names}\n"
        )
    if stats:
        note = "  ** search hit time cap; results may be incomplete **" if stats["truncated"] else ""
        print(
            f"(GRASP: {stats['iterations']:,} iterations, {stats['improvements']:,} local-search improvements){note}"
        )


# ----------------------------------------------------------------------
# Command-line entry point
# ----------------------------------------------------------------------
def user_prompting(data):
    valid_trailheads = [k for k, v in data.items() if v.get("is_allowed_start")]

    if not valid_trailheads:
        raise SystemExit("No valid starting trailheads found in trail data.")

    print("\nAvailable Starting Trailheads:")
    for idx, trail in enumerate(valid_trailheads, 1):
        print(f" {idx}. {trail}")

    lower_input = {t.lower(): t for t in valid_trailheads}

    start = None
    while start is None:
        choice = input("\nWhere would you like to start your hike today? (name or number): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(valid_trailheads):
            start = valid_trailheads[int(choice) - 1]
        elif choice.lower() in lower_input:
            start = lower_input[choice.lower()]
        else:
            print(f"You cannot start here. Please try another trailhead or a number (1 - {len(valid_trailheads)})")

    distance = None
    while distance is None:
        dist_input = input("What is the maximum distance (in miles) you would like to hike today? ").strip()
        try:
            val = float(dist_input)
            if val > 0:
                distance = val
            else:
                print("Please enter a distance greater than 0.")
        except ValueError:
            print("Invalid number. Please enter a numeric value.")

    return start, distance


def parse_args():
    ap = argparse.ArgumentParser(description="Rank trail routes within a mileage budget using GRASP.")
    ap.add_argument("--origin", default=None, help="Start node (must be is_allowed_start).")
    ap.add_argument("--budget", type=float, default=None, help="Max miles for a route.")
    ap.add_argument("--visited", nargs="*", default=[], help="Nodes already visited before.")
    ap.add_argument("--top", type=int, default=3, help="Routes to display per report.")
    ap.add_argument("--max-visits", type=int, default=2, help="Max visits per node.")
    ap.add_argument("--iterations", type=int, default=1500, help="Number of GRASP iterations.")
    ap.add_argument("--alpha", type=float, default=0.35, help="GRASP RCL greediness (0=greedy, 1=random).")
    ap.add_argument("--seed", type=int, default=None, help="Random seed for reproducible results.")
    ap.add_argument("--time-limit", type=float, default=10.0, help="Safety cap in seconds (0 = no cap).")
    ap.add_argument("--skip-validation", action="store_true", help="Hide data warnings.")
    return ap.parse_args()


def main():
    args = parse_args()
    if args.seed is not None:
        random.seed(args.seed)

    n, matrix, name_to_id, id_to_name = build_matrix_from_dict(trail_data)

    if not args.skip_validation:
        for w in validate_graph(trail_data):
            print(f"[data warning] {w}")

    if args.origin is None or args.budget is None:
        prompted_origin, prompted_budget = user_prompting(trail_data)
        origin = args.origin or prompted_origin
        budget = args.budget if args.budget is not None else prompted_budget
    else:
        origin = args.origin
        budget = args.budget

    if origin not in name_to_id:
        raise SystemExit(f"Origin '{origin}' not found in trail data.")
    if not trail_data[origin].get("is_allowed_start"):
        valid = [k for k, v in trail_data.items() if v.get("is_allowed_start")]
        raise SystemExit(f"'{origin}' is not a valid start. Valid starts: {', '.join(valid)}")

    unknown = [v for v in args.visited if v not in name_to_id]
    if unknown:
        print(f"[warning] ignoring unknown visited nodes: {', '.join(unknown)}")
    been_there = {name_to_id[v] for v in args.visited if v in name_to_id}
    start = name_to_id[origin]

    common = dict(
        max_node_visits=args.max_visits,
        iterations=args.iterations,
        alpha=args.alpha,
        time_limit=args.time_limit or None,
        history=been_there,
    )

    print("\n" + "=" * 60)
    print(f"TRAIL MENU - GRASP (budget {budget:g} mi, origin {origin})")
    print("=" * 60)
    t0 = time.perf_counter()

    # 1. Print top 3 loop trails
    loops, st = find_ranked_trails_grasp(n, matrix, budget, start, True, **common)
    show("Top 3 Loop Trails", loops, id_to_name, st, args.top)

    # 2. Print top 3 point-to-point trails
    p2p, st = find_ranked_trails_grasp(n, matrix, budget, start, False, **common)
    show("Top 3 Point-to-Point Trails", p2p, id_to_name, st, args.top)

    print(f"\nTotal search time: {time.perf_counter() - t0:.4f} seconds")


if __name__ == "__main__":
    main()
