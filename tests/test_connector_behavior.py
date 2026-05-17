import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "scene_to_visio.py"
SPEC = importlib.util.spec_from_file_location("scene_to_visio", MODULE_PATH)
scene_to_visio = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(scene_to_visio)


class ConnectorBehaviorTests(unittest.TestCase):
    def test_dynamic_connector_prefers_visio_connector(self) -> None:
        edge = {"type": "dynamic_connector", "from": "a:right", "to": "b:left"}

        self.assertTrue(scene_to_visio.should_use_dynamic_connector(edge))

    def test_arrow_connector_with_explicit_points_stays_manual(self) -> None:
        edge = {
            "type": "arrow_connector",
            "from": "a:right",
            "to": "b:left",
            "points": [[4.0, 1.0], [4.0, 3.0]],
        }

        self.assertFalse(scene_to_visio.should_use_dynamic_connector(edge))

    def test_line_segment_never_upgrades_to_dynamic_connector(self) -> None:
        edge = {
            "type": "line_segment",
            "from_point": [1.0, 1.0],
            "to_point": [3.0, 1.0],
        }

        self.assertFalse(scene_to_visio.should_use_dynamic_connector(edge))


if __name__ == "__main__":
    unittest.main()
