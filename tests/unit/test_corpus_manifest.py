import json
import tempfile
import unittest
from pathlib import Path

from eco.models.corpus import (
    CorpusEntry,
    CorpusManifest,
    CorpusManifestError,
    load_corpus_manifest,
    write_corpus_manifest,
)


def make_entry(entry_id="e1", **overrides):
    data = dict(
        id=entry_id,
        work="Example Work",
        author="Example Author",
        edition="First",
        language="en",
        source="https://example.invalid/work.txt",
        license="Public domain (verified locally)",
        provenance="Acquired for unit test",
        source_sha256="a" * 64,
    )
    data.update(overrides)
    return CorpusEntry(**data)


class CorpusManifestTests(unittest.TestCase):
    def test_roundtrip_and_required_provenance_fields(self):
        manifest = CorpusManifest(entries=[make_entry()])
        manifest.validate()
        restored = CorpusManifest.from_dict(manifest.to_dict())
        self.assertEqual(restored.to_dict(), manifest.to_dict())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corpus.json"
            write_corpus_manifest(manifest, path)
            self.assertEqual(load_corpus_manifest(path).to_dict(), manifest.to_dict())
            with self.assertRaises(FileExistsError):
                write_corpus_manifest(manifest, path)
            write_corpus_manifest(manifest, path, overwrite=True)
            data = json.loads(path.read_text(encoding="utf-8"))
            del data["entries"][0]["provenance"]
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(CorpusManifestError):
                load_corpus_manifest(path)

    def test_duplicate_ids_duplicate_sources_and_edition_checks(self):
        manifest = CorpusManifest(entries=[make_entry("e1"), make_entry("e2")])
        audit = manifest.audit()
        self.assertFalse(audit["ok"])
        self.assertEqual(audit["duplicate_sources"][0]["entry_ids"], ["e1", "e2"])
        self.assertTrue(audit["same_work_groups"][0]["needs_review"])
        distinct = CorpusManifest(entries=[make_entry("e1"), make_entry("e2", source_sha256="b" * 64, edition="Second")])
        self.assertTrue(distinct.audit()["same_work_groups"][0]["needs_review"])
        clean = CorpusManifest(entries=[make_entry("e1")])
        self.assertTrue(clean.audit()["ok"])
        with self.assertRaises(CorpusManifestError):
            CorpusManifest(entries=[make_entry("e1"), make_entry("e1", source_sha256="b" * 64)]).validate()

    def test_invalid_fields(self):
        with self.assertRaises(CorpusManifestError):
            make_entry(license="").validate()
        with self.assertRaises(CorpusManifestError):
            make_entry(source_sha256="not-a-hash").validate()
        with self.assertRaises(CorpusManifestError):
            CorpusEntry.from_dict({"id": "e1", "work": "W"})


if __name__ == "__main__":
    unittest.main()
