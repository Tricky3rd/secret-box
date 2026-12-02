# Tricky3rd's Secret Box

A two-level cryptographic challenge packaged in a Docker container.

## Build and Run
    docker build -t tricky3rd-box .
    docker run --rm tricky3rd-box

## Challenge
- Level 1 (/box/locks/secret1.txt): Locked with a Caesar cipher.
- Level 2 (/box/locks/secret2.txt): Locked with OpenSSL AES-256-CBC (-salt -pbkdf2 -a).
- Check hints.txt for clues!
