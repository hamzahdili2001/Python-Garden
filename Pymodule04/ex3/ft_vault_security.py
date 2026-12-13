

def secure_archive(
        file_name: str, action: str, content: str = "") -> tuple[bool, str]:
    try:
        if action == 'write':
            with open(file_name, 'w') as f:
                f.write(content)
                return (True, "Content successfully written to file")
        elif action == 'read':
            with open(file_name, 'r') as f:
                return (True, f.read())
        return (False, f"Invalid action {action}")
    except OSError as e:
        return (False, f"{e}")


if __name__ == '__main__':
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file', 'read'))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('/etc/master.passwd', 'read'))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    file: tuple[bool, str] = secure_archive('ancient_fragment.txt', 'read')
    print(file)
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive('newfile.txt', 'write', file[1]))
