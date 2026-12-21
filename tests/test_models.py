import pytest

from models import BinarySearchTree, LinkedList


def test_bst_insert_search_delete_and_order():
    bst = BinarySearchTree()
    for k in (10, 5, 15, 3, 7):
        bst.insert(k, f"v{k}")
    assert bst.search(7) == "v7"
    assert bst.search(99) is None
    assert bst.to_list() == ["v3", "v5", "v7", "v10", "v15"]
    bst.delete(10)  # node with two children
    assert bst.to_list() == ["v3", "v5", "v7", "v15"]


def test_bst_rejects_duplicates():
    bst = BinarySearchTree()
    bst.insert(1, "a")
    with pytest.raises(ValueError):
        bst.insert(1, "b")


def test_bst_handles_sorted_input_beyond_recursion_limit():
    bst = BinarySearchTree()
    for k in range(5000):
        bst.insert(k, k)
    assert bst.search(4999) == 4999
    assert len(bst.to_list()) == 5000


def test_linked_list_tail_tracking():
    ll = LinkedList()
    for i in (1, 2, 3):
        ll.add_new_node(i, i)
    assert ll.delete(3) is True
    ll.add_new_node(4, 4)
    assert [n["id"] for n in ll.list_all()] == [1, 2, 4]
    assert ll.delete(99) is False


def test_linked_list_update_keeps_position():
    ll = LinkedList()
    for i in (1, 2, 3):
        ll.add_new_node(i, i)
    assert ll.update(2, "x") is True
    assert [n["data"] for n in ll.list_all()] == [1, "x", 3]


def test_bst_len_contains_height():
    bst = BinarySearchTree()
    assert len(bst) == 0 and bst.height() == 0
    for k in (2, 1, 3):
        bst.insert(k, k)
    assert len(bst) == 3 and 3 in bst and 9 not in bst
    assert bst.height() == 2
    bst.insert(4, 4)
    assert bst.height() == 3


def test_bst_print_tree(capsys):
    bst = BinarySearchTree()
    for k in (10, 30, 2):
        bst.insert(k, k)
    bst.print_tree()
    assert capsys.readouterr().out.splitlines() == ["    30", "10", "    2"]


def test_linked_list_len_and_iter():
    ll = LinkedList()
    ll.add_new_node(1, "a")
    ll.add_new_node(2, "b")
    assert len(ll) == 2
    assert list(ll) == [(1, "a"), (2, "b")]
