import ast, sys, traceback
from chemlean.exactness import FUNCTIONS, without_floats
path = sys.argv[1]
src = open(path).read()
tree = ast.parse(src, path)
ns = {"__name__":"__main__","__file__":path, **FUNCTIONS}
for statement in tree.body:
    try:
        st = without_floats(statement)
        code = compile(ast.Module([st], type_ignores=[]), path, "exec")
        exec(code, ns)
    except Exception:
        print("FAILED statement starting at line", statement.lineno)
        traceback.print_exc()
        break
