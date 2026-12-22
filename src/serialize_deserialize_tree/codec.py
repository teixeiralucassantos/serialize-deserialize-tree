"""Serializing a binary tree to a string and reconstructing it
exactly, built from scratch via pre-order traversal with explicit
null markers: writing a sentinel for every missing child (not just
omitting it) is what makes the string unambiguous to parse back,
since the reader otherwise has no way to know where one subtree
ends and the next sibling begins."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["TreeNode", "serialize", "deserialize"]

_NULL_MARKER = "#"
_SEPARATOR = ","


@dataclass
class TreeNode:
    value: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TreeNode):
            return NotImplemented
        return (
            self.value == other.value
            and self.left == other.left
            and self.right == other.right
        )


def serialize(root: TreeNode | None) -> str:
    """Returns a string encoding of `root`'s tree via pre-order
    traversal (node, then left subtree, then right subtree), with
    an explicit `#` marker written for every missing child.

    Writing `#` for a missing child - rather than simply not
    writing anything - is what lets `deserialize` know, at every
    point while reading the string back, exactly where each
    subtree ends: a pre-order sequence with no null markers is
    genuinely ambiguous (many different tree shapes could produce
    the same sequence of present values), while one with them is
    not.
    """
    tokens: list[str] = []

    def visit(node: TreeNode | None) -> None:
        if node is None:
            tokens.append(_NULL_MARKER)
            return
        tokens.append(str(node.value))
        visit(node.left)
        visit(node.right)

    visit(root)
    return _SEPARATOR.join(tokens)


def deserialize(data: str) -> TreeNode | None:
    """Reconstructs the tree encoded by `serialize` back into
    `TreeNode` objects.

    Consuming tokens from an iterator (rather than indexing into a
    list) is what makes the recursive reconstruction symmetric
    with the recursive construction in `serialize`: each recursive
    call consumes exactly the tokens belonging to its own subtree
    and leaves the iterator positioned exactly where the next
    sibling's tokens begin, with no index bookkeeping needed at any
    call site.
    """
    tokens = iter(data.split(_SEPARATOR))

    def build() -> TreeNode | None:
        token = next(tokens)
        if token == _NULL_MARKER:
            return None
        node = TreeNode(int(token))
        node.left = build()
        node.right = build()
        return node

    return build()
