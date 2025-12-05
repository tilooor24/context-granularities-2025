from tree_sitter import Tree
from program_slicing.graph.parse import tree_sitter_parsers


def parse(source_code: str) -> Tree:
    return tree_sitter_parsers.python().parse(bytes(source_code, "utf8"))
