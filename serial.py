"""Python serial number generator."""

class SerialGenerator:
    """Machine to create unique incrementing serial numbers.
    
    >>> serial = SerialGenerator(start=100)

    >>> serial.generate()
    100

    >>> serial.generate()
    101

    >>> serial.generate()
    102

    >>> serial.reset()

    >>> serial.generate()
    100
    """
def __init__(self, start=0):
        """Create a new generator.

        Args:
            start (int): first number to return from generate()

        We keep two pieces of data:
        - self.start: original starting value (so reset knows where to go)
        - self.next: the next number we will return from generate()
        """
        self.start = start
        self.next = start

    def __repr__(self):
        """Unambiguous debug-friendly string (handy in console)."""
        return f"<SerialGenerator start={self.start} next={self.next}>"

    def generate(self):
        """Return the next serial number and advance by 1."""
        current = self.next
 self.next = self.next + 1     # (common beginner mistake: `self.next++` is invalid in Python)
        return current

    def reset(self):
        """Reset the sequence so the next generate() returns the original start."""
        self.next = self.start