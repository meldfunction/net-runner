"""Notice what is new, changed or gone in a news feed. See challenges/06."""
import re
import xml.etree.ElementTree as ET


def read_feed(xml_text):
    """Return {link: title} for the items of an RSS 2.0 feed."""
    items = {}
    for item in ET.fromstring(xml_text).iter('item'):
        link = (item.findtext('link') or '').strip()
        if link:
            items[link] = (item.findtext('title') or '').strip()
    return items


def safe_name(title):
    """Turn a title into a file name that cannot leave its folder."""
    return re.sub(r'[^A-Za-z0-9-]+', '_', title).strip('_')[:80] or 'untitled'


def changes(before, after):
    """Compare two results of read_feed."""
    return {'new': sorted(after.keys() - before.keys()),
            'changed': sorted(k for k in before.keys() & after.keys() if before[k] != after[k]),
            'gone': sorted(before.keys() - after.keys())}
