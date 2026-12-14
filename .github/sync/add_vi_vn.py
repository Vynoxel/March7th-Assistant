"""Put vi_VN back on top of a freshly mirrored upstream tree.

- registers vi_VN in languages.py, tools/i18n LOCALES and the Android TaskController language map (fails loudly if upstream changed shape);
- rebuilds vi_VN .po from upstream's march7th.pot, keeping every existing translation
  (translations whose msgid left the template are kept as obsolete #~ entries).
"""
import re
import sys
from pathlib import Path

import polib

root = Path(sys.argv[1])

langs = root / "module/localization/languages.py"
s = langs.read_text(encoding="utf-8")
if '"vi_VN"' not in s:
    entry = ('    "vi_VN": {\n'
             '        "native": "Tiếng Việt",\n'
             '        "qlocale": ("Vietnamese", "Vietnam"),\n'
             '        "docs_suffix": "vi_VN",\n'
             '        "plural_forms": "nplurals=1; plural=0;",\n'
             '    },\n')
    s, n = re.subn(r"(LANGS = \{.*?\n)(\}\n)", lambda m: m.group(1) + entry + m.group(2), s, count=1, flags=re.S)
    assert n == 1, "LANGS dict not found in languages.py"
    langs.write_text(s, encoding="utf-8")

init = root / "tools/i18n/__init__.py"
s = init.read_text(encoding="utf-8")
if '"vi_VN"' not in s:
    s, n = re.subn(r"(LOCALES = \[[^\]]*?)\]", r'\1, "vi_VN"]', s, count=1)
    assert n == 1, "LOCALES list not found in tools/i18n/__init__.py"
    init.write_text(s, encoding="utf-8")

# Android app: pass vi_VN to Python when the phone is set to Vietnamese.
tc = root / "Android/app/src/main/kotlin/top/m7a/TaskController.kt"
s = tc.read_text(encoding="utf-8")
if '"vi" -> "vi_VN"' not in s:
    s, n = re.subn(r'^([ \t]*)"ko" -> "ko_KR"\n', lambda m: m.group(0) + m.group(1) + '"vi" -> "vi_VN"\n', s, count=1, flags=re.M)
    assert n == 1, "language mapping not found in TaskController.kt"
    tc.write_text(s, encoding="utf-8")

po_path = root / "assets/locales/vi_VN/LC_MESSAGES/march7th.po"
pot = polib.pofile(str(root / "assets/locales/march7th.pot"), wrapwidth=78)
old = polib.pofile(str(po_path)) if po_path.is_file() else polib.POFile()
key = lambda e: (e.msgctxt, e.msgid)
done = {key(e): e for e in old if e.translated() or e.obsolete}

po = polib.POFile(wrapwidth=78)
po.header = pot.header
po.metadata = dict(pot.metadata, **{"Language-Team": "vi_VN", "Language": "vi_VN",
                                    "Plural-Forms": "nplurals=1; plural=0;"})
used = set()
for e in pot:
    o = done.get(key(e))  # get, not pop: upstream's template sometimes lists the same msgid twice
    used.add(key(e))
    e.obsolete = False
    if e.msgid_plural:
        e.msgstr_plural = {0: (o.msgstr_plural.get(0, "") if o is not None and o.msgid_plural else "")}
    else:
        e.msgstr = o.msgstr if o is not None and not o.msgid_plural else ""
    e.flags = [f for f in e.flags if f != "fuzzy"] + (["fuzzy"] if o is not None and "fuzzy" in o.flags else [])
    po.append(e)
for k, o in done.items():  # translated text no longer in upstream's template: keep, don't lose work
    if k in used:
        continue
    o.obsolete = True
    po.append(o)
po_path.parent.mkdir(parents=True, exist_ok=True)
po.save(str(po_path))
print(f"vi_VN: {len(pot)} entries, {sum(1 for e in po if e.translated() and not e.obsolete)} translated, "
      f"{sum(1 for e in po if e.obsolete)} obsolete")
