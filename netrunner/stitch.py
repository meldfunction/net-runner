"""Join Markdown notes into one field notebook. See challenges/08."""


def stitch(notes):
    """Take a dict of {file name: markdown} and return one document."""
    names = sorted(notes)
    titles = [notes[n].strip().split('\n')[0].lstrip('# ') or n for n in names]
    contents = '# Field notebook\n\n' + '\n'.join(f'- {t}' for t in titles)
    return '\n\n---\n\n'.join([contents] + [notes[n].strip() for n in names]) + '\n'
