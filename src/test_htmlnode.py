import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("p","This is a HTML tag", None, {"alt":"something"})
        node2 = HTMLNode("p","This is a HTML tag", None, {"alt":"something"})
        self.assertEqual(str(node), str(node2))

    def test_uneq(self):
        node = HTMLNode("p","This is a HTML tag", None, {"alt":"something"})
        node2 = HTMLNode("p","This is a HTML tag", None, {"alt":"something"})
        self.assertEqual(str(node), str(node2))

        node2.tag = "h1"
        self.assertNotEqual(node, node2)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        node2 = LeafNode("h1", "Moin", {"alt":"something"})
        self.assertEqual(node2.to_html(), "<h1 alt=\"something\">Moin</h1>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_multiple_childs(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")
if __name__ == "__main__":
    unittest.main()
