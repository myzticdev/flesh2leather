"""Regression checks for version-specific recipe validation."""
import json
from pathlib import Path
import unittest

from build import check_pack, check_recipe


class LegacyRecipeTests(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).resolve().parents[1] / 'src'
        self.recipe = json.loads((source / '1.13.x/data/flesh2leather/recipes/'
                                 'rotten_flesh_to_leather.json').read_text())

    def test_plain_serializer_in_1_13(self):
        check_recipe(self.recipe, 4, False, legacy_1_13=True)

    def test_namespaced_serializer_rejected_in_1_13(self):
        self.recipe['type'] = 'minecraft:smelting'
        with self.assertRaises(ValueError):
            check_recipe(self.recipe, 4, False, legacy_1_13=True)

    def test_same_pack_format_does_not_mean_same_serializer(self):
        with self.assertRaises(ValueError):
            check_recipe(self.recipe, 4, False)
        self.recipe['type'] = 'minecraft:smelting'
        check_recipe(self.recipe, 4, False)


class SnapshotPackTests(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).resolve().parents[1] / 'src'
        targets = json.loads((source / 'targets.json').read_text(encoding='utf-8-sig'))
        self.target = next(target for target in targets if 'snapshot_formats' in target)
        pack = source / self.target['range']
        self.files = {path.relative_to(pack).as_posix(): path.read_bytes()
                      for path in pack.rglob('*') if path.is_file()}
        self.files['pack.png'] = (source / 'pack.png').read_bytes()

    def change_metadata(self, key, value):
        metadata = json.loads(self.files['pack.mcmeta'])
        metadata['pack'][key] = value
        self.files['pack.mcmeta'] = json.dumps(metadata).encode()

    def test_current_snapshot_pack(self):
        self.assertEqual(self.target['snapshot_formats']['26.4-snapshot-2'], [122, 1])
        check_pack(self.files, self.target)

    def test_future_minor_version_not_claimed(self):
        self.change_metadata('max_format', [124, 1])
        with self.assertRaises(ValueError):
            check_pack(self.files, self.target)

    def test_open_ended_minor_version_not_claimed(self):
        self.change_metadata('max_format', 124)
        with self.assertRaises(ValueError):
            check_pack(self.files, self.target)

    def test_first_snapshot_not_excluded(self):
        self.change_metadata('min_format', [122, 1])
        with self.assertRaises(ValueError):
            check_pack(self.files, self.target)

    def test_obsolete_metadata_rejected(self):
        self.change_metadata('supported_formats', [122, 124])
        with self.assertRaises(ValueError):
            check_pack(self.files, self.target)

    def test_snapshot_smoker_uses_current_cooking_time(self):
        path = 'data/flesh2leather/recipe/rotten_flesh_to_leather_smoking.json'
        recipe = json.loads(self.files[path])
        recipe['cookingtime'] = 100
        self.files[path] = json.dumps(recipe).encode()
        with self.assertRaises(ValueError):
            check_pack(self.files, self.target)


if __name__ == '__main__':
    unittest.main()
