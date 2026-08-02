# main
from textnode import TextNode, TextType
from go_static import wipe_cpy_generate

def main():
    wipe_cpy_generate("./content", "./src/template.html", "./public")


main()
