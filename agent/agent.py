#!/usr/bin/env python3
"""
Daily Reflection Tree Agent
----------------------------
A deterministic CLI agent that walks an employee through
the Daily Reflection Tree JSON. No LLM at runtime.
All branching is done via simple lookups.

Usage:
    python agent.py
    python agent.py --tree path/to/reflection-tree.json
    python agent.py --transcript  (saves transcript to file)
"""

import json
import os
import sys
import argparse
import textwrap
from datetime import datetime


# ── Terminal colors ──────────────────────────────────────────────────────────

class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    BLUE    = "\033[94m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    MAGENTA = "\033[95m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"

def bold(s):    return f"{C.BOLD}{s}{C.RESET}"
def dim(s):     return f"{C.DIM}{C.GRAY}{s}{C.RESET}"
def blue(s):    return f"{C.BLUE}{s}{C.RESET}"
def green(s):   return f"{C.GREEN}{s}{C.RESET}"
def yellow(s):  return f"{C.YELLOW}{s}{C.RESET}"
def cyan(s):    return f"{C.CYAN}{s}{C.RESET}"
def magenta(s): return f"{C.MAGENTA}{s}{C.RESET}"


# ── Helpers ──────────────────────────────────────────────────────────────────

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def wrap(text, width=70, indent=0):
    prefix = " " * indent
    lines = []
    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            lines.append("")
        else:
            wrapped = textwrap.fill(paragraph, width=width,
                                    initial_indent=prefix,
                                    subsequent_indent=prefix)
            lines.append(wrapped)
    return "\n".join(lines)

def print_divider(char="─", width=70, color=C.GRAY):
    print(f"{color}{char * width}{C.RESET}")

def print_header():
    clear()
    print()
    print_divider("═", color=C.BLUE)
    print(f"  {bold(blue('🌙  Daily Reflection Tree'))}")
    print(f"  {dim('A guided end-of-day reflection')}")
    print_divider("═", color=C.BLUE)
    print()

def press_enter(label="Continue"):
    print()
    input(dim(f"  [ {label} → press Enter ]"))
    print()

def render_markdown_bold(text):
    """Very basic **bold** renderer for terminal output."""
    import re
    result = re.sub(r'\*\*(.+?)\*\*', lambda m: bold(m.group(1)), text, flags=re.DOTALL)
    return result


# ── Tree loader ───────────────────────────────────────────────────────────────

def load_tree(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    nodes = {node["id"]: node for node in data["nodes"]}
    return nodes, data.get("meta", {})


# ── State ─────────────────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers = {}          # node_id -> chosen option text
        self.signals = {           # axis tallies
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"other": 0, "mid": 0, "self": 0},
        }
        self.path = []             # ordered list of node ids visited
        self.transcript = []       # list of dicts for transcript export

    def record_answer(self, node_id, answer):
        self.answers[node_id] = answer

    def record_signal(self, signal_str):
        if not signal_str:
            return
        parts = signal_str.split(":")
        if len(parts) == 2:
            axis, pole = parts
            if axis in self.signals and pole in self.signals[axis]:
                self.signals[axis][pole] += 1

    def dominant(self, axis):
        counts = self.signals.get(axis, {})
        if not counts:
            return "balanced"
        return max(counts, key=counts.get)

    def interpolate(self, text):
        """Replace {NODE_ID.answer} placeholders with actual answers."""
        import re
        def replacer(m):
            node_id = m.group(1)
            field   = m.group(2)
            if field == "answer":
                return self.answers.get(node_id, "…")
            return m.group(0)
        return re.sub(r'\{(\w+)\.(\w+)\}', replacer, text)

    def build_summary_text(self, node, nodes):
        templates = node.get("summary_templates", {})
        axis1_dom = self.dominant("axis1")
        axis2_dom = self.dominant("axis2")
        axis3_dom = self.dominant("axis3")

        axis1_sum = templates.get("axis1", {}).get(axis1_dom, "")
        axis2_sum = templates.get("axis2", {}).get(axis2_dom, "")
        axis3_sum = templates.get("axis3", {}).get(axis3_dom, "")

        # Pick closing reflection
        key = f"{axis1_dom}_{axis2_dom}_{axis3_dom}"
        closing_map = templates.get("closing", {})
        closing = closing_map.get(key, closing_map.get("default", ""))

        text = node["text"]
        text = text.replace("{axis1.dominant}", axis1_dom)
        text = text.replace("{axis2.dominant}", axis2_dom)
        text = text.replace("{axis3.dominant}", axis3_dom)
        text = text.replace("{axis1.summary}", axis1_sum)
        text = text.replace("{axis2.summary}", axis2_sum)
        text = text.replace("{axis3.summary}", axis3_sum)
        text = text.replace("{closing_reflection}", closing)
        text = self.interpolate(text)
        return text


# ── Decision router ────────────────────────────────────────────────────────────

def resolve_decision(node, state):
    """
    Parse the options field of a decision node and return the target node_id.

    Format:  answer=OptionText:TARGET_ID;answer=OptionText2:TARGET_ID2
    The last matched rule wins (first also works — just one should match).
    """
    rules_str = node.get("options", "")
    if not rules_str:
        return node.get("target")

    # Find the most recent question answer in the parent lineage
    # We look for the answer to the node's parentId
    parent_answer = state.answers.get(node.get("parentId"), "")

    rules = rules_str.split(";")
    for rule in rules:
        rule = rule.strip()
        if not rule:
            continue
        lhs, _, target = rule.partition(":")
        # lhs looks like: answer=Option1|Option2
        if lhs.startswith("answer="):
            options_part = lhs[len("answer="):]
            allowed = [o.strip() for o in options_part.split("|")]
            if parent_answer in allowed:
                return target.strip()

    # fallback: return explicit target if set
    return node.get("target")


# ── Node renderers ─────────────────────────────────────────────────────────────

def render_start(node, state, transcript_lines):
    print_header()
    text = state.interpolate(node["text"])
    print(cyan(wrap(text, indent=2)))
    print()
    transcript_lines.append({"type": "start", "text": text})
    press_enter("Begin")


def render_question(node, state, transcript_lines):
    print_header()
    text = state.interpolate(node["text"])
    print(bold(wrap(text, indent=2)))
    print()

    options = node.get("options", [])
    for i, opt in enumerate(options, 1):
        print(f"  {cyan(bold(str(i)))}  {opt}")
    print()

    # Get valid input
    while True:
        try:
            raw = input(dim("  Your choice (number): ")).strip()
            idx = int(raw) - 1
            if 0 <= idx < len(options):
                chosen = options[idx]
                break
            print(yellow("  Please enter a number from the list."))
        except (ValueError, EOFError):
            print(yellow("  Please enter a number from the list."))

    state.record_answer(node["id"], chosen)
    if node.get("signal"):
        state.record_signal(node["signal"])

    transcript_lines.append({
        "type": "question",
        "text": text,
        "options": options,
        "chosen": chosen
    })

    print()
    print(dim(f"  ✓  \"{chosen}\""))
    press_enter()


def render_reflection(node, state, transcript_lines):
    print_header()
    text = state.interpolate(node["text"])
    if node.get("signal"):
        state.record_signal(node["signal"])

    print_divider("·")
    print()
    rendered = render_markdown_bold(wrap(text, indent=2))
    print(green(rendered))
    print()
    print_divider("·")

    transcript_lines.append({"type": "reflection", "text": text})
    press_enter()


def render_bridge(node, state, transcript_lines):
    print_header()
    text = state.interpolate(node["text"])
    print()
    print(magenta(wrap(text, indent=4)))
    print()

    transcript_lines.append({"type": "bridge", "text": text})
    press_enter()


def render_summary(node, state, transcript_lines):
    print_header()
    text = state.build_summary_text(node, {})

    print(bold(yellow("  📋  Your Reflection Summary")))
    print()
    print_divider()
    print()

    rendered = render_markdown_bold(wrap(text, indent=2))
    print(rendered)
    print()
    print_divider()

    transcript_lines.append({"type": "summary", "text": text})
    press_enter("Read summary")


def render_end(node, state, transcript_lines):
    print_header()
    text = state.interpolate(node["text"])
    print()
    print(bold(cyan(wrap(text, indent=4))))
    print()
    print_divider("═", color=C.BLUE)
    print()

    transcript_lines.append({"type": "end", "text": text})


# ── Main walker ────────────────────────────────────────────────────────────────

def walk(nodes, start_id="START", save_transcript=False):
    state = SessionState()
    transcript_lines = []

    current_id = start_id

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(f"\n[Error] Node '{current_id}' not found in tree. Stopping.")
            break

        state.path.append(current_id)
        ntype = node.get("type", "")

        if ntype == "start":
            render_start(node, state, transcript_lines)
            current_id = node.get("target") or find_child(nodes, current_id)

        elif ntype == "question":
            render_question(node, state, transcript_lines)
            current_id = node.get("target") or find_child(nodes, current_id)

        elif ntype == "decision":
            next_id = resolve_decision(node, state)
            current_id = next_id

        elif ntype == "reflection":
            render_reflection(node, state, transcript_lines)
            # reflection's target is the bridge or next node
            current_id = node.get("target") or find_child(nodes, current_id)

        elif ntype == "bridge":
            render_bridge(node, state, transcript_lines)
            current_id = node.get("target") or find_child(nodes, current_id)

        elif ntype == "summary":
            render_summary(node, state, transcript_lines)
            current_id = node.get("target") or find_child(nodes, current_id)

        elif ntype == "end":
            render_end(node, state, transcript_lines)
            current_id = None

        else:
            # Unknown node type — skip
            current_id = node.get("target") or find_child(nodes, current_id)

    if save_transcript:
        export_transcript(transcript_lines, state)

    return state, transcript_lines


def find_child(nodes, parent_id):
    """Find the first child of a node by parentId."""
    for nid, node in nodes.items():
        if node.get("parentId") == parent_id:
            return nid
    return None


# ── Transcript exporter ────────────────────────────────────────────────────────

def export_transcript(transcript_lines, state):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename  = f"transcript_{timestamp}.md"

    lines = [
        f"# Daily Reflection Transcript",
        f"**Date:** {datetime.now().strftime('%B %d, %Y — %H:%M')}",
        "",
        "---",
        "",
    ]

    for entry in transcript_lines:
        t = entry["type"]
        if t == "start":
            lines += ["## Session Start", "", entry["text"], ""]
        elif t == "question":
            lines += [
                f"**Q:** {entry['text']}",
                "",
                *[f"- {'✓ ' if opt == entry['chosen'] else '  '}{opt}" for opt in entry["options"]],
                "",
                f"**Answer:** _{entry['chosen']}_",
                "",
                "---",
                "",
            ]
        elif t == "reflection":
            lines += ["### 💬 Reflection", "", entry["text"], "", "---", ""]
        elif t == "bridge":
            lines += ["", f"*{entry['text']}*", ""]
        elif t == "summary":
            lines += ["## Session Summary", "", entry["text"], ""]
        elif t == "end":
            lines += ["", "---", "", entry["text"], ""]

    lines += [
        "",
        "---",
        "",
        "## Axis Signals",
        "",
        f"| Axis | Signal | Count |",
        f"|------|--------|-------|",
    ]
    for axis, poles in state.signals.items():
        for pole, count in poles.items():
            lines.append(f"| {axis} | {pole} | {count} |")

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\n  {dim(f'Transcript saved → {filename}')}\n")


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Daily Reflection Tree — Deterministic CLI Agent"
    )
    # Try the original structure first, then fallback to current directory
    default_tree = os.path.join(os.path.dirname(__file__), "..", "tree", "reflection-tree.json")
    if not os.path.exists(default_tree):
        default_tree = os.path.join(os.path.dirname(__file__), "reflection-tree.json")

    parser.add_argument(
        "--tree",
        default=default_tree,
        help="Path to reflection-tree.json"
    )
    parser.add_argument(
        "--transcript",
        action="store_true",
        help="Save a Markdown transcript after the session"
    )
    args = parser.parse_args()

    tree_path = os.path.abspath(args.tree)
    if not os.path.exists(tree_path):
        print(f"[Error] Tree file not found: {tree_path}")
        sys.exit(1)

    nodes, meta = load_tree(tree_path)
    walk(nodes, start_id="START", save_transcript=args.transcript)


if __name__ == "__main__":
    main()
