class NKA:
    def __init__(self):
        self.states = set()
        self.start_state = None
        self.final_states = set()
        self.transitions = {}  # {state: {symbol: set(next_states)}}
        self._state_counter = 0

    def new_state(self):
        s = self._state_counter
        self._state_counter += 1
        self.states.add(s)
        return s

    def add_transition(self, src, symbol, dst):
        if isinstance(src, set):
            for s in src:
                self.add_transition(s, symbol, dst)
            return

        if isinstance(dst, set):
            for d in dst:
                self.add_transition(src, symbol, d)
            return

        if src not in self.transitions:
            self.transitions[src] = {}

        if symbol not in self.transitions[src]:
            self.transitions[src][symbol] = set()

        if symbol is None and src == dst:
            return

        self.transitions[src][symbol].add(dst)

def build_nka(parse_tree):
    nka = NKA()
    start, ends = build_from_node(nka, parse_tree)
    nka.start_state = start

    if isinstance(ends, set):
        nka.final_states.update(ends)
    else:
        nka.final_states.add(ends)

    return nka

def build_from_node(nka, node):
    from parser import (
        RegularNode, AlternativeNode, SequenceNode, ElementNode,
        SymbolNode, EpsilonNode, BracedGroupNode, BracketGroupNode, ParenGroupNode
    )

    if isinstance(node, RegularNode):
        return build_from_node(nka, node.body)

    elif isinstance(node, SequenceNode):
        elements = node.elements
        start = nka.new_state()
        current_end = start

        for elem in elements:
            next_start, next_end = build_from_node(nka, elem)
            
            nka.add_transition(current_end, None, next_start)
            
            current_end = next_end

        return start, current_end
    
    elif isinstance(node, AlternativeNode):
        start = nka.new_state()

        left_start, left_end = build_from_node(nka, node.left)
        right_start, right_end = build_from_node(nka, node.right)

        nka.add_transition(start, None, left_start)
        nka.add_transition(start, None, right_start)

        ends = set()

        if isinstance(left_end, set):
            ends.update(left_end)
        else:
            ends.add(left_end)

        if isinstance(right_end, set):
            ends.update(right_end)
        else:
            ends.add(right_end)

        return start, ends

    elif isinstance(node, BracketGroupNode):

        inner_start, inner_end = build_from_node(nka, node.content)
        start = inner_start
        nka.add_transition(start, None, inner_start)
        nka.add_transition(start, None, inner_end)

        return start, inner_end

    elif isinstance(node, BracedGroupNode):
        
        inner_start, inner_end = build_from_node(nka, node.content)
        start = inner_start
        nka.add_transition(inner_end, None, inner_start)
        nka.add_transition(start, None, inner_start)

        return start, inner_end
    
    elif isinstance(node, ParenGroupNode):
        return build_from_node(nka, node.content)

    elif isinstance(node, ElementNode):
        return build_from_node(nka, node.content)
    
    elif isinstance(node, SymbolNode):
        start = nka.new_state()
        end = nka.new_state()
        nka.add_transition(start, node.value, end)
        return start, end

    elif isinstance(node, EpsilonNode):
        start = nka.new_state()
        return start, start

    else:
        raise Exception(f"Unknown node type: {node}")

def generate_nka_file(nka, start_state, final_states):
    nka_code = []
    nka_code.append("def is_accepted(word):")
    nka_code.append(f"    start_state = {start_state}")
    nka_code.append(f"    final_states = {final_states}")
    
    nka_code.append("""
    from nka_generator import NKA
    
    nka = NKA()
    """)

    for state, symbols in nka.transitions.items():
        for symbol, next_states in symbols.items():
            for next_state in next_states:
                nka_code.append(f"    nka.add_transition({state}, {repr(symbol)}, {next_state})")

    nka_code.append("""
    current_states = set([start_state])

    def process_epsilon_transitions(states):
        next_states = set(states)
        changed = True
        while changed:
            changed = False
            for state in list(next_states):
                if state in nka.transitions and None in nka.transitions[state]:
                    for next_state in nka.transitions[state][None]:
                        if next_state not in next_states:
                            next_states.add(next_state)
                            changed = True
        return next_states

    current_states = process_epsilon_transitions(current_states)

    for char in word:
        next_states = set()
        for state in current_states:
            if state in nka.transitions:
                if char in nka.transitions[state]:
                    next_states.update(nka.transitions[state][char])

        current_states = process_epsilon_transitions(next_states)

    current_states = process_epsilon_transitions(current_states)

    return any(state in final_states for state in current_states)
    """)

    return "\n".join(nka_code)
