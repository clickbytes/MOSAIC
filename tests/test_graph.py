import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from tools.research import validate,ready,mermaid

def node(id,kind,status="planned",requires=None):
    return dict(id=id,kind=kind,title=id,status=status,requires=requires or [],links=[])

class GraphTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.g=dict(schema_version=1,nodes=[node("T-0001","task","done"),node("T-0002","task",requires=["T-0001"])])
    def tearDown(self):self.temp.cleanup()
    def check_bad(self):
        with self.assertRaises(ValueError):validate(self.g,self.root)
    def test_ready(self):
        b=validate(self.g,self.root);self.assertEqual(ready(b),["T-0002"]);self.assertIn("T_0001 --> T_0002",mermaid(b))
    def test_duplicate(self):
        self.g["nodes"].append(copy.deepcopy(self.g["nodes"][0]));self.check_bad()
    def test_unknown(self):
        self.g["nodes"][1]["requires"]=["T-9999"];self.check_bad()
    def test_cycle(self):
        self.g["nodes"][0]["status"]="planned";self.g["nodes"][0]["requires"]=["T-0002"];self.check_bad()
    def test_kind(self):
        self.g["nodes"][0]["kind"]="source";self.check_bad()
    def test_status(self):
        self.g["nodes"][0]["status"]="magic";self.check_bad()
    def test_bad_link(self):
        self.g["nodes"][1]["links"]=[dict(rel="tests",target="H-0001")];self.check_bad()
    def test_artifact(self):
        self.g["nodes"][1]["artifacts"]=["../outside"];self.check_bad()
    def test_incomplete(self):
        self.g["nodes"][0]["status"]="planned";self.g["nodes"][1]["status"]="done";self.check_bad()
    def test_missing_falsifier(self):
        self.g["nodes"].append(node("H-0001","hypothesis","open"));self.check_bad()
    def test_missing_result(self):
        (self.root/"PROTOCOL.md").write_text("frozen")
        e=node("E-0001","experiment","done");e["artifacts"]=["PROTOCOL.md"];self.g["nodes"].append(e);self.check_bad()
    def test_result_digest(self):
        for p in ("PROTOCOL.md","raw.json"):(self.root/p).write_text(p)
        e=node("E-0001","experiment","done");e["artifacts"]=["PROTOCOL.md"]
        r=node("R-0001","result","done")
        r.update(experiment="E-0001",outcome="pass",scope="synthetic",command="test",execution_commit="0"*40)
        for key,p in (("raw","raw.json"),("protocol","PROTOCOL.md")):r[key]=dict(path=p,sha256=hashlib.sha256((self.root/p).read_bytes()).hexdigest())
        self.g["nodes"] += [e,r];validate(self.g,self.root)
        (self.root/"raw.json").write_text("changed");self.check_bad()
