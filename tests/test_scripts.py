"""Unit tests for all 8 zero-dependency Brand OS Python scripts."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "brand-os" / "scripts"


def run_script(name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class TestBrandOSScripts(unittest.TestCase):
    def test_validate_brand_pack_pass_and_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "brand.yaml").write_text(
                "name: Demo\nbusiness_model: b2b_saas\nstage: seed\nconfidence: assumed\n",
                encoding="utf-8",
            )
            (d / "positioning.yaml").write_text(
                """schemaVersion: "1"
id: demo
name: Demo
version: 1
defaultLocale: en
sources:
  - id: src-1
    label: Interview notes
    status: approved
    expiresAt: "2030-01-01"
competitors:
  - id: comp-1
    name: Spreadsheet
    category: status_quo
pillars:
  - id: pil-1
    name: Speed
    sourceIds: [src-1]
    requirement:
      level: must
claims:
  - id: clm-1
    name: Setup under 10m
    kind: fact
    status: approved
    enforcement: warn
    sourceIds: [src-1]
    competitorId: comp-1
rules:
  - id: rul-1
    type: prohibited_language
    enforcement: block
""",
                encoding="utf-8",
            )
            (d / "facts.csv").write_text(
                "fact_id,claim,source,verified_date,confidence,clearance\nF1,Under 10m setup,src-1,2026-12-01,validated,public\n",
                encoding="utf-8",
            )
            ok = run_script("validate_brand_pack.py", str(d), "--json")
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
            self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

            # Introduce placeholder & bad source reference
            (d / "strategy.md").write_text("Vision: [INSERT VISION HERE]\n", encoding="utf-8")
            bad = run_script("validate_brand_pack.py", str(d), "--json")
            self.assertEqual(bad.returncode, 1)
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL")

            # Introduce absolute user path leak, broken artifact ref, and validate --as-of + extra schemas
            (d / "strategy.md").write_text("Run python3 /Users/alice/repo/script.py\n", encoding="utf-8")
            (d / "brand.yaml").write_text(
                "name: Demo\nbusiness_model: b2b_saas\nstage: seed\nconfidence: assumed\nartifacts:\n  missing: brand/nope.md\n",
                encoding="utf-8",
            )
            (d / "voice.yaml").write_text("brand: Demo\nconfidence: low\naxes:\n  funny_to_serious: 6\n", encoding="utf-8")
            (d / "writing-brief.json").write_text(json.dumps({"version": "1", "format": "invalid_fmt"}), encoding="utf-8")
            leak = run_script("validate_brand_pack.py", str(d), "--as-of", "2031-01-01", "--json")
            self.assertEqual(leak.returncode, 1)
            ldata = json.loads(leak.stdout)
            err_codes = {e["code"] for e in ldata["errors"]}
            warn_codes = {w["code"] for w in ldata["warnings"]}
            self.assertIn("local_path_leak", err_codes)
            self.assertIn("broken_artifact_ref", err_codes)
            self.assertIn("format", err_codes)
            self.assertIn("stale_evidence", warn_codes)
            self.assertIn("unregistered_artifact", warn_codes)
            self.assertIn("confidence", warn_codes)
            self.assertIn("voice_axis", warn_codes)

    def test_brand_lint_catches_slop_and_passes_clean(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            dirty = d / "dirty.md"
            dirty.write_text(
                "In today's fast-paced world, we delve into AI-powered solutions for everyone.\n"
                "It's not just a tool, it's a paradigm shift. Fast. Simple. Secure.\n",
                encoding="utf-8",
            )
            res = run_script("brand_lint.py", str(dirty), "--json")
            self.assertEqual(res.returncode, 1)
            data = json.loads(res.stdout)
            self.assertGreaterEqual(data["red_findings"], 3)
            self.assertTrue(data["scaffolding_words"])
            self.assertTrue(data["ai_slop_patterns"])
            self.assertTrue(data["vagueness_and_onlyness"])

            clean = d / "clean.md"
            clean.write_text(
                "Postgres teams outgrowing pgvector switch when recall drops under load. "
                "Benchmarks show 99.2% recall at 14ms p99 across 20M embeddings.\n",
                encoding="utf-8",
            )
            res_ok = run_script("brand_lint.py", str(clean), "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout)

            # Verify DON'T table column & lint-ignore skipping, no table-driven R16 false positives, and >35w warning
            nuanced = d / "nuanced.md"
            nuanced.write_text(
                "| Do | Don't |\n"
                "| :--- | :--- |\n"
                "| Ship clear specs. | Delve into seamless AI-powered synergy. |\n"
                "| Check recall. | Short. Punch. Line. |\n"
                "| Run tests. | More. Short. Words. |\n\n"
                "Quote here for audit reference only. <!-- lint-ignore -->\n\n"
                "This single prose sentence intentionally runs far past thirty five words so the deterministic linter emits a clear advisory finding with an exact line number instead of silently incrementing an unlocated counter in the rhythm summary line.\n",
                encoding="utf-8",
            )
            res_n = run_script("brand_lint.py", str(nuanced), "--json")
            self.assertEqual(res_n.returncode, 0, res_n.stdout)
            ndata = json.loads(res_n.stdout)
            self.assertEqual(ndata["red_findings"], 0)
            rules = {h["rule"] for h in ndata["ai_slop_patterns"]}
            self.assertNotIn("R16", rules)
            self.assertIn("R17", rules)

            # Verify --positioning catches blocked claims and --voice catches avoid_phrases on heading/table-only files + em-dash drift
            pos = d / "positioning.yaml"
            pos.write_text(
                "schemaVersion: '1'\nid: demo\nname: Demo\nversion: 1\ndefaultLocale: en\n"
                "claims:\n"
                "  - id: clm-block\n    name: Better than instant [PROOF REQUIRED]\n    kind: comparison\n    status: review_required\n    enforcement: block\n",
                encoding="utf-8",
            )
            voice = d / "voice.yaml"
            voice.write_text(
                "brand: Demo\navoid_phrases:\n  - secret sauce\nstylometry:\n  sentence_length_mean: 10.0\n  sentence_length_std: 4.0\n  emdash_per_1k: 0.0\n",
                encoding="utf-8",
            )
            contra = d / "contra.md"
            contra.write_text(
                "Our concentrate is better than instant every afternoon — crisp — cold — ready.\n",
                encoding="utf-8",
            )
            res_c = run_script("brand_lint.py", str(contra), "--positioning", str(pos), "--voice", str(voice), "--json")
            self.assertEqual(res_c.returncode, 1)
            cdata = json.loads(res_c.stdout)
            self.assertEqual(len(cdata["positioning_policy_drift"]), 1)
            self.assertEqual(cdata["positioning_policy_drift"][0]["claim_id"], "clm-block")
            self.assertIn("emdash_drift", {c["metric"] for c in cdata["voice_drift_cues"]})

            heading_only = d / "headings.md"
            heading_only.write_text("# Our Secret Sauce\n", encoding="utf-8")
            res_h = run_script("brand_lint.py", str(heading_only), "--voice", str(voice), "--json")
            self.assertEqual(res_h.returncode, 1)
            hdata = json.loads(res_h.stdout)
            self.assertIn("avoid_phrase", {c["metric"] for c in hdata["voice_drift_cues"]})

            # Verify Exact Quote / What we don't mean table columns are masked and tightened mean drift catches 16.5w vs 9.4w
            audit_tbl = d / "audit_tbl.md"
            audit_tbl.write_text(
                "| Surface | Exact Quote | What we don't mean |\n"
                "| :--- | :--- | :--- |\n"
                "| Hero | AI-powered synergy for everyone | Delve into seamless empowerment |\n\n"
                "Teams scaling past ten million in recurring revenue need clean pipeline routing across regional sales territories and partner channels every quarter.\n",
                encoding="utf-8",
            )
            res_a = run_script("brand_lint.py", str(audit_tbl), "--voice", str(voice), "--json")
            self.assertEqual(res_a.returncode, 0, res_a.stdout)
            adata = json.loads(res_a.stdout)
            self.assertEqual(adata["red_findings"], 0)
            self.assertIn("sentence_length_mean", {c["metric"] for c in adata["voice_drift_cues"]})

    def test_analyze_voice_samples(self) -> None:
        samples = ROOT / "evals" / "fixtures" / "northstar-ops" / "samples"
        res = run_script("analyze_voice_samples.py", str(samples), "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertGreaterEqual(data["sample_count"], 2)
        self.assertIn("sentence_length_mean", data["stylometry"])

    def test_cep_metrics(self) -> None:
        csv_path = ROOT / "evals" / "fixtures" / "kora-roast" / "survey-ceps.csv"
        res = run_script("cep_metrics.py", str(csv_path), "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertGreater(data["respondents"], 0)
        self.assertTrue(data["low_sample_warning"])
        self.assertTrue(data["brands"])

    def test_brand_health_score(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "scores.json"
            f.write_text(
                json.dumps(
                    {
                        "bsi": {"clarity": 4, "differentiation": 5, "trust": 6, "awareness": "unverified", "preference": None},
                        "invisibility": {"messaging": 8, "visual": 10, "strategy": 9},
                        "foundation": {
                            "positioning_clarity": 12,
                            "messaging_consistency": 10,
                            "market_perception": 15,
                            "differentiation_defensibility": 11,
                        },
                    }
                ),
                encoding="utf-8",
            )
            res = run_script("brand_health_score.py", str(f), "--json")
            self.assertEqual(res.returncode, 0, res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["bsi"]["fix_first"], "clarity")
            self.assertEqual(data["bsi"]["measured_count"], 3)
            self.assertEqual(data["bsi"]["unverified_dimensions"], ["awareness", "preference"])
            self.assertEqual(data["bsi"]["score"], 5.0)
            self.assertEqual(data["invisibility"]["score"], 27.0)
            self.assertEqual(data["foundation"]["score"], 48.0)

    def test_ingest_brand(self) -> None:
        fixture = ROOT / "evals" / "fixtures" / "northstar-ops"
        res = run_script("ingest_brand.py", str(fixture), "--json")
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertGreaterEqual(data["files_scanned"], 2)

    def test_tokens_contrast_and_compile(self) -> None:
        tpl = ROOT / "skills" / "brand-visual-identity" / "references" / "w3c-tokens-template.json"
        if not tpl.exists():
            # Create minimal temp tokens if visual template isn't written yet
            with tempfile.TemporaryDirectory() as td:
                tp = Path(td) / "tokens.json"
                tp.write_text(
                    json.dumps(
                        {
                            "color": {
                                "semantic": {
                                    "ground": {"$value": "#f8fafc", "$type": "color"},
                                    "ink": {"$value": "#0f172a", "$type": "color"},
                                    "accent": {"$value": "#0f766e", "$type": "color"},
                                    "accentInk": {"$value": "#ffffff", "$type": "color"},
                                    "surface": {"$value": "#ffffff", "$type": "color"},
                                }
                            },
                            "$extensions": {
                                "brand-os": {
                                    "brandName": "TestBrand",
                                    "contrastPairs": [
                                        {"name": "body", "fg": "{color.semantic.ink}", "bg": "{color.semantic.ground}", "minRatio": 4.5},
                                        {"name": "button", "fg": "{color.semantic.accentInk}", "bg": "{color.semantic.accent}", "minRatio": 4.5},
                                    ],
                                }
                            },
                        }
                    ),
                    encoding="utf-8",
                )
                c = run_script("check_tokens_contrast.py", str(tp), "--json")
                self.assertEqual(c.returncode, 0, c.stdout + c.stderr)
                b = run_script("build_brand_tokens.py", str(tp), "--out-dir", td)
                self.assertEqual(b.returncode, 0, b.stdout + b.stderr)
                self.assertTrue((Path(td) / "tokens.css").exists())
                self.assertTrue((Path(td) / "DESIGN.md").exists())
                self.assertTrue((Path(td) / "specimen.html").exists())
        else:
            with tempfile.TemporaryDirectory() as td:
                c = run_script("check_tokens_contrast.py", str(tpl), "--json")
                self.assertEqual(c.returncode, 0, c.stdout + c.stderr)
                b = run_script("build_brand_tokens.py", str(tpl), "--out-dir", td)
                self.assertEqual(b.returncode, 0, b.stdout + b.stderr)

    def test_check_skill_paths_guard(self) -> None:
        guard = ROOT / "scripts" / "check_skill_paths.py"
        ok = subprocess.run([sys.executable, str(guard)], capture_output=True, text=True, check=False)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "skills" / "brand-os" / "scripts").mkdir(parents=True)
            (d / "skills" / "brand-os" / "scripts" / "real.py").write_text("", encoding="utf-8")
            (d / "skills" / "brand-voice").mkdir(parents=True)
            (d / "skills" / "brand-voice" / "SKILL.md").write_text(
                "Run python3 skills/brand-os/scripts/real.py\n"
                "Run python3 ../brand-os/scripts/missing.py\n",
                encoding="utf-8",
            )
            bad = subprocess.run([sys.executable, str(guard), "--root", str(d)], capture_output=True, text=True, check=False)
            self.assertEqual(bad.returncode, 1)
            self.assertIn("skills/brand-os/", bad.stderr)
            self.assertIn("missing.py", bad.stderr)


if __name__ == "__main__":
    unittest.main()
