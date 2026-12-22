import unittest
from fastapi.testclient import TestClient
from app.core import load,profile
from app.api import app
class Tests(unittest.TestCase):
 def setUp(self):self.df=load(b"group,x,y\na,1,2\na,2,4\nb,3,6\nb,,8\n")
 def test_missing(self):self.assertEqual(profile(self.df)["missing_cells"],1)
 def test_numeric(self):self.assertEqual(profile(self.df)["columns"][1]["mean"],2)
 def test_corr(self):self.assertAlmostEqual(profile(self.df)["correlations"][0]["pearson_r"],1)
 def test_group(self):self.assertEqual(profile(self.df,"group","x")["groups"][0]["mean"],1.5)
 def test_invalid_group(self):
  with self.assertRaises(ValueError):profile(self.df,"no","x")
 def test_api(self):
  c=TestClient(app);r=c.get("/api/demo");self.assertEqual(r.status_code,200);self.assertEqual(r.json()["rows"],90)
  r=c.post("/api/profile",files={"file":("a.csv",b"x,y\n1,2\n3,4")});self.assertEqual(r.status_code,200)

 def test_web_assets(self):
  c=TestClient(app);self.assertEqual(c.get("/").status_code,200);self.assertEqual(c.get("/static/app.js").status_code,200);self.assertEqual(c.get("/health").json(),{"status":"ok"})
