from courseforge.model import Node


def test_node_has_kind():
    node = Node(kind="paragraph", content="Hello")

    assert node.kind == "paragraph"


def test_node_has_content():
    node = Node(kind="paragraph", content="Hello World")

    assert node.content == "Hello World"


def test_node_inherits_metadata():
    node = Node(kind="paragraph", content="Hello")

    assert node.metadata == {}


def test_node_has_unique_id():
    first = Node(kind="paragraph", content="One")
    second = Node(kind="paragraph", content="Two")

    assert first.id != second.id