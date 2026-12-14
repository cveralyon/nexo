"""Choose the language edition of a fresh Nexo copy. Standard library only.

    python sistema/scripts/set_language.py en   # switch to the English edition
    python sistema/scripts/set_language.py es   # keep Spanish, drop i18n/

The template ships the Spanish edition at the root and the English edition in
i18n/en/. Switching to English replaces the Spanish guides, covers and
templates with their English counterparts, moves the utilities to system/ and
removes i18n/. It refuses to run once the copy holds notes of its own, so no
personal content is ever deleted or renamed.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
import shutil
import sys

ES_AREAS = 'perfil salud relaciones trabajo finanzas hogar tecnologia aprendizaje ocio-y-viajes ideas-y-futuro _bandeja'.split()
ES_SYSTEM_DOCS = 'README.md como-usar-nexo.md convenciones.md guia-de-clasificacion.md archivos-en-drive.md empezar.md verificacion.md'.split()
ES_TEMPLATES = 'nota.md proyecto.md decision.md'.split()
UTILITIES = ('scripts', 'tests', 'requirements-dev.txt')
# The template README explains the language choice; the chosen copy drops it.
CHOICE_BLOCK = re.compile(r'<!-- language-choice:start -->.*?<!-- language-choice:end -->\n\n', re.S)
IGNORED = {'__pycache__', '.DS_Store'}


def personal_files(root: Path) -> list[str]:
    """Files that the template did not ship, which a switch must never touch."""
    shipped = {root / area / 'README.md' for area in ES_AREAS}
    found = []
    for area in ES_AREAS:
        folder = root / area
        if folder.is_dir():
            found += [str(p.relative_to(root)) for p in folder.rglob('*') if p.is_file() and p not in shipped and p.name not in IGNORED]
    return found


def to_spanish(root: Path) -> str:
    if (root / 'system').is_dir():
        return 'This copy already uses the English edition; the switch is one-way.'
    if not (root / 'i18n').exists():
        return 'Esta copia ya usa la edición en español.'
    shutil.rmtree(root / 'i18n')
    readme = root / 'README.md'
    text = readme.read_text(encoding='utf-8')
    readme.write_text(CHOICE_BLOCK.sub('', text), encoding='utf-8')
    return 'Edición en español lista: se eliminó i18n/.'


def to_english(root: Path) -> str:
    source = root / 'i18n' / 'en'
    if (root / 'system').is_dir() and not source.exists():
        return 'This copy already uses the English edition.'
    if not source.is_dir() or not (root / 'sistema').is_dir():
        raise SystemExit('i18n/en/ or sistema/ is missing: run this on a fresh copy of the template.')
    if personal := personal_files(root):
        raise SystemExit('This copy already holds notes, so the language is fixed:\n  ' + '\n  '.join(personal))
    if (root / 'system').exists():
        raise SystemExit('system/ already exists next to sistema/: resolve it by hand first.')

    for area in ES_AREAS:
        (root / area / 'README.md').unlink(missing_ok=True)
        if (root / area).is_dir():
            shutil.rmtree(root / area)  # only README.md or ignored files were left
    for name in ('README.md', 'START_HERE.md'):
        (root / name).unlink(missing_ok=True)

    spanish_system, english_system = root / 'sistema', root / 'system'
    english_system.mkdir()
    for name in UTILITIES:
        if (spanish_system / name).exists():
            shutil.move(str(spanish_system / name), str(english_system / name))
    for name in ES_SYSTEM_DOCS:
        (spanish_system / name).unlink(missing_ok=True)
    for name in ES_TEMPLATES:
        (spanish_system / 'plantillas' / name).unlink(missing_ok=True)
    leftovers = [p for p in spanish_system.rglob('*') if p.is_file() and p.name not in IGNORED]
    if leftovers:
        raise SystemExit('Unexpected files left in sistema/: ' + ', '.join(str(p.relative_to(root)) for p in leftovers))
    shutil.rmtree(spanish_system)

    shutil.copytree(source, root, dirs_exist_ok=True)
    for path in list(english_system.rglob('*.py')):
        text = path.read_text(encoding='utf-8')
        if 'sistema.scripts' in text:
            path.write_text(text.replace('sistema.scripts', 'system.scripts'), encoding='utf-8')
    shutil.rmtree(root / 'i18n')
    return 'English edition ready. Commit and push the result.'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('language', choices=('en', 'es'))
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args(argv)
    root = args.root.resolve()
    print(to_english(root) if args.language == 'en' else to_spanish(root))
    return 0


if __name__ == '__main__':
    sys.exit(main())
