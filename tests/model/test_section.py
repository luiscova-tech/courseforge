from courseforge.model import Node, Section


def test_section_has_title():
    section = Section(title="Overview")

    assert section.title == "Overview"


def test_section_starts_empty():
    section = Section(title="Overview")

    assert section.nodes == []


def test_section_can_store_nodes():
    node = Node(
        kind="paragraph",
        content="Hello",
    )

    section = Section(
        title="Overview",
        nodes=[node],
    )

    assert len(section.nodes) == 1
    assert section.nodes[0] is node


def test_section_accepts_multiple_nodes():
    section = Section(
        title="Overview",
        nodes=[
            Node(kind="heading", content="Intro"),
            Node(kind="paragraph", content="Text"),
        ],
    )

    assert len(section.nodes) == 2