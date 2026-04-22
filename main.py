import ast
import astunparse

class AstParser:
    def __init__(self, code):
        self.code = code
        self.tree = ast.parse(self.code)

    def parse(self):
        return self.tree

    def manipulate(self, node):
        if isinstance(node, ast.FunctionDef):
            node.name = 'new_name'
        return node

    def print_tree(self):
        print(ast.dump(self.tree))

    def print_unparsed(self):
        print(astunparse.unparse(self.tree))

class AstManipulator:
    def __init__(self, tree):
        self.tree = tree

    def rename_function(self, old_name, new_name):
        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef) and node.name == old_name:
                node.name = new_name
                return self.tree

    def add_node(self, node):
        self.tree.body.append(node)
        return self.tree

def main():
    parser = AstParser('def hello(): pass')
    tree = parser.parse()
    manipulator = AstManipulator(tree)
    tree = manipulator.rename_function('hello', 'new_hello')
    tree = manipulator.add_node(ast.parse('print("Hello, world!")').body[0])
    parser.print_tree()
    parser.print_unparsed()

if __name__ == '__main__':
    main()