import unittest
from block_split import markdown_to_blocks, block_to_block_type, BlockType

markdown_txt = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""

markdown_lst = [
    "This is **bolded** paragraph",
    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
    "- This is a list\n- with items",
]

mdn = """
# Should be a heading

> this should be a quote
> quote

> this a paragraph
 Because of this text

- unordered list
- very

1. ordered list
2. really ordered

1. should be paragraph
3. because of wrong numbering

```
This is a Code Block
```

``` this is a Paragraph ```
"""
mdn_list = ["# Should be a heading",
"""> this should be a quote
> quote""",
"""> this a paragraph
 Because of this text""",
"""- unordered list
- very""",
"""1. ordered list
2. really ordered"""
,"""1. should be paragraph
3. because of wrong numbering"""
,
"""```
This is a Code Block
```""",
"``` this is a Paragraph ```"]
class TestHTMLNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        blocks = markdown_to_blocks(markdown_txt)
        self.assertEqual(
            blocks,
            markdown_lst,
        )

    def test_block_markdown(self):
        blocks = markdown_to_blocks(markdown_txt)
        a = [block_to_block_type(x) for x in blocks]
        self.assertEqual(
            a,
            [BlockType.PARAGRAPH, BlockType.PARAGRAPH, BlockType.UNORDERD_LIST]
        )

    def test_block_markdwon(self):
        blocks = markdown_to_blocks(mdn)
        self.assertListEqual(blocks, mdn_list)
        type_lst = [block_to_block_type(block) for block in blocks]
        self.assertListEqual(
            type_lst,
            [
                BlockType.HEADING,
                BlockType.QUOTE,
                BlockType.PARAGRAPH,
                BlockType.UNORDERD_LIST,
                BlockType.ORDERED_LIST,
                BlockType.PARAGRAPH,
                BlockType.CODE,
                BlockType.PARAGRAPH
            ])
if __name__ == "__main__":
    unittest.main()
