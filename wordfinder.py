"""Word Finder: finds random words from a dictionary."""


class WordFinder:
    ...

import random


class WordFinder:
    """Find random words from a dictionary file.

    This base class expects a simple file with one word per line.

    We’ll make a tiny temporary file in the doctest to demonstrate:

    >>> from tempfile import NamedTemporaryFile
    >>> with NamedTemporaryFile(mode="w+", delete=False) as f:
    ...     _ = f.write("cat\\n dog\\nporcupine\\n")
    ...     path = f.name
    >>> wf = WordFinder(path)   # doctest: +ELLIPSIS
    3 words read
    >>> wf.random() in {"cat", "dog", "porcupine"}
    True
    """

    def __init__(self, path):
        """Load words from `path` and print how many were read."""
        self.path = path
        self.words = self._load_words(path)
        # Print count per requirements
        print(f"{len(self.words)} words read")

    def _load_words(self, path):
        """Read lines from the file and strip trailing newlines.

        This base version keeps all non-empty lines (trims whitespace).
        """
        words = []
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                w = line.strip()  # remove whitespace & newline
                if w != "":
                    words.append(w)
        return words

    def random(self):
        """Return a random word from the already-loaded list (no re-reading the file)."""
        return random.choice(self.words)


class SpecialWordFinder(WordFinder):
    """WordFinder that skips blank lines and comment lines starting with '#'.

    >>> from tempfile import NamedTemporaryFile
    >>> data = "# Veggies\\n\\n kale\\nparsnips\\n\\n# Fruits\\n apple\\n mango\\n"
    >>> with NamedTemporaryFile(mode="w+", delete=False) as f:
    ...     _ = f.write(data)
    ...     spath = f.name
    >>> swf = SpecialWordFinder(spath)  # doctest: +ELLIPSIS
    4 words read
    >>> # Only real words are kept
    >>> set(swf.words) == {"kale", "parsnips", "apple", "mango"}
    True
    """

    def _load_words(self, path):
        """Like base _load_words, but ignore blanks and comments."""
        words = []
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                raw = line.strip()
                if raw and not raw.startswith("#"):
                    words.append(raw)
        return words
