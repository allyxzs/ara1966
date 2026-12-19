import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from pasta_atlas.core import plan, DEMO
from pasta_atlas.grafico import grafico_svg
from pasta_atlas.web import PAGE
from pasta_atlas.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["region"], "emilia_romagna")
        self.assertEqual(r["classic_sauce"], "bolognese")
        self.assertEqual(r["dry_pasta_g"], 400)
        self.assertEqual(r["sauce_ml"], 480)
        self.assertEqual(r["pasta_water_ml"], 4000)
        self.assertEqual(r["salt_g"], 40.0)
        self.assertEqual(r["cook_min"], 7)
        self.assertEqual(r["warnings"], ["reserve_water"])

    def test_atlas_entries(self):
        self.assertEqual(plan({**DEMO, "shape": "orecchiette"})["region"], "puglia")
        self.assertEqual(plan({**DEMO, "shape": "malloreddus"})["classic_sauce"],
                         "sausage_saffron")
        self.assertEqual(plan({**DEMO, "shape": "paccheri"})["cook_min"], 13)

    def test_appetite_and_warnings(self):
        hearty = plan({"shape": "trofie", "servings": 2, "appetite": "hearty"})
        self.assertEqual(hearty["dry_pasta_g"], 250)
        self.assertEqual(hearty["sauce_ml"], 140)
        self.assertIn("no_heat_pesto", hearty["warnings"])
        self.assertIn("hand_rolled", hearty["warnings"])
        light = plan({"shape": "paccheri", "servings": 3, "appetite": "light"})
        self.assertEqual(light["dry_pasta_g"], 240)
        self.assertIn("serve_immediately", light["warnings"])

    def test_validation(self):
        for bad in ({**DEMO, "shape": "penne"}, {**DEMO, "servings": 0},
                    {**DEMO, "servings": 2.5}, {**DEMO, "appetite": "huge"}):
            with self.assertRaises(ValueError):
                plan(bad)


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1966", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/atlas",
                data=json.dumps({"shape": "trofie", "servings": 2,
                                 "appetite": "hearty"}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["dry_pasta_g"], 250)
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
