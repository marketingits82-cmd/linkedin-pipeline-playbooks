"""Tests for shared/scripts/validate.py."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from helpers import DATA, FIXTURES, SCRIPTS

import validate  # noqa: E402

SCRIPT = os.path.join(SCRIPTS, "validate.py")
FIX = os.path.join(FIXTURES, "validate")
EXAMPLE_PROFILE = os.path.join(DATA, "profile.example.json")
SEE_MORE_LIMITS = os.path.join(FIX, "limits-with-see-more.json")


def read(name):
    with open(os.path.join(FIX, name), encoding="utf-8") as handle:
        return handle.read()


def run(fields, lang="all", profile=False, key_phrase=None, limits=None):
    rules = validate.load_rules(limits_path=limits)
    return validate.run(fields, rules, lang, profile_path=profile or None, use_profile=bool(profile), key_phrase=key_phrase)


def checks(result, check, severity=None):
    return [i for i in result["issues"] if i["check"] == check and (severity is None or i["severity"] == severity)]


class CleanTextTest(unittest.TestCase):
    def test_clean_english_post(self):
        result = run([("post", read("clean-post-en.txt"))])
        self.assertTrue(result["ok"])
        self.assertEqual(result["issues"], [])

    def test_clean_spanish_post(self):
        result = run([("post", read("clean-post-es.txt"))])
        self.assertEqual(result["issues"], [])

    def test_clean_post_with_profile(self):
        result = run([("post", read("clean-post-en.txt"))], profile=EXAMPLE_PROFILE)
        self.assertEqual(result["issues"], [])
        self.assertIn("checked against", result["proof_check"])

    def test_cli_clean_exit_zero(self):
        proc = subprocess.run([sys.executable, SCRIPT, "--field", "post", "--file", os.path.join(FIX, "clean-post-en.txt"),
                               "--no-profile", "--json"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["issues"], [])
        self.assertEqual(data["counts"], {"error": 0, "warning": 0, "info": 0})


class LimitTest(unittest.TestCase):
    def test_over_limit_is_an_error(self):
        result = run([("connection_note_basic", "a" * 201)])
        found = checks(result, "limit", "error")
        self.assertEqual(len(found), 1)
        self.assertIn("Cut 1 character.", found[0]["suggestion"])
        self.assertFalse(result["ok"])

    def test_at_limit_passes(self):
        result = run([("connection_note_basic", "a" * 200)])
        self.assertEqual(result["issues"], [])

    def test_spaces_and_line_breaks_count(self):
        result = run([("connection_note_basic", "a b\r\nc")])
        self.assertEqual(result["fields"][0]["characters"], 5)

    def test_emoji_counted_the_browser_way(self):
        text = "a" * 199 + "\U0001F600"
        result = run([("connection_note_basic", text)])
        report = result["fields"][0]
        self.assertEqual((report["characters"], report["utf16_units"]), (200, 201))
        self.assertEqual(len(checks(result, "limit", "error")), 1)

    def test_to_verify_gives_a_warning(self):
        result = run([("profile_headline", "I help finance teams close in five days.")])
        self.assertEqual([i["severity"] for i in checks(result, "limit")], ["warning"])
        self.assertTrue(result["ok"])

    def test_null_max_skips_length(self):
        result = run([("featured_title", "x" * 5000)])
        self.assertEqual(checks(result, "limit", "error"), [])
        self.assertTrue(any(i["severity"] == "info" for i in checks(result, "limit")))

    def test_items_field(self):
        result = run([("company_page_specialties", ["term %d" % i for i in range(21)])])
        self.assertEqual(len(checks(result, "limit", "error")), 1)
        result = run([("company_page_specialties", "close\nreconciliation\n")])
        self.assertEqual(result["fields"][0]["items"], 2)
        self.assertTrue(result["ok"])

    def test_items_are_checked_for_content(self):
        result = run([("company_page_specialties", ["world-class consulting", "audit readiness"])])
        found = checks(result, "banned_phrase")
        self.assertEqual(found[0]["field"], "company_page_specialties.0")

    def test_choice_field(self):
        self.assertEqual(run([("company_page_cta_button", "Request demo")])["issues"], [])
        result = run([("company_page_cta_button", "Click here")])
        self.assertEqual([i["severity"] for i in result["issues"]], ["warning"])

    def test_multi_field_input(self):
        with open(os.path.join(FIX, "fields.json"), encoding="utf-8") as handle:
            fields = list(json.load(handle).items())
        result = run(fields)
        self.assertTrue(result["ok"])
        self.assertEqual([r["field"] for r in result["fields"]], [f for f, _ in fields])

    def test_unknown_field_is_invalid_input(self):
        with self.assertRaises(validate.InputError):
            run([("headline", "x")])

    def test_no_field_skips_length(self):
        result = run([(None, "x" * 10000)])
        self.assertEqual(result["issues"], [])


class SeeMoreTest(unittest.TestCase):
    def test_skipped_without_a_reference_value(self):
        result = run([("post", "A" * 500 + ".")])
        self.assertEqual(checks(result, "see_more"), [])
        self.assertTrue(result["fields"][0]["see_more"].startswith("skipped"))

    def test_first_sentence_after_the_cut(self):
        text = "This opening sentence keeps going and going and going well past the visible cut. Then more."
        result = run([("post", text)], limits=SEE_MORE_LIMITS)
        self.assertEqual(len(checks(result, "see_more", "warning")), 1)

    def test_first_sentence_before_the_cut(self):
        result = run([("profile_about", "Month end should be boring.\nThe rest can be long " + "x" * 200)],
                     limits=SEE_MORE_LIMITS)
        self.assertEqual(checks(result, "see_more"), [])
        self.assertEqual(result["fields"][0]["see_more"], "checked")

    def test_key_phrase(self):
        text = "Short opener. " + "y" * 100 + " five-day close"
        self.assertEqual(len(checks(run([("post", text)], key_phrase="five-day close", limits=SEE_MORE_LIMITS), "see_more")), 1)
        self.assertEqual(checks(run([("post", text)], key_phrase="short opener", limits=SEE_MORE_LIMITS), "see_more"), [])

    def test_not_applicable_to_other_fields(self):
        result = run([("comment", "x" * 500)])
        self.assertEqual(result["fields"][0]["see_more"], "not applicable")


class BannedPhraseTest(unittest.TestCase):
    def test_english(self):
        result = run([("post", read("flawed-post-en.txt"))])
        found = checks(result, "banned_phrase")
        self.assertEqual([i["rule"] for i in found], ["en-world-class"])
        self.assertEqual(found[0]["severity"], "error")
        self.assertTrue(found[0]["suggestion"])
        self.assertEqual((found[0]["position"]["line"], found[0]["position"]["column"]), (1, 10))
        self.assertEqual(found[0]["match"], "world-class")

    def test_spanish_with_exception(self):
        result = run([("post", read("flawed-post-es.txt"))])
        rules = sorted(i["rule"] for i in checks(result, "banned_phrase"))
        self.assertEqual(rules, ["es-lider-en", "es-soluciones-360"])
        matched = [i["match"] for i in checks(result, "banned_phrase")]
        self.assertNotIn("líder de equipo", " ".join(matched))

    def test_language_filter(self):
        text = read("flawed-post-es.txt")
        self.assertEqual(checks(run([("post", text)], lang="en"), "banned_phrase"), [])
        self.assertTrue(checks(run([("post", text)], lang="es"), "banned_phrase"))
        with self.assertRaises(validate.InputError):
            run([("post", text)], lang="fr")

    def test_job_title_not_flagged(self):
        result = run([("post", "I am a Team Leader at a logistics company.")])
        self.assertEqual(checks(result, "banned_phrase"), [])


class MarkerTest(unittest.TestCase):
    def test_blocking_markers_are_errors(self):
        result = run([("post", "Cut close time by [PROOF NEEDED]. Quote: [PERMISSION NEEDED]")])
        self.assertEqual([i["severity"] for i in checks(result, "marker")], ["error", "error"])
        self.assertFalse(result["ok"])

    def test_non_blocking_marker_is_info(self):
        result = run([("post", "A logistics company [ANONYMIZED] cut its close in half.")])
        self.assertEqual([i["severity"] for i in checks(result, "marker")], ["info"])
        self.assertTrue(result["ok"])

    def test_unknown_marker_and_slot(self):
        result = run([("post", "Ask [CONFIRM] about it. Hi [first name], see [this guide](https://example.com).")])
        found = checks(result, "marker")
        self.assertEqual([i["match"] for i in found], ["[CONFIRM]", "[first name]"])
        self.assertTrue(all(i["severity"] == "error" for i in found))

    def test_spanish_marker(self):
        result = run([("post", read("flawed-post-es.txt"))])
        self.assertEqual([i["match"] for i in checks(result, "marker")], ["[DETAIL NEEDED]"])

    def test_every_canonical_marker_is_known(self):
        markers = validate.load_rules()["markers"]
        text = " ".join(m["marker"] for m in markers)
        found = checks(run([(None, text)]), "marker")
        self.assertFalse(any("Unknown" in i["message"] for i in found))


class ProofTest(unittest.TestCase):
    def test_skipped_without_profile(self):
        result = run([("post", "We cut close time by 63%.")])
        self.assertEqual(checks(result, "unverified_proof"), [])
        self.assertIn("skipped", result["proof_check"])

    def test_unverified_numbers_and_names_en(self):
        result = run([("post", read("flawed-post-en.txt"))], profile=EXAMPLE_PROFILE)
        found = checks(result, "unverified_proof")
        self.assertEqual([i["match"] for i in found], ["63%", "Harbor Mint"])
        self.assertTrue(all(i["severity"] == "warning" for i in found))

    def test_unverified_numbers_and_names_es(self):
        result = run([("post", read("flawed-post-es.txt"))], profile=EXAMPLE_PROFILE)
        matches = [i["match"] for i in checks(result, "unverified_proof")]
        self.assertIn("63%", matches)
        self.assertIn("Grupo Andino Norte", matches)

    def test_verified_proof_passes(self):
        text = ("Northwind Parcel (fictional) cut its close from 12 to 5 business days. "
                "We work with Northwind Parcel every month. Book a 20-minute close diagnostic.")
        result = run([("post", text)], profile=EXAMPLE_PROFILE)
        self.assertEqual(checks(result, "unverified_proof"), [])

    def test_percent_is_not_the_same_claim_as_a_count(self):
        result = run([("post", "Teams save 40% of their time.")], profile=EXAMPLE_PROFILE)
        self.assertEqual([i["match"] for i in checks(result, "unverified_proof")], ["40%"])
        result = run([("post", "Teams save 40 hours a month.")], profile=EXAMPLE_PROFILE)
        self.assertEqual(checks(result, "unverified_proof"), [])

    def test_years_small_numbers_and_lists_are_ignored(self):
        text = "Since 2019 we ship 3 releases a year.\n1. Map entities\n2) Reconcile nightly"
        self.assertEqual(checks(run([("post", text)], profile=EXAMPLE_PROFILE), "unverified_proof"), [])

    def test_private_proof_is_flagged(self):
        tmp = tempfile.mkdtemp()
        try:
            path = os.path.join(tmp, "profile.json")
            with open(path, "w", encoding="utf-8") as handle:
                json.dump({"schema_version": 1, "proof": [{"claim": "Saved 37 hours a month", "type": "metric",
                                                         "source": "CRM", "permission": "private"}]}, handle)
            found = checks(run([("post", "We saved 37 hours a month.")], profile=path), "unverified_proof")
            self.assertEqual(len(found), 1)
            self.assertIn("private", found[0]["message"])
        finally:
            shutil.rmtree(tmp)

    def test_profile_lookup_order(self):
        tmp = tempfile.mkdtemp()
        try:
            cwd_profile = os.path.join(tmp, "linkedin-profile.json")
            with open(cwd_profile, "w", encoding="utf-8") as handle:
                handle.write("{}")
            self.assertEqual(validate.locate_profile(env={}, cwd=tmp, home=os.path.join(tmp, "nohome")), cwd_profile)
            self.assertIsNone(validate.locate_profile(env={"LINKEDIN_PROFILE": os.path.join(tmp, "missing.json")}, cwd=tmp))
            self.assertIsNone(validate.locate_profile(env={}, cwd=os.path.join(tmp, "x"), home=os.path.join(tmp, "y")))
        finally:
            shutil.rmtree(tmp)


class CliTest(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run([sys.executable, SCRIPT] + list(args), capture_output=True, text=True)

    def test_errors_exit_one(self):
        proc = self.cli("--field", "post", "--file", os.path.join(FIX, "flawed-post-en.txt"), "--no-profile")
        self.assertEqual(proc.returncode, 1)
        self.assertIn("world-class", proc.stdout)

    def test_input_json(self):
        proc = self.cli("--input", os.path.join(FIX, "fields.json"), "--no-profile", "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(len(json.loads(proc.stdout)["fields"]), 4)

    def test_invalid_input_exit_two(self):
        self.assertEqual(self.cli("--field", "nope", "--text", "x").returncode, 2)
        self.assertEqual(self.cli("--file", os.path.join(FIX, "missing.txt")).returncode, 2)
        self.assertEqual(self.cli("--input", os.path.join(FIX, "clean-post-en.txt")).returncode, 2)
        self.assertEqual(self.cli("--input", os.path.join(FIX, "fields.json"), "--field", "post").returncode, 2)

    def test_stdin(self):
        proc = subprocess.run([sys.executable, SCRIPT, "--field", "comment", "--file", "-", "--no-profile"],
                              input="Great point about intercompany.", capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)


if __name__ == "__main__":
    unittest.main()
