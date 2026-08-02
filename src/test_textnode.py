import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TextTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

        node3 = TextNode("This is a text node", TextType.BOLD, None)
        self.assertEqual(node, node3)

    def test_uneq(self):
        node = TextNode("This is a test node!", TextType.BOLD)
        node2 = TextNode("This is a test node!", TextType.BOLD)
        self.assertEqual(node, node2)

        node2.text += "!"
        self.assertNotEqual(node, node2)

    def test_url(self):
        node = TextNode("This is a test node!", TextType.BOLD, "https://www.boot.dev/")
        node2 = TextNode("This is a test node!", TextType.BOLD, "https://www.boot.dev/")
        self.assertEqual(node, node2)
        assert(node2.url)
        node2.url += "lessons/"
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

    def test_italic(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

    def test_link(self):
        node = TextNode("This is a text node", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        assert(html_node.props)
        self.assertEqual(html_node.props['href'], "https://www.boot.dev")

    def test_image(self):
        node = TextNode("This is a text node", TextType.IMAGE, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, '')
        assert(html_node.props)
        self.assertEqual(html_node.props["alt"], "This is a text node")
        self.assertEqual(html_node.props['src'], "https://www.boot.dev")


if __name__ == "__main__":
    unittest.main()
