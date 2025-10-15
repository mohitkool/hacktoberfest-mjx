import os
import ast

def find_unused_imports(base_dir='.'):
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                with open(path, encoding='utf-8') as file:
                    try:
                        tree = ast.parse(file.read(), filename=path)
                    except SyntaxError:
                        continue

                imports = {node.names[0].name for node in ast.walk(tree) if isinstance(node, ast.Import)}
                imports |= {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}

                used_names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}

                unused = imports - used_names
                if unused:
                    print(f"⚠️ {path} -> Unused imports: {', '.join(sorted(unused))}")

if __name__ == "__main__":
    find_unused_imports()
