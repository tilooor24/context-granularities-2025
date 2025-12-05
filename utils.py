from typing import List, Dict, Set, Optional, cast
from tree_sitter import Node
from program_slicing.graph.statement import Statement, StatementType


def find_stmt_at_line_number(
        stmts: List[Statement],
        line_number: int
) -> Optional[Node]:
    min_start_point_col = float("inf")
    captured_stmt = None
    for stmt in stmts:
        if stmt.start_point[0] == line_number:
            if stmt.start_point[1] < min_start_point_col and stmt.statement_type != StatementType.UNKNOWN:
                min_start_point_col = stmt.start_point[1]
                captured_stmt = stmt
    return captured_stmt


def preorder_traversal(
    stmt: Statement,
    visited: Set[Statement],
    predecessors: Dict[Statement, List[Statement]],
    source_lines: List[str]
) -> None:
    if stmt in visited:
        return visited

    visited.add(stmt)

    preds = predecessors.get(stmt)
    if preds:
        for pred in preds:
            preorder_traversal(pred, visited, predecessors, source_lines)

    return visited
