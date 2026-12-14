"""The language switch turns a fresh copy of this template into a valid edition."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from sistema.scripts.set_language import main as set_language
from sistema.scripts.validate_nexo import validate_repository

REPOSITORY = Path(__file__).resolve().parents[2]


class SetLanguageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / 'copy'
        shutil.copytree(REPOSITORY, self.root, ignore=shutil.ignore_patterns('.git', '__pycache__', '.venv'))
        if not (self.root / 'i18n' / 'en').is_dir():
            self.skipTest('Only the template ships i18n/en/')

    def tearDown(self):
        self.temp.cleanup()

    def switch(self, language):
        set_language([language, '--root', str(self.root)])

    def test_english_edition_is_complete_and_uses_english_metadata(self):
        self.switch('en')
        self.assertFalse((self.root / 'sistema').exists() or (self.root / 'i18n').exists() or (self.root / 'salud').exists())
        result = validate_repository(self.root)
        self.assertEqual((result.errors, result.warnings), ([], []))
        note = '---\nid: n-{}\ntype: topic\nstatus: active\nupdated: "2026-01-01"\nsummary: "Synthetic."\n---\n# Note\n'
        (self.root / 'health/note.md').write_text(note.format(uuid4()), encoding='utf-8')
        (self.root / 'health/README.md').write_text('# Health\n\n[Note](note.md)\n', encoding='utf-8')
        self.assertEqual(validate_repository(self.root).errors, [])
        (self.root / 'health/note.md').write_text(note.format(uuid4()).replace('type: topic', 'tipo: tema'), encoding='utf-8')
        self.assertIn('health/note.md: Missing metadata type', validate_repository(self.root).errors)

    def test_spanish_edition_drops_the_english_copy_and_the_choice_text(self):
        self.switch('es')
        self.assertFalse((self.root / 'i18n').exists())
        self.assertNotIn('language-choice', (self.root / 'README.md').read_text(encoding='utf-8'))
        result = validate_repository(self.root)
        self.assertEqual((result.errors, result.warnings), ([], []))

    def test_copy_with_personal_notes_is_never_switched(self):
        (self.root / 'salud/nota.md').write_text('# Nota\n', encoding='utf-8')
        with self.assertRaises(SystemExit):
            self.switch('en')
        self.assertTrue((self.root / 'salud/nota.md').exists())
        self.assertTrue((self.root / 'sistema').is_dir())


if __name__ == '__main__':
    unittest.main()
