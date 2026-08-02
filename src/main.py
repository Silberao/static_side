import sys

from go_static import wipe_cpy_generate


def main():
    basepath = "/"
    if len(sys.argv) >= 2:
        basepath = sys.argv[1]

    wipe_cpy_generate("./content", "./src/template.html", "./docs", basepath)


main()
