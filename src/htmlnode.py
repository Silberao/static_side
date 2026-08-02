from typing_extensions import override


class HTMLNode:
    def __init__(self, tag:str|None, value, children:list["ParentNode|LeafNode|HTMLNode"]|None=None, props:dict[str, str]|None=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        if self.props is None or not self.props:
            return ""
        return "".join([f' {x}="{y}"' for x, y in self.props.items()])

    def __repr__(self):
        return f'HTMLNode(tag: {self.tag}, value: {self.value}, children: {str(self.children)}, props: {self.props_to_html()})'

class LeafNode(HTMLNode):
    def __init__(self, tag:str|None, value, props:dict[str, str]|None=None):
        super().__init__(tag, value, None, props=props)

    @override
    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")
        if not self.tag:
            return str(self.value)
        l_s = " " + " ".join([f'{x}="{y}"' for x,y in self.props.items()]) if self.props else ""
        result = f'<{self.tag}{l_s}>{self.value}</{self.tag}>'
        if self.tag == "code":
            result = f"<pre>{result}</pre>"
        return result

    @override
    def __repr__(self) -> str:
        return f"LeafNode(tag: {self.tag}, value: {self.value}, props: {self.props_to_html()})"

class ParentNode(HTMLNode):
    def __init__(self, tag:str, children:list["ParentNode|LeafNode|HTMLNode"], props:dict[str,str]|None=None)->None:
        super().__init__(tag, None, children, props)

    @override
    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")
        if self.children is None:
            raise ValueError("ParentNode must have children")
        l_s = " " + " ".join([f'{x}="{y}"' for x,y in self.props.items()]) if self.props else ""
        return f'<{self.tag}{l_s}>{"".join([x.to_html() for x in self.children])}</{self.tag}>'
