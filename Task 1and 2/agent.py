#!/usr/bin/env python3
"""
Daily Reflection Tree Agent
Loads reflection-tree.json and walks the employee through the session.
No LLM calls at runtime. Fully deterministic.

Usage:
    python agent.py
    python agent.py path/to/reflection-tree.json
"""

import json
import re
import sys
import os


def load_tree(path):
    """Load tree from JSON and index by node ID."""
    with open(path, encoding="utf-8") as f:
        nodes = json.load(f)
    return {n["id"]: n for n in nodes}


def interpolate(text, state):
    """Replace {placeholders} with values from session state."""
    def replace(match):
        key = match.group(1)

        # {NODE_ID.answer}
        if "." in key:
            node_id, field = key.split(".", 1)
            if field == "answer":
                return state["answers"].get(node_id, f"{{{key}}}")

        # {axis1.dominant}, {axis2.dominant}, {axis3.dominant}
        if key == "axis1.dominant":
            a1 = state["signals"].get("axis1", {})
            internal = a1.get("internal", 0)
            external = a1.get("external", 0)
            return "internal" if internal >= external else "external"

        if key == "axis2.dominant":
            a2 = state["signals"].get("axis2", {})
            contrib = a2.get("contribution", 0)
            entitle = a2.get("entitlement", 0)
            return "contribution" if contrib >= entitle else "entitlement"

        if key == "axis3.dominant":
            a3 = state["signals"].get("axis3", {})
            other = a3.get("other", 0)
            self_ = a3.get("self", 0)
            return "wide" if other >= self_ else "narrow"

        return f"{{{key}}}"

    return re.sub(r"\{([^}]+)\}", replace, text)


def apply_signal(signal, state):
    """Tally a signal string like 'axis1:internal' into state."""
    if not signal:
        return
    parts = signal.split(":")
    if len(parts) == 2:
        axis, pole = parts
        if axis not in state["signals"]:
            state["signals"][axis] = {}
        state["signals"][axis][pole] = state["signals"][axis].get(pole, 0) + 1


def get_dominant(state, axis):
    """Return the pole with the highest tally for a given axis."""
    counts = state["signals"].get(axis, {})
    if not counts:
        return None
    return max(counts, key=counts.get)


def resolve_decision(node, state):
    """
    Evaluate routing rules on a decision node and return the target node ID.

    Supported condition formats:
      answer(NODE_ID)=OPT1|OPT2
      signal(axis:pole)>=signal(axis:pole)
      signal(axis:pole)>signal(axis:pole)
      axis1.dominant=VALUE AND axis2.dominant=VALUE
    """
    for route in node["routes"]:
        condition = route["condition"]
        target = route["target"]

        # --- answer-based routing ---
        m = re.match(r"answer\(([^)]+)\)=(.+)", condition)
        if m:
            node_id = m.group(1)
            options = [o.strip() for o in m.group(2).split("|")]
            if state["answers"].get(node_id) in options:
                return target
            continue

        # --- signal-tally routing ---
        m = re.match(
            r"signal\(([^:]+):([^)]+)\)(>=|>)signal\(([^:]+):([^)]+)\)",
            condition,
        )
        if m:
            axis1, pole1, op, axis2, pole2 = m.groups()
            val1 = state["signals"].get(axis1, {}).get(pole1, 0)
            val2 = state["signals"].get(axis2, {}).get(pole2, 0)
            if op == ">=" and val1 >= val2:
                return target
            if op == ">" and val1 > val2:
                return target
            continue

        # --- dominant-pair routing (AND clauses) ---
        if "AND" in condition:
            clauses = condition.split(" AND ")
            all_match = True
            for clause in clauses:
                m = re.match(r"(\w+)\.dominant=(\w+)", clause.strip())
                if m:
                    axis = m.group(1)
                    expected = m.group(2)
                    actual = get_dominant(state, axis)
                    if actual != expected:
                        all_match = False
                        break
                else:
                    all_match = False
                    break
            if all_match:
                return target
            continue

    return None


def pause(label="Press Enter to continue..."):
    """Wait for the employee to press Enter."""
    input(f"\n[{label}]")


def hr():
    print("\n" + "-" * 60)


def run_session(tree_path):
    tree = load_tree(tree_path)
    state = {"answers": {}, "signals": {}}

    current_id = "START"

    while current_id:
        node = tree.get(current_id)
        if not node:
            print(f"\n[ERROR] Node '{current_id}' not found in tree.")
            break

        text = interpolate(node.get("text", ""), state)
        ntype = node["type"]

        # ── START ──────────────────────────────────────────────
        if ntype == "start":
            print("\n" + "=" * 60)
            print("  DAILY REFLECTION")
            print("=" * 60)
            print(f"\n{text}\n")
            pause("Press Enter to begin")
            current_id = node.get("target")

        # ── QUESTION ───────────────────────────────────────────
        elif ntype == "question":
            hr()
            print(f"\n{text}\n")
            options = node.get("options", [])
            for i, opt in enumerate(options, 1):
                print(f"  {i}. {opt}")
            print()

            while True:
                try:
                    raw = input("  Your choice (enter number): ").strip()
                    choice = int(raw)
                    if 1 <= choice <= len(options):
                        break
                    print(f"  Please enter a number between 1 and {len(options)}.")
                except ValueError:
                    print("  Please enter a number.")

            selected = options[choice - 1]
            state["answers"][current_id] = selected
            print(f"\n  → {selected}")

            # Apply option-level signal
            option_signals = node.get("optionSignals", {})
            if selected in option_signals:
                apply_signal(option_signals[selected], state)

            current_id = node.get("target")

        # ── DECISION ───────────────────────────────────────────
        elif ntype == "decision":
            next_id = resolve_decision(node, state)
            if not next_id:
                print(f"\n[ERROR] Decision routing failed at node '{current_id}'.")
                print(f"  State: {json.dumps(state, indent=2)}")
                break
            current_id = next_id

        # ── REFLECTION ─────────────────────────────────────────
        elif ntype == "reflection":
            hr()
            print(f"\n  {text}\n")
            apply_signal(node.get("signal"), state)
            pause("Press Enter to continue")
            current_id = node.get("target")

        # ── BRIDGE ─────────────────────────────────────────────
        elif ntype == "bridge":
            hr()
            print(f"\n  {text}\n")
            apply_signal(node.get("signal"), state)
            current_id = node.get("target")

        # ── SUMMARY ────────────────────────────────────────────
        elif ntype == "summary":
            print("\n" + "=" * 60)
            print("  YOUR REFLECTION FOR TODAY")
            print("=" * 60)
            print(f"\n{text}\n")
            pause("Press Enter to close")
            current_id = node.get("target")

        # ── END ────────────────────────────────────────────────
        elif ntype == "end":
            hr()
            print(f"\n  {text}\n")
            break

        else:
            print(f"\n[ERROR] Unknown node type '{ntype}' at '{current_id}'.")
            break


if __name__ == "__main__":
    default_path = os.path.join(
        os.path.dirname(__file__), "..", "tree", "reflection-tree.json"
    )
    tree_path = sys.argv[1] if len(sys.argv) > 1 else default_path

    if not os.path.exists(tree_path):
        print(f"[ERROR] Tree file not found: {tree_path}")
        print("Usage: python agent.py [path/to/reflection-tree.json]")
        sys.exit(1)

    run_session(tree_path)
