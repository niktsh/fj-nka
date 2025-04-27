from anytree import Node, RenderTree
from parser import (
    RegularNode, AlternativeNode, SequenceNode, ElementNode,
    BracedGroupNode, BracketGroupNode, ParenGroupNode,
    SymbolNode, EpsilonNode
)

class SyntaxNode(Node):
    def __init__(self, name, parent=None, token=None):
        super().__init__(name, parent)
        self.token = token

    def __str__(self):
        if self.token:
            return f"<{self.name},{self.token}>"
        return self.name

def build_ast(parse_tree, parent=None):
    if isinstance(parse_tree, RegularNode):
        node = SyntaxNode('regular', parent)
        build_ast(parse_tree.body, node)
        return node

    elif isinstance(parse_tree, AlternativeNode):
        node = SyntaxNode('alternative', parent)
        build_ast(parse_tree.left, node)
        SyntaxNode('PIPE', node, '|')
        build_ast(parse_tree.right, node)
        return node

    elif isinstance(parse_tree, SequenceNode):
        node = SyntaxNode('sequence', parent)
        for elem in parse_tree.elements:
            build_ast(elem, node)
        return node

    elif isinstance(parse_tree, ElementNode):
        node = SyntaxNode('element', parent)
        build_ast(parse_tree.content, node)
        return node

    elif isinstance(parse_tree, BracedGroupNode):
        SyntaxNode('LCBRA', parent, '{')
        build_ast(parse_tree.content, parent)
        SyntaxNode('RCBRA', parent, '}')

    elif isinstance(parse_tree, BracketGroupNode):
        SyntaxNode('LBRACK', parent, '[')
        build_ast(parse_tree.content, parent)
        SyntaxNode('RBRACK', parent, ']')

    elif isinstance(parse_tree, ParenGroupNode):
        SyntaxNode('LPAREN', parent, '(')
        build_ast(parse_tree.content, parent)
        SyntaxNode('RPAREN', parent, ')')

    elif isinstance(parse_tree, SymbolNode):
        SyntaxNode('SYMBOL', parent, parse_tree.value)

    elif isinstance(parse_tree, EpsilonNode):
        SyntaxNode('EPSILON', parent)

def print_ast(root):
    ast_root = build_ast(root)
    for pre, _, node in RenderTree(ast_root):
        if node.token:
            print(f"{pre}<{node.name},{node.token}>")
        else:
            print(f"{pre}{node.name}")
