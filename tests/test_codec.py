import random

from serialize_deserialize_tree import TreeNode, deserialize, serialize


def _random_tree(rng, depth, max_depth):
    if depth >= max_depth or rng.random() < 0.3:
        return None
    return TreeNode(
        rng.randint(-50, 50),
        _random_tree(rng, depth + 1, max_depth),
        _random_tree(rng, depth + 1, max_depth),
    )


class TestRoundTrip:
    def test_a_classic_mixed_tree(self):
        tree = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
        assert deserialize(serialize(tree)) == tree

    def test_an_empty_tree(self):
        assert deserialize(serialize(None)) is None

    def test_a_single_node(self):
        tree = TreeNode(7)
        assert deserialize(serialize(tree)) == tree

    def test_a_left_leaning_chain(self):
        tree = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
        assert deserialize(serialize(tree)) == tree

    def test_negative_values(self):
        tree = TreeNode(-1, TreeNode(-2), TreeNode(-3))
        assert deserialize(serialize(tree)) == tree


class TestSerializationFormat:
    def test_null_children_are_explicitly_marked(self):
        """Without an explicit marker for a missing child, the
        serialized string would be ambiguous: different tree
        shapes producing identical present-value sequences could
        not be told apart when reading the string back."""
        assert serialize(TreeNode(1)) == "1,#,#"

    def test_an_empty_tree_serializes_to_just_the_marker(self):
        assert serialize(None) == "#"


class TestRandomStressRoundTrip:
    def test_many_random_trees_survive_a_full_round_trip(self):
        """The core correctness property: serializing an
        arbitrarily-shaped random tree and deserializing the
        result must reproduce a tree structurally identical to the
        original (same values in the same positions, same shape),
        confirming the pre-order-with-null-markers encoding is
        genuinely unambiguous across every shape it's tested on."""
        rng = random.Random(1)
        for _ in range(100):
            tree = _random_tree(rng, 0, 6)
            assert deserialize(serialize(tree)) == tree
