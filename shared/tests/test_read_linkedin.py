import io
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from helpers import DATA, FIXTURES

import read_linkedin

EXPORTS = os.path.join(FIXTURES, "exports")


def fixture(name):
    return os.path.join(EXPORTS, name)


class ConnectionsTest(unittest.TestCase):
    def test_header_after_note_lines(self):
        data = read_linkedin.read_connections(fixture("connections.csv"))
        self.assertEqual(data["header_line"], 4)
        self.assertEqual(data["count"], 3)
        first = data["records"][0]
        self.assertEqual(first["first_name"], "Ana")
        self.assertEqual(first["last_name"], "Torres")
        self.assertEqual(first["full_name"], "Ana Torres")
        self.assertEqual(first["profile_url"], "https://linkedin.example.com/in/ana-torres")
        self.assertIsNone(first["email"])
        self.assertEqual(first["connected_on"], "2024-03-05")
        self.assertEqual(first["id"], "connection-0001")
        self.assertEqual(first["subject"], "Ana Torres, Controller at Lumen Ledger (fictional)")

    def test_commas_inside_fields(self):
        data = read_linkedin.read_connections(fixture("connections.csv"))
        self.assertEqual(data["records"][1]["title"], "VP Finance, North America")
        self.assertEqual(data["records"][1]["email"], "ben@northwind.example.com")

    def test_bom_reordered_columns_empty_rows_and_crlf(self):
        data = read_linkedin.read_connections(fixture("connections-bom-reordered.csv"))
        self.assertEqual(data["header_line"], 1)
        self.assertEqual(data["count"], 3)
        self.assertEqual(data["skipped_empty_rows"], 3)
        diego, maria, sam = data["records"]
        self.assertEqual((diego["first_name"], diego["last_name"]), ("Diego", "Ruiz"))
        self.assertEqual(diego["company"], "Acme Widgets, Inc. (fictional)")
        self.assertEqual(diego["connected_on"], "2025-02-12")
        self.assertEqual(maria["full_name"], "María José Núñez")
        self.assertEqual(maria["title"], "Directora de Finanzas, LATAM")
        self.assertEqual(sam["connected_on"], "sometime last year")
        self.assertTrue(any("could not read date" in w for w in data["warnings"]))

    def test_not_a_connections_file(self):
        with self.assertRaises(read_linkedin.InputError) as ctx:
            read_linkedin.read_connections(fixture("leads-renamed-columns.csv"))
        self.assertIn("First Name", str(ctx.exception))

    def test_missing_file_and_non_utf8(self):
        with self.assertRaises(read_linkedin.InputError):
            read_linkedin.read_connections(fixture("does-not-exist.csv"))
        tmp = tempfile.mkdtemp()
        try:
            path = os.path.join(tmp, "latin1.csv")
            with open(path, "wb") as handle:
                handle.write("First Name,Last Name\nJosé,Pérez\n".encode("latin-1"))
            with self.assertRaises(read_linkedin.InputError) as ctx:
                read_linkedin.read_connections(path)
            self.assertIn("UTF-8", str(ctx.exception))
        finally:
            shutil.rmtree(tmp)


class LeadsTest(unittest.TestCase):
    def test_clay_map_by_name(self):
        data = read_linkedin.read_leads(fixture("leads-clay.csv"), "clay")
        self.assertEqual(data["count"], 3)
        self.assertEqual(data["skipped_empty_rows"], 1)
        dana = data["records"][0]
        self.assertEqual((dana["first_name"], dana["last_name"]), ("Dana", "Reyes"))
        self.assertEqual(dana["company"], "Northwind Parcel, LLC (fictional)")
        self.assertEqual(dana["company_size"], "51-200")
        self.assertEqual(dana["id"], "lead-0001")
        fatima = data["records"][2]
        self.assertEqual((fatima["first_name"], fatima["last_name"]), ("Fatima", "Zahra Benali"))
        self.assertIsNone(fatima["profile_url"])

    def test_sales_navigator_map_by_path(self):
        path = os.path.join(DATA, "lead-maps", "sales-navigator.json")
        data = read_linkedin.read_leads(fixture("leads-sales-navigator.csv"), path)
        grace = data["records"][0]
        self.assertEqual(grace["title"], "Controller")
        self.assertEqual(grace["location"], "Austin, Texas")
        self.assertEqual(data["map"]["name"], "Sales Navigator lead list (example)")

    def test_renamed_required_column_is_a_clear_error(self):
        with self.assertRaises(read_linkedin.InputError) as ctx:
            read_linkedin.read_leads(fixture("leads-renamed-columns.csv"), "clay")
        message = str(ctx.exception)
        self.assertIn("Job Title", message)
        self.assertIn("'Role'", message)

    def test_example_maps_are_valid(self):
        folder = os.path.join(DATA, "lead-maps")
        names = sorted(os.listdir(folder))
        self.assertGreaterEqual(len(names), 3)
        for name in names:
            with self.subTest(map=name):
                mapping = read_linkedin.load_map(os.path.join(folder, name))
                self.assertTrue(mapping["name"])

    def test_bad_maps(self):
        tmp = tempfile.mkdtemp()
        try:
            cases = [
                {"columns": {}},
                {"columns": {"favourite_color": ["Color"]}},
                {"columns": {"title": ["Title"]}},
                {"columns": {"full_name": ["Name"]}, "required": ["title"]},
                {"columns": {"full_name": []}},
            ]
            for index, case in enumerate(cases):
                path = os.path.join(tmp, "map%d.json" % index)
                with open(path, "w") as handle:
                    json.dump(case, handle)
                with self.subTest(case=case):
                    with self.assertRaises(read_linkedin.InputError):
                        read_linkedin.load_map(path)
            with self.assertRaises(read_linkedin.InputError):
                read_linkedin.load_map("no-such-map")
        finally:
            shutil.rmtree(tmp)


class CommandLineTest(unittest.TestCase):
    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = read_linkedin.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_json_output_feeds_score_subjects(self):
        code, out, _ = self.cli("connections", fixture("connections.csv"), "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["kind"], "connections")
        self.assertTrue(all(r["subject"] and r["id"] for r in data["records"]))

    def test_text_output_and_errors(self):
        code, out, _ = self.cli("leads", fixture("leads-clay.csv"), "--map", "clay")
        self.assertEqual(code, 0)
        self.assertIn("| lead-0001 | Dana Reyes |", out)
        self.assertEqual(self.cli("leads", fixture("leads-renamed-columns.csv"), "--map", "clay")[0], 2)
        self.assertEqual(self.cli("connections", fixture("missing.csv"))[0], 2)
        self.assertEqual(self.cli()[0], 2)


if __name__ == "__main__":
    unittest.main()
