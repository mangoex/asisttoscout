from xml.etree import ElementTree

from asisttoscout.models import Signal

def parse_rss(xml_text: str, source: str = "rss") -> list[Signal]:
    root = ElementTree.fromstring(xml_text)
    items: list[Signal] = []

    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        desc = (item.findtext("description") or "").strip()
        text = " ".join(p for p in [title, desc] if p).strip()
        if not text or not link:
            continue
        items.append(Signal(source=source, text=text, url=link))

    return items
