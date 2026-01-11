from functions.get_file_content import get_file_content


def test_get_file_content():
    content = get_file_content("calculator", "lorem.txt")
    print(content)
    content = get_file_content("calculator", "main.py")
    print(content)
    content = get_file_content("calculator", "pkg/calculator.py")
    print(content)
    content = get_file_content("calculator", "/bin/cat")
    print(content)
    content = get_file_content("calculator", "pkg/does_not_exist.py")
    print(content)


if __name__ == "__main__":
    test_get_file_content()
