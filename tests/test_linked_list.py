from app.structures.linked_list import LinkedList

def build_list(keys):
    linked_list = LinkedList()
    for key in keys:
        linked_list.append(key, f"value {key}")
    return linked_list

def test_empty_list():
    linked_list = LinkedList()
    assert len(linked_list) == 0
    assert linked_list.find(1) is None
    assert linked_list.to_list() == []
    assert linked_list.remove(1) is False

def test_append_keeps_insertion_order():
    linked_list = build_list([3, 1, 2])
    assert len(linked_list) == 3
    assert linked_list.to_list() == ["value 3", "value 1", "value 2"]

def test_find():
    linked_list = build_list([1, 2, 3])
    assert linked_list.find(2) == "value 2"
    assert linked_list.find(4) is None

def test_remove_first_node():
    linked_list = build_list([1, 2, 3])
    assert linked_list.remove(1) is True
    assert linked_list.to_list() == ["value 2", "value 3"]
    assert len(linked_list) == 2

def test_remove_middle_node():
    linked_list = build_list([1, 2, 3])
    assert linked_list.remove(2) is True
    assert linked_list.to_list() == ["value 1", "value 3"]

def test_remove_last_node_updates_tail():
    linked_list = build_list([1, 2, 3])
    assert linked_list.remove(3) is True
    linked_list.append(4, "value 4")
    assert linked_list.to_list() == ["value 1", "value 2", "value 4"]

def test_remove_only_node_empties_the_list():
    linked_list = build_list([1])
    assert linked_list.remove(1) is True
    assert linked_list.head is None
    assert linked_list.tail is None
    linked_list.append(2, "value 2")
    assert linked_list.to_list() == ["value 2"]

def test_remove_missing_key_returns_false():
    linked_list = build_list([1, 2, 3])
    assert linked_list.remove(4) is False
    assert len(linked_list) == 3
