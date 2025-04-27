def is_accepted(word):
    start_state = 0
    final_states = {9, 6}

    from nka_generator import NKA
    
    nka = NKA()
    
    nka.add_transition(3, 'a', 4)
    nka.add_transition(2, None, 3)
    nka.add_transition(5, 'b', 6)
    nka.add_transition(4, None, 5)
    nka.add_transition(8, 'c', 9)
    nka.add_transition(7, None, 8)
    nka.add_transition(1, None, 2)
    nka.add_transition(1, None, 7)
    nka.add_transition(9, None, 1)
    nka.add_transition(6, None, 1)
    nka.add_transition(0, None, 1)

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
    
def main():
    while True:
        word = input("Enter input word: ")
        if word == "quit":
            break
        if is_accepted(word):
            print(f"Word '{word}' is ACCEPTED!")
        else:
            print(f"Word '{word}' is NOT ACCEPTED!")

if __name__ == "__main__":
    main()
