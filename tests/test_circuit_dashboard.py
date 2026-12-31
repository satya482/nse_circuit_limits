import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import main

HEADER = "SR. NO,EFFECTIVE DATE,SYMBOL,SECURITY NAME,FROM,TO\n"
ROW = "1,30-DEC-2026,TEST1,Test Company,5,10\n"


class CircuitDashboardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        old = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, old)
        for filename in ("NSE_Circuit_Limits.md", "index.html"):
            Path(filename).write_text("last known good", encoding="utf-8")

    def check_unchanged(self):
        for filename in ("NSE_Circuit_Limits.md", "index.html"):
            self.assertEqual(Path(filename).read_text(encoding="utf-8"), "last known good")

    @staticmethod
    def watchlist_response(content):
        response = Mock()
        response.text = f'<meta property="og:description" content="{content}">'
        return response

    def test_bare_and_prefixed_symbols(self):
        with patch.object(main.requests, "get", return_value=self.watchlist_response("TEST1, NSE:TEST2, BSE:XYZ")):
            self.assertEqual(main.get_tv_watchlist("https://example.test"), {"TEST1", "TEST2"})

    def test_invalid_watchlist_keeps_reports(self):
        for content in ("", "This is a generic page", "BSE:XYZ"):
            with self.subTest(content=content), patch.object(main.requests, "get", return_value=self.watchlist_response(content)), patch.object(main, "fetch_nse_data") as fetch:
                with self.assertRaises(ValueError):
                    main.main()
                fetch.assert_not_called()
                self.check_unchanged()

    def test_fetch_failure_keeps_reports(self):
        with patch.object(main, "get_tv_watchlist", return_value={"TEST1"}), patch.object(main, "fetch_nse_data", return_value=False):
            with self.assertRaises(RuntimeError):
                main.main()
        self.check_unchanged()

    def test_invalid_csv_keeps_reports(self):
        for content in ("<html>Access denied</html>", HEADER, HEADER + "1,30-DEC-2026,TEST1,Test Company,5\n", HEADER + ROW + "malformed\n"):
            with self.subTest(content=content):
                Path("nse.csv").write_text(content, encoding="utf-8")
                with patch.object(main, "get_tv_watchlist", return_value={"TEST1"}), patch.object(main, "fetch_nse_data", return_value=True):
                    with self.assertRaises(ValueError):
                        main.main()
                self.check_unchanged()

    def test_valid_matches_and_zero_matches(self):
        Path("nse.csv").write_text(HEADER + ROW, encoding="utf-8")
        for symbols, expected in [({"TEST1"}, True), ({"OTHER"}, False)]:
            with self.subTest(symbols=symbols), patch.object(main, "get_tv_watchlist", return_value=symbols), patch.object(main, "fetch_nse_data", return_value=True):
                main.main()
                md = Path("NSE_Circuit_Limits.md").read_text(encoding="utf-8")
                html = Path("index.html").read_text(encoding="utf-8")
                self.assertIn("SEBI registered", md)
                self.assertIn("SEBI registered", html)
                self.assertNotIn("{SEBI_HTML_FOOTER}", html)
                self.assertEqual("TEST1" in md, expected)
                self.assertEqual("No Recent Changes" in html, not expected)
                self.assertEqual('data-symbol="TEST1"' in html, expected)


if __name__ == "__main__":
    unittest.main()
