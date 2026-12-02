from pathlib import Path

OWNER = "Tricky3rd"

def main():
    print("=" * 60)
    print(f"  SECRET BOX of {OWNER}")
    print("=" * 60)
    print()

    lock1 = Path("/box/locks/secret1.txt")
    print("Level 1 is locked with a Caesar shift.")
    print("-----BEGIN secret1.txt-----")
    print(lock1.read_text().strip())
    print("-----END secret1.txt-----")
    print()

    lock2 = Path("/box/locks/secret2.txt")
    print("Level 2 is locked with OpenSSL AES-256-CBC (-pbkdf2 -a).")
    print("See hints.txt for clues.")
    print("-----BEGIN secret2.txt-----")
    print(lock2.read_text().strip())
    print("-----END secret2.txt-----")

if __name__ == "__main__":
    main()
