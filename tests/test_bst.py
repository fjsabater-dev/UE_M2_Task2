from app.structures.bst import BinarySearchTree

def build_tree(keys):
    tree = BinarySearchTree()
    for key in keys:
        tree.insert(key, f"value {key}")
    return tree

def test_empty_tree():
    tree = BinarySearchTree()
    assert len(tree) == 0
    assert tree.search(10) is None
    assert tree.inorder() == []
    assert tree.height() == 0

def test_insert_and_search():
    tree = build_tree([50, 30, 70])
    assert len(tree) == 3
    assert tree.search(30) == "value 30"
    assert tree.search(70) == "value 70"

def test_search_missing_key_returns_none():
    tree = build_tree([50, 30, 70])
    assert tree.search(40) is None

def test_insert_duplicated_key_returns_false():
    tree = build_tree([50])
    assert tree.insert(50, "other value") is False
    assert tree.search(50) == "value 50"
    assert len(tree) == 1

def test_smaller_keys_go_left_and_greater_keys_go_right():
    tree = build_tree([50, 30, 70])
    assert tree.root.key == 50
    assert tree.root.left.key == 30
    assert tree.root.right.key == 70

def test_inorder_returns_values_sorted_by_key():
    tree = build_tree([50, 30, 70, 20, 40, 60, 80])
    assert tree.inorder() == [f"value {key}" for key in [20, 30, 40, 50, 60, 70, 80]]

def test_height_of_balanced_tree():
    tree = build_tree([50, 30, 70, 20, 40, 60, 80])
    assert tree.height() == 3

def test_sequential_keys_degenerate_into_a_list():
    tree = build_tree([10, 20, 30, 40, 50, 60, 70])
    assert tree.height() == 7

def test_many_sequential_keys_do_not_exceed_recursion_limit():
    tree = build_tree(range(1, 5001))
    assert tree.search(5000) == "value 5000"
    assert tree.height() == 5000

def test_preorder_rebuilds_the_same_tree():
    tree = build_tree([50, 30, 70, 20, 40, 60, 80])
    assert tree.preorder() == [f"value {key}" for key in [50, 30, 20, 40, 70, 60, 80]]

    rebuilt = build_tree([50, 30, 20, 40, 70, 60, 80])
    assert rebuilt.preorder() == tree.preorder()
    assert rebuilt.height() == 3
