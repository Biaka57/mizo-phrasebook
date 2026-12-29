import json
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from app import PAIRS, search, ThreadingHTTPServer, Handler


class SearchTests(unittest.TestCase):
    def test_data(self):
        self.assertTrue(PAIRS)
        self.assertEqual(len(PAIRS), len(set(map(tuple, PAIRS))))
        for mz, en in PAIRS:
            self.assertTrue(mz.strip() and en.strip())

    def test_normalized_entries(self):
        import unicodedata
        for pair in PAIRS:
            for value in pair:
                self.assertEqual(value, " ".join(value.split()))
                self.assertTrue(unicodedata.is_normalized("NFC", value))

    def test_lookup_every_entry(self):
        for mz, en in PAIRS:
            for query in (mz, en):
                with self.subTest(query=query):
                    self.assertIn({"mizo": mz, "english": en}, search(query))

    def test_english(self):
        self.assertIn("Chibai", [r["mizo"] for r in search(" HELLO ")])

    def test_unicode(self):
        self.assertTrue(search("tunge"))
        self.assertEqual(search("TÛNGE"), search("tunge"))
        self.assertEqual(search("ṭha"), search("tha"))
        self.assertEqual(search("t\u0323ha"), search("tha"))

    def test_empty(self):
        self.assertEqual(len(search("")), len(PAIRS))
        self.assertEqual(search("???"), [])
        self.assertEqual(search("xyzxyz"), [])

    def test_http(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            base = "http://127.0.0.1:%s" % server.server_port
            try:
                with urlopen(base + "/phrases.json") as res:
                    self.assertEqual(json.load(res), PAIRS)
                with urlopen(base + "/api/search?q=%E1%B9%ADha") as res:
                    self.assertEqual(json.load(res), search("ṭha"))
                with urlopen(base) as res:
                    self.assertIn(b"Chibai", res.read())
                with self.assertRaises(HTTPError) as err:
                    urlopen(base + "/missing")
                self.assertEqual(err.exception.code, 404)
            finally:
                server.shutdown()
                worker.join()
