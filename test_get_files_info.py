from functions.get_files_info import get_files_info


def test_get_files_info():
    contents = get_files_info("calculator", ".")
    print(contents)
    contents = get_files_info("calculator", "pkg")
    print(contents)
    contents = get_files_info("calculator", "/bin")
    print(contents)
    contents = get_files_info("calculator", "../")
    print(contents)


if __name__ == "__main__":
    test_get_files_info()
