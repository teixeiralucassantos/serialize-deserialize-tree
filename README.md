# serialize-deserialize-tree

Serializing a binary tree to a string and reconstructing it
exactly, built entirely from scratch via pre-order traversal with
explicit null markers.

## Decisions worth knowing

- **Writing a `#` marker for every missing child, rather than
  simply omitting it, is what makes the string unambiguous to
  parse back** - a pre-order sequence of only the present values
  cannot be uniquely un-flattened into a tree shape (many different
  shapes can produce the same sequence of values with the nulls
  stripped out), while one with explicit null markers can be,
  since the reader always knows exactly where one subtree ends and
  the next sibling begins.
- **`deserialize` consumes tokens from an iterator, not by
  indexing into a list** - each recursive call pulls exactly the
  tokens belonging to its own subtree and leaves the iterator
  positioned exactly where the next sibling's tokens start, with
  no index bookkeeping needed anywhere, mirroring the recursive
  structure of `serialize` itself.
- **`TreeNode` defines its own `__eq__`** (structural equality:
  same value, same left subtree, same right subtree, recursively)
  specifically so tests can assert `deserialize(serialize(tree)) ==
  tree` directly, rather than needing a separate tree-comparison
  helper.

## Usage

```python
from serialize_deserialize_tree import TreeNode, serialize, deserialize

tree = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
encoded = serialize(tree)       # "1,2,#,#,3,4,#,#,5,#,#"
deserialize(encoded) == tree    # True
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a dialogue-tree save-
and-load scenario, the serialization format's explicit null
markers, an empty tree, a single node, a deep left-leaning chain,
negative values, and 100 random trees surviving a full round trip.

- `test_many_random_trees_survive_a_full_round_trip` is the
  strongest available correctness check - confirming the pre-
  order-with-null-markers encoding is genuinely unambiguous across
  every tree shape it's tested on, not just a few hand-picked
  examples.
- The demo's own null-marker count initially had a counting error
  on my part (I expected 4 but the correct count, given three leaf
  nodes each contributing 2 null markers, is 6) - fixed after the
  demo's own assertion caught it.

## Known limitations

- Node values must not contain the separator character (`,`) or
  collide with the null marker (`#`) when converted to a string,
  since the format has no escaping mechanism; this is fine for
  integer values (the only type this implementation supports) but
  would need a different encoding for arbitrary string values.
- This is not space-optimal (a balanced binary tree's null markers
  roughly double the token count); a more compact encoding is
  possible but was not needed for the use case this is meant for.
