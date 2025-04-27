from lexer import Lexer
from parser import Parser
from syntax_tree import print_ast
from nka_generator import build_nka, generate_nka_file

def main():
    expr = input("Enter regular expression: ")
    lexer = Lexer(expr)
    parser = Parser(lexer)
    parse_tree = parser.parse()

    print("\nDerivation tree:")
    print_ast(parse_tree)

    
    nka = build_nka(parse_tree)
    start_state = nka.start_state
    final_states = nka.final_states

    with open("nka.py", "w", encoding="utf-8") as f:
        nka_file_content = generate_nka_file(nka, start_state, final_states)
        
        for line in nka_file_content:
            f.write(line)

        f.write("""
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
""")
    
    print("\nFile nka.py was generated!")

if __name__ == "__main__":
    main()
