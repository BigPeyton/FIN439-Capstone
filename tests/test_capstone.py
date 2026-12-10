import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import capstone


def run_default():
    return capstone.compare_position(closure_cost=100, weight_pct=1, loss_budget=75_000)


class CapstoneIntegration(unittest.TestCase):
    def test_default_reconciles_to_prior_projects(self):
        result = run_default()
        self.assertEqual(result["baseline_weights"], {"SGOV": .75, "SCHR": 0, "VTC": 0, "ACWI": .25})
        self.assertAlmostEqual(result["exit_value_usd_per_share"], .9682, places=4)
        expected_loss = 100_000 * (1 - .9682 / 61.96)
        self.assertAlmostEqual(result["incremental_loss_usd"], expected_loss, delta=.05)
        self.assertAlmostEqual(sum(result["paper_weights"].values()), 1)
        self.assertEqual(result["paper_weights"]["ACWI"], .24)
        self.assertEqual(result["live_weight"], 0)
        self.assertTrue(result["paper_action"].startswith("Defer"))

    def test_conflicting_archived_price_date_blocks_portfolio_recommendation(self):
        relative = Path("issuer/data/reported_financials.json")
        record = json.loads((capstone.ROOT / relative).read_text(encoding="utf-8"))
        record["market_price"]["date"] = "2026-09-11"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / relative
            target.parent.mkdir(parents=True)
            target.write_text(json.dumps(record), encoding="utf-8")
            with patch.object(capstone, "ROOT", root):
                with self.assertRaisesRegex(ValueError, "price and valuation dates must match"):
                    run_default()
