from program_slicing.graph.parse import Lang
from program_slicing.graph.parse import control_dependence_graph
from program_slicing.graph.parse import control_flow_graph
from program_slicing.graph.manager import ProgramGraphsManager
from program_slicing.decomposition.program_slice import ProgramSlice

from utils import (
    find_stmt_at_line_number,
    preorder_traversal
)


def extract_backward_slice(source_code: str,
                           line_no: int,
                           ellipses: bool,
                           lang: Lang = Lang.JAVA) -> str:
    source_lines = source_code.splitlines()

    manager_by_source = ProgramGraphsManager(source_code, lang)
    manager_pdg = manager_by_source.program_dependence_graph
    target_stmt = find_stmt_at_line_number(list(manager_pdg.nodes), line_number=line_no)
    preds = dict(manager_pdg.pred)

    if target_stmt and target_stmt in preds:
        target_preds = preorder_traversal(target_stmt, set(), preds, source_lines)
        slice_nodes = set(target_preds) | {target_stmt}
        slice = ProgramSlice(source_lines=source_lines,
                             context=manager_by_source).from_statements(slice_nodes)
        return slice

    return None


def extract_forward_slice(source_code: str,
                          line_no: int,
                          ellipses: bool,
                          lang: Lang = Lang.JAVA) -> str:
    source_lines = source_code.splitlines()

    manager_by_source = ProgramGraphsManager(source_code, lang)
    manager_pdg = manager_by_source.program_dependence_graph
    target_stmt = find_stmt_at_line_number(list(manager_pdg.nodes), line_number=line_no)
    succs = dict(manager_pdg.succ)

    if target_stmt and target_stmt in succs:
        target_succs = preorder_traversal(target_stmt, set(), succs, source_lines)
        slice_nodes = set(target_succs) | {target_stmt}
        slice = ProgramSlice(source_lines=source_lines,
                             context=manager_by_source).from_statements(slice_nodes)
        return slice

    return None


source_code = """
x = 0
y = 10

if y > 5:
    x = y + 1
else:
    x = y - 1

print(x)

"""

slice = extract_backward_slice(source_code, 7, False, Lang.PYTHON)
print(f"Backward slice: {slice}\n\n")
slice = extract_forward_slice(source_code, 5, False, Lang.PYTHON)
print(f"Forward slice: {slice}\n\n")

source_code = """
public class Test {
    public static void main(String[] args) {
        int x = 0;
        int y = 10;

        if (y > 5) {
            x = y + 1;
        } else {
            x = y - 1;
        }

        System.out.println(x);
    }
}
"""

slice = extract_backward_slice(source_code, 6, False, Lang.JAVA)
print(f"Backward slice: {slice}\n\n")

slice = extract_forward_slice(source_code, 6, False, Lang.JAVA)
print(f"Forward slice: {slice}\n\n")

manager_by_cdg = ProgramGraphsManager.from_control_dependence_graph(control_dependence_graph(source_code, Lang.JAVA))

manager_by_cfg = ProgramGraphsManager.from_control_flow_graph(control_flow_graph(source_code, Lang.JAVA))
