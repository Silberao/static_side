import re

from typing_extensions import Text
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        splits = node.text.split(delimiter)
        # Even number of splits means a missing/unclosed closing delimiter
        if len(splits) % 2 == 0:
            raise ValueError(f"Invalid markdown syntax: formatted section not closed with '{delimiter}'")

        for i in range(len(splits)):
            if splits[i] == "":
                continue
            # Even indices (0, 2, 4) are plain text; odd indices (1, 3, 5) are delimited text
            if i % 2 == 0:
                new_nodes.append(TextNode(splits[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(splits[i], text_type))

    return new_nodes

def extract_markdown_images(text:str)->list[tuple[str, str]]:
    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)

def extract_markdown_links(text:str)->list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        original_text = node.text
        images = extract_markdown_images(original_text)
        if not images:
            new_nodes.append(node)
            continue
        for alt, url in images:
            # Escape alt and url so special characters don't break regex matching
            pattern = rf"\!\[{re.escape(alt)}\]\({re.escape(url)}\)"
            sections = re.split(pattern, original_text, 1)

            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))

            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        original_text = node.text
        links = extract_markdown_links(original_text)
        if not links:
            new_nodes.append(node)
            continue
        for anker, href in links:
            # Escape anchor and href so special regex characters in URLs/text don't break re.split
            pattern = rf"(?<!\!)\[{re.escape(anker)}\]\({re.escape(href)}\)"

            # Split using re.split with maxsplit=1
            sections = re.split(pattern, original_text, 1)

            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(anker, TextType.LINK, href))

            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    for type in TextType:
        match type:
            case TextType.TEXT:
                continue
            case TextType.BOLD:
                nodes = split_nodes_delimiter(nodes, "**", type)
            case TextType.ITALIC:
                nodes = split_nodes_delimiter(nodes, "_", type)
            case TextType.CODE:
                nodes = split_nodes_delimiter(nodes, "`", type)
            case TextType.IMAGE:
                nodes = split_nodes_image(nodes)
            case TextType.LINK:
                nodes = split_nodes_link(nodes)
    return nodes
