import os
from shutil import copy, rmtree

from markdown_to_html import extract_title, markdown_to_html_node


def wipe_public(public:str = "./public"):
    if not os.path.exists(public):
        os.mkdir(public)
    if os.path.exists(public):
        for item in os.listdir(public):
            item_path = os.path.join(public, item)
            if os.path.isfile(item_path) or os.path.islink(item_path):
                os.remove(item_path)
            elif os.path.isdir(item_path):
                rmtree(item_path)


def copy_static(origin:str="./static", destination="./public"):
    if not os.path.exists(destination):
        os.mkdir(destination)
    if os.path.exists(origin):
        for item in os.listdir(origin):
            item_path = os.path.join(origin, item)
            destination_path = os.path.join(destination, item)
            if os.path.isfile(item_path) or os.path.islink(item_path):
                copy(item_path, destination_path)
            elif os.path.isdir(item_path):
                os.mkdir(destination_path)
                copy_static(item_path, destination_path)

def wipe_and_copy(destination:str="./docs"):
    wipe_public(destination)
    copy_static(destination=destination)

def generate_page(from_path:str, template_path:str, dest_path:str, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open (from_path, "r") as file:
        markdown = file.read()
    with open(template_path, "r") as file:
        template = file.read()
    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html)
    if basepath[-1] != "/":
        basepath += "/"
    template = template.replace('href="/', f'href="{basepath}')
    template = template.replace('src="/', f'href="{basepath}')

    with open(dest_path, "w") as file:
        file.write(template)

def generate_pages(origin:str, template_path:str, destination:str, basepath):
    if os.path.exists(origin):
        for item in os.listdir(origin):
            item_path = os.path.join(origin, item)
            destination_path = os.path.join(destination, item)
            if os.path.isfile(item_path) or os.path.islink(item_path):
                generate_page(item_path, template_path, destination_path[:-2] + "html", basepath)
            elif os.path.isdir(item_path):
                if not os.path.isdir(destination_path):
                    os.mkdir(destination_path)
                generate_pages(item_path, template_path, destination_path, basepath)
def wipe_cpy_generate(from_path:str, template_path:str, dest_path:str, basepath:str):
    wipe_and_copy(destination=dest_path)
    generate_pages(from_path, template_path, dest_path, basepath)


if __name__ == "__main__":
    destination = "./docs"
    wipe_and_copy(destination)
    generate_page("./content", "./src/template.html", "./docs", "/")
