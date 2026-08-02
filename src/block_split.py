from enum import Enum

# Blocktypes have the value of the HTML tag (lists are special)
class BlockType(Enum):
    PARAGRAPH = "p"
    HEADING = "h"
    CODE = "script"
    QUOTE = 'blockquote'
    UNORDERD_LIST = ("li","ul")
    ORDERED_LIST = ("li", "ol")

def markdown_to_blocks(markdown:str) -> list[str]:
    return [x.strip() for x in markdown.split("\n\n") if x.strip() != ""]

def block_to_block_type(block:str, verbose:bool=False, extensive:bool=False) -> BlockType:
    first = block[0]
    if verbose:
        print("FIRST CHAR:", first)
    if first == "#":
        #cnt = 1
        #while block[cnt] == "#":
        #    cnt+=1
        return BlockType.HEADING
    elif first == '`' and block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    elif first == ">":
        split = block.split("\n")
        every = True
        for sp in split:
            if not sp[0] == ">":
                every = False
        if every:
            return BlockType.QUOTE
    elif first == "-":
        if split_help(block, "-"):
            return BlockType.UNORDERD_LIST
    elif first == "1":
        if split_help(block, ".", True):
            return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def split_help(block:str, prefix:str, numbered:bool=False, verbose:bool=False) -> bool:
    split = block.split("\n")
    every = True
    if not numbered:
        for sp in split:
            if verbose:
                print("LOOP:", sp, "COND:", sp[0] != prefix)
            if sp[0] != prefix:
                every = False
    else:
        for i in range(len(split)):
            if verbose:
                print("NUM LOOP:", split[i], "COND:",f'"{split[i][0:2]}" != "{i+1}{prefix}"', f"{split[i][0]}." != f"{i+1}{prefix}")
            if f"{split[i][0:2]}" != f"{i+1}{prefix}":
               every = False
    if verbose:
        print("FINAL:", every)
    return every

if __name__ == "__main__":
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
    types = [block_to_block_type(x) for x in mdn_list]
    wanted =  [
        BlockType.HEADING,
        BlockType.QUOTE,
        BlockType.PARAGRAPH,
        BlockType.UNORDERD_LIST,
        BlockType.ORDERED_LIST,
        BlockType.PARAGRAPH,
        BlockType.CODE,
        BlockType.PARAGRAPH
    ]
    [print(i,"WANTED:",wanted[i], "IS:", types[i], wanted[i]==types[i]) for i in range(len(types))]
    print()
    split_help(mdn_list[4], "```", True, True)
