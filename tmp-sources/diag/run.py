import ast, sys, traceback
from chemlean.exactness import FUNCTIONS, _Exact
path = sys.argv[1]
src = open(path).read()
tree = _Exact().visit(ast.parse(src, path))
ast.fix_missing_locations(tree)
ns = {"__name__":"__main__","__file__":path, **FUNCTIONS}
try:
    exec(compile(tree, path, "exec"), ns)
except Exception:
    traceback.print_exc()
