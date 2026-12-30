"""Join Markdown notes into one field notebook. See challenges/08."""


def stitch(notes):
    """Take a dict of {file name: markdown} and return one document.

    Start with '# Field notebook' and a list of titles in file name order, then the
    notes in that order, separated by a line of ---. A title is the first line
    without its leading #, or the file name if the note is empty.
    """
    raise NotImplementedError
