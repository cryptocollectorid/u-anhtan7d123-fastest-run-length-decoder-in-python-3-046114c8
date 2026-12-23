"""Fastest run-length decoder.

Reads one line of run-length pairs (a lowercase letter a-z followed by a
positive decimal count, e.g. ``a3b2c1``) and writes the decoded string
(``aaabbc``) followed by a single newline.

On the make.fun grader the input is the only file in ``/input``
(``/input/<id>.in``) and the answer goes to ``/output/<id>.out``;
standard input is empty there.  When there is no ``/input`` file the
program falls back to reading standard input and writing standard
output, so ``echo a3b2c1 | python3 main.py`` also works.

Speed notes (standard library only, no ``re`` import -- loading it costs
more CPU than decoding a long line):

* Large inputs are split into letters and counts with two C-level
  ``bytes.translate`` passes plus ``bytes.split``.  A list comprehension
  then looks each count up in a small cache (counts 1..32, which cover
  the overwhelming majority of pairs) and picks a precomputed repeated
  letter from a table, falling back to ``int()`` and multiplication
  only for larger counts.  ``b"".join`` assembles the result in C.
* Small inputs skip building those tables and use a plain byte scan,
  which also handles a single pair with a very large count.
"""

import os


def decode(data):
    """Return the decoded bytes for one run-length encoded line."""
    if len(data) < 4096:
        # Plain scan: letter, then its decimal count, repeat.
        out = bytearray()
        extend = out.extend
        i = 0
        n = len(data)
        while i < n:
            letter = data[i]
            if letter < 97 or letter > 122:
                break  # trailing newline (or anything unexpected)
            i += 1
            count = 0
            while i < n and 48 <= data[i] <= 57:
                count = count * 10 + data[i] - 48
                i += 1
            extend(bytes((letter,)) * count)
        return bytes(out)

    # Precomputed repeats: repeats[l][k] is letter l (0 = 'a') k times.
    repeats = tuple(
        tuple(bytes((97 + letter,)) * k for k in range(33))
        for letter in range(26)
    )
    # Cache of the common counts as they appear in the input.
    get_count = {b"%d" % k: k for k in range(1, 33)}.get

    # Letters, mapped a-z -> 0-25, with digits and line endings deleted.
    letters = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", bytes(range(26))),
        b"0123456789\r\n",
    )
    # Counts, with letters and line endings turned into separators.
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\r\n", b" " * 28)
    ).split()

    return b"".join(
        [
            repeats[letter][count]
            if (count := get_count(raw)) is not None
            else repeats[letter][1] * int(raw)
            for letter, raw in zip(letters, counts)
        ]
    )


def read_all(fd):
    data = os.read(fd, 1048576)
    if len(data) == 1048576:
        chunks = [data]
        while True:
            chunk = os.read(fd, 1048576)
            if not chunk:
                break
            chunks.append(chunk)
        data = b"".join(chunks)
    return data


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError, NotADirectoryError):
        # Local use: stdin -> stdout.
        data = read_all(0)
        out_fd = 1
    else:
        in_fd = os.open("/input/" + name, os.O_RDONLY)
        data = read_all(in_fd)
        os.close(in_fd)
        base = name.rsplit(".", 1)[0]
        out_fd = os.open(
            "/output/" + base + ".out",
            os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
            0o644,
        )

    decoded = decode(data)
    written = os.writev(out_fd, [decoded, b"\n"])
    if written < len(decoded) + 1:
        # Partial write (e.g. a pipe): send the rest.
        rest = (decoded + b"\n")[written:]
        while rest:
            rest = rest[os.write(out_fd, rest):]
    if out_fd != 1:
        os.close(out_fd)


if __name__ == "__main__":
    main()
