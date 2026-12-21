"""Sum of squares of the even integers on one input line.

The grader mounts a single ``<id>.in`` file in the input directory
(``MAKEFUN_INPUT_DIR``, default ``/input``) and expects the answer in
``<id>.out`` in the output directory (``MAKEFUN_OUTPUT_DIR``, default
``/output``).  Integers may have up to 1,000 digits, so everything is
done with Python's exact big integers; no float ever touches a value.
"""

import os


_EVEN_LAST = b"02468"


def solve(data: bytes) -> int:
    """Return sum(x*x for even x in the whitespace-separated line).

    Parity is read off the last digit, so odd integers -- including
    1,000-digit ones -- are never converted at all.  Squares of long
    even tokens are cached, since a line may repeat the same huge
    value thousands of times; short tokens are cheaper to recompute
    than to look up, so they skip the cache.
    """
    total = 0
    cache: dict[bytes, int] = {}
    for token in data.split():
        if token[-1] in _EVEN_LAST:
            if len(token) > 30:
                square = cache.get(token)
                if square is None:
                    value = int(token)
                    square = value * value
                    cache[token] = square
                total += square
            else:
                value = int(token)
                total += value * value
    return total


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            answer = solve(handle.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(f"{answer}\n")


if __name__ == "__main__":
    main()
