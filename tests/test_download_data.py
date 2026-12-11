import csv
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

from src import download_data


class DownloadDataTests(unittest.TestCase):
    def test_pagination_counts_csv_records_instead_of_lines(self):
        with tempfile.TemporaryDirectory() as folder:
            raw = Path(folder)
            responses = ['id,notes\n1,"first\nsecond"\n2,plain\n',
                         'id,notes\n3,last\n', 'id,notes\n']
            with patch.object(download_data.config, "RAW_DIR", raw), patch.object(
                download_data, "_fetch", side_effect=responses
            ) as fetch:
                download_data.download("facades")

            queries = (urllib.parse.urlsplit(call.args[0]).query
                       for call in fetch.call_args_list)
            offsets = [urllib.parse.parse_qs(query)["$offset"][0] for query in queries]
            self.assertEqual(offsets, ["0", "2", "3"])
            with (raw / "facades.csv").open(newline="") as out:
                self.assertEqual(list(csv.reader(out)), [
                    ["id", "notes"], ["1", "first\nsecond"], ["2", "plain"], ["3", "last"],
                ])

    def test_failure_preserves_previous_export(self):
        with tempfile.TemporaryDirectory() as folder:
            raw = Path(folder)
            existing = raw / "facades.csv"
            existing.write_text("id,notes\n1,previous\n")
            with patch.object(download_data.config, "RAW_DIR", raw), patch.object(
                download_data, "_fetch",
                side_effect=["id,notes\n1,replacement\n", ConnectionError("interrupted")],
            ):
                with self.assertRaises(ConnectionError):
                    download_data.download("facades")
            self.assertEqual(existing.read_text(), "id,notes\n1,previous\n")
