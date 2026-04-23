import sys
import agent

# Mock answers
p1_answers = {
    'A1_OPEN':       'Stormy — it was genuinely hard',
    'A1_Q1_LOW':     'I waited for someone to step in and help',
    'A1_Q2_EXTERNAL':'Not really — I mostly just reacted to what came at me',
    'A2_OPEN':       'Whether I got credit for what I contributed',
    'A2_Q1_ENTITLE': 'I was a bit too focused on my own situation to notice',
    'A2_Q2_ENTITLE': 'More recognition for what I\'ve already given',
    'A3_OPEN':       'Mostly mine — it was my problem and my stress',
    'A3_Q1_SELF':    'I\'m not sure — I wasn\'t really scanning for that today',
    'A3_Q2_SELF':    'I don\'t think my daily work connects to anyone beyond my immediate circle',
}

p2_answers = {
    'A1_OPEN':       'Sunny — things went mostly my way',
    'A1_Q1_HIGH':    'I had prepared for it, so I was ready',
    'A1_Q2_INTERNAL':'I made a call anyway, even without full information',
    'A2_OPEN':       'Whether the other person got what they needed',
    'A2_Q1_CONTRIB': 'Into work that someone else needed done, not just my own tasks',
    'A2_Q2_CONTRIB': 'I care about the people I work with',
    'A3_OPEN':       'The person at the end of the line — the customer, the student, the user',
    'A3_Q1_OTHER':   'Yes — I gave up something measurable for someone else',
    'A3_Q2_OTHER':   'More meaningful — there was a different kind of energy in it',
}

def simulate(persona_name, answers):
    print(f"\n--- Simulating {persona_name} ---")
    nodes, meta = agent.load_tree("reflection-tree.json")
    
    # We will hook into the agent's state or render_question to provide answers automatically
    # Or just patch builtins.input
    import builtins
    
    current_node_id_for_input = [None] # to track which node is requesting input
    
    # Let's monkeypatch input to just use the answer map
    original_input = builtins.input
    
    # Actually, the agent prints a lot to stdout. We'll capture it or just let it print
    # Wait, the prompt says "Print every node visited in order".
    # And "Print final axis signals and dominant values"
    
    def walk_mock(nodes, start_id="START", save_transcript=False):
        state = agent.SessionState()
        transcript_lines = []
        current_id = start_id
    
        while current_id:
            node = nodes.get(current_id)
            if not node:
                print(f"[Error] Node {current_id} not found.")
                break
            
            print(f"Visited: {current_id} ({node.get('type')})")
            state.path.append(current_id)
            ntype = node.get("type", "")
    
            if ntype == "start":
                current_id = node.get("target") or agent.find_child(nodes, current_id)
            elif ntype == "question":
                # provide answer
                chosen = answers.get(current_id)
                if not chosen:
                    print(f"NO ANSWER FOR {current_id}")
                    break
                state.record_answer(node["id"], chosen)
                if node.get("signal"):
                    state.record_signal(node["signal"])
                current_id = agent.find_child(nodes, current_id)
            elif ntype == "decision":
                next_id = agent.resolve_decision(node, state)
                current_id = next_id
            elif ntype == "reflection":
                if node.get("signal"):
                    state.record_signal(node["signal"])
                current_id = node.get("target") or agent.find_child(nodes, current_id)
            elif ntype == "bridge":
                current_id = node.get("target") or agent.find_child(nodes, current_id)
            elif ntype == "summary":
                # make sure build_summary_text works
                text = state.build_summary_text(node, nodes)
                current_id = node.get("target") or agent.find_child(nodes, current_id)
            elif ntype == "end":
                current_id = None
            else:
                current_id = node.get("target") or agent.find_child(nodes, current_id)
        
        return state
    
    state = walk_mock(nodes)
    print("Final Path:")
    print(" -> ".join(state.path))
    print("Final Signals:")
    print(state.signals)
    print("Dominant Poles:")
    print(f"Axis 1: {state.dominant('axis1')}")
    print(f"Axis 2: {state.dominant('axis2')}")
    print(f"Axis 3: {state.dominant('axis3')}")
    if state.path[-1] != "END":
        print("FAILED TO REACH END")
    else:
        print("REACHED END SUCCESSFULLY")

simulate("Persona 1 (Rohan)", p1_answers)
simulate("Persona 2 (Priya)", p2_answers)
