import unittest
from markdown_to_html import markdown_to_html_node, extract_title

class TestFullPath(unittest.TestCase):
    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <pre><code>code</code></pre> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\n the **same** even with inline stuff\n</code></pre></div>",
        )

    def test_title_extract(self):
        title = "#  good idea "
        ex_title = extract_title(title)
        self.assertEqual(ex_title, "good idea")
        mdn = """#NiceTitle
Totally good idea
# Other h1 heading, not the title
**good**"""
        ex_title = extract_title(mdn)
        self.assertEqual(ex_title, "NiceTitle")
