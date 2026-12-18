import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "author_visual_library.py"
SPEC = importlib.util.spec_from_file_location("author_visual_library", SCRIPT)
avl = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(avl)


class AuthorVisualLibraryTests(unittest.TestCase):
    def test_current_manifest_is_structurally_valid(self):
        path = Path(__file__).resolve().parents[1] / "prototype/v0.6.1/content/authors/author-images.json"
        manifest = avl.load_manifest(path)
        self.assertEqual([], avl.validate_manifest(manifest))
        self.assertEqual(20, len(manifest["assets"]))
        self.assertEqual(10, len({asset["author_id"] for asset in manifest["assets"]}))
        self.assertEqual(5, sum(asset["image_type"] == "ai_reconstruction" for asset in manifest["assets"]))

    def test_ai_reconstruction_requires_explicit_disclosure_and_generation_provenance(self):
        asset = {
            "asset_id": "HLA-AIMG-TEST-AI-001",
            "author_id": "test",
            "depicted_person": "Test Person",
            "image_type": "ai_reconstruction",
            "source_page_url": None,
            "original_file_url": None,
            "license": None,
            "asset_status": "generated_pending_visual_review",
            "is_primary": False,
            "downloaded": False,
            "rights_status": "not_applicable",
            "generation_metadata": {
                "provider_model": "OpenAI ChatGPT",
                "generated_at": "2026-12-19T00:00:00Z",
                "operator": "OpenAI ChatGPT",
                "prompt_summary": "Original synthetic editorial illustration.",
                "reference_assets": [],
                "disclosure": "AI-реконструкция"
            }
        }
        manifest = {"manifest_version": "test", "purpose": "test", "assets": [asset]}
        self.assertEqual([], avl.validate_manifest(manifest))
        asset["generation_metadata"]["disclosure"] = "Historical photograph"
        self.assertTrue(any("disclosure" in e for e in avl.validate_manifest(manifest)))

    def test_manifest_save_round_trips_atomically(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            manifest = {"manifest_version": "test", "assets": []}
            avl.save_manifest(path, manifest)
            self.assertEqual(manifest, avl.load_manifest(path))
            self.assertFalse(path.with_name(path.name + ".tmp").exists())

    def test_acquisition_gate_fails_closed_for_research_record(self):
        asset = {"asset_id": "HLA-AIMG-TEST-001", "asset_status": "candidate_rights_review"}
        with self.assertRaises(PermissionError):
            avl.acquisition_gate(asset)

    def test_rights_gate_fails_closed_for_research_record(self):
        asset = {"asset_id": "HLA-AIMG-TEST-001", "asset_status": "candidate_rights_review"}
        with self.assertRaises(PermissionError):
            avl.rights_gate(asset)

    def test_acquisition_gate_requires_owner_approved_acquisition(self):
        asset = {
            "rights_status": "cleared",
            "acquisition_status": "approved_to_acquire",
            "acquisition_allowed": True,
            "rights_evidence_ref": "permissions/test-grant.pdf",
            "source_page_url": "https://example.org/source",
            "original_file_url": "https://example.org/image.jpg",
            "license": "CC0 1.0",
            "attribution": "Test attribution"
        }
        avl.acquisition_gate(asset)
        asset["acquisition_allowed"] = False
        with self.assertRaises(PermissionError):
            avl.acquisition_gate(asset)

    def test_rights_gate_requires_all_explicit_permissions(self):
        asset = {
            "rights_status": "cleared",
            "acquisition_status": "acquired_verified",
            "derivatives_allowed": True,
            "processing_allowed": True,
            "rights_evidence_ref": "permissions/test-grant.pdf",
            "attribution": "Test portrait attribution",
            "license": "CC0 1.0",
            "source_page_url": "https://example.org/test-portrait"
        }
        avl.rights_gate(asset)
        asset["processing_allowed"] = False
        with self.assertRaises(PermissionError):
            avl.rights_gate(asset)
        asset["processing_allowed"] = True
        asset["attribution"] = None
        with self.assertRaises(PermissionError):
            avl.rights_gate(asset)

    def test_verify_and_process_preserve_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            original = root / "original.png"
            Image.new("RGB", (900, 600), "white").save(original)
            digest = hashlib.sha256(original.read_bytes()).hexdigest()
            before = original.read_bytes()
            asset = {
                "asset_id": "HLA-AIMG-TEST-001",
                "rights_status": "cleared",
                "acquisition_status": "acquired_verified",
                "derivatives_allowed": True,
                "processing_allowed": True,
                "rights_evidence_ref": "permissions/test-grant.pdf",
                "attribution": "Test portrait attribution",
                "license": "CC0 1.0",
                "source_page_url": "https://example.org/test-portrait",
                "creator": "Test Photographer",
                "original_sha256": digest
            }
            verified = avl.verify_asset(asset, original)
            self.assertEqual(digest, verified["sha256"])
            outputs = avl.process_asset(asset, original, root / "derivatives")
            self.assertEqual(2, len(outputs))
            self.assertEqual(before, original.read_bytes())
            for output in outputs:
                self.assertEqual(digest, output["input_sha256"])
                self.assertTrue(Path(output["path"]).is_file())
                with Image.open(output["path"]) as derivative:
                    exif = derivative.getexif()
                    self.assertEqual("Test Photographer", exif.get(315))
                    self.assertEqual("Test portrait attribution", exif.get(270))
                    self.assertEqual("CC0 1.0", exif.get(33432))


if __name__ == "__main__":
    unittest.main()
