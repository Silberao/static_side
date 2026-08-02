import re

from block_split import BlockType, block_to_block_type, markdown_to_blocks
from htmlnode import HTMLNode, ParentNode
from split import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    html_nodes: list[HTMLNode] = []

    for block in blocks:
        block_type = block_to_block_type(block)

        match block_type:
            case BlockType.HEADING:
                depth = heading_depth(block)
                clean = block[depth:].lstrip()
                html_nodes.append(ParentNode(f"h{depth}", text_to_children(clean)))

            case BlockType.PARAGRAPH:
                # Collapse lines with newlines into space-separated text
                lines = [line.strip() for line in block.split("\n")]
                clean = " ".join(lines)
                html_nodes.append(ParentNode("p", text_to_children(clean)))

            case BlockType.QUOTE:
                clean = strip_quote(block)
                html_nodes.append(ParentNode("blockquote", text_to_children(clean)))

            case BlockType.CODE:
                # 1. Remove backticks
                clean = block.strip("`")

                # 2. Split into lines, strip leading/trailing spaces from each line, filter out empty lines at start/end
                lines = [line.strip() for line in clean.split("\n")]

                # Rejoin with standard newlines and add trailing newline if expected by the test
                clean_code = "\n".join(lines).strip() + "\n"

                code_node = ParentNode("code", [text_node_to_html_node(TextNode(clean_code, TextType.TEXT))])
                html_nodes.append(ParentNode("pre", [code_node]))

            case BlockType.ORDERED_LIST:
                lines = block.split("\n")
                items = []
                for line in lines:
                    clean_item = re.sub(r"^\d+\.\s*", "", line)
                    items.append(ParentNode("li", text_to_children(clean_item)))
                html_nodes.append(ParentNode("ol", items))

            case BlockType.UNORDERD_LIST:
                lines = block.split("\n")
                items = []
                for line in lines:
                    clean_item = re.sub(r"^[\-\*]\s*", "", line)
                    items.append(ParentNode("li", text_to_children(clean_item)))
                html_nodes.append(ParentNode("ul", items))

    if not html_nodes:
        raise ValueError("No html code generated")

    return ParentNode("div", html_nodes)


def heading_depth(txt: str) -> int:
    cnt = 0
    while cnt < len(txt) and txt[cnt] == "#":
        cnt += 1
    return cnt


def strip_quote(txt: str) -> str:
    lines = [line.lstrip(">").strip() for line in txt.split("\n")]
    return " ".join(lines)


def text_to_children(txt: str) -> list[HTMLNode]:
    return [text_node_to_html_node(x) for x in text_to_textnodes(txt)]

def extract_title(markdown:str)->str:
    titles = [x for x in markdown.split("\n\n") if "#" in x[0]]
    if titles == []:
        raise ValueError("No title in markdown, aborting")
    return titles[0].lstrip("#").strip()
