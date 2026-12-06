"""Minimal graph-first research index validator and CLI."""
import argparse
import hashlib
import json
from pathlib import Path
import re

KINDS = dict(question="Q", hypothesis="H", model="M", experiment="E",
             result="R", review="V", decision="D", task="T", source="S")
STATUSES = {"planned", "active", "done", "failed", "blocked", "open", "refuted", "withdrawn"}
RELATIONS = {"supports", "contradicts", "tests", "uses", "supersedes", "motivates"}
EXECUTABLE = {"experiment", "task", "model", "review"}

def need(ok, message):
    if not ok:
        raise ValueError(message)

def artifact(root, path):
    need(isinstance(path, str) and path and not Path(path).is_absolute(), "invalid artifact path")
    p = (root / path).resolve()
    need(p.is_relative_to(root.resolve()) and p.is_file(), f"missing/escaping artifact: {path}")
    return p

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate(graph, root):
    need(isinstance(graph, dict) and graph.get("schema_version") == 1, "unsupported schema")
    nodes = graph.get("nodes")
    need(isinstance(nodes, list), "nodes must be a list")
    by_id = {}
    for n in nodes:
        need(isinstance(n, dict), "node must be an object")
        k, i = n.get("kind"), n.get("id")
        need(k in KINDS and isinstance(i, str) and re.fullmatch(KINDS[k]+r"-[0-9]{4}", i), "invalid kind/id")
        need(i not in by_id, f"duplicate id {i}")
        need(isinstance(n.get("title"), str) and n["title"].strip(), f"missing title {i}")
        need(n.get("status") in STATUSES, f"invalid status {i}")
        need(isinstance(n.get("requires"), list) and all(isinstance(x,str) for x in n["requires"]), f"invalid requires {i}")
        need(len(set(n["requires"])) == len(n["requires"]), f"duplicate dependencies {i}")
        need(isinstance(n.get("links"), list), f"invalid links {i}")
        paths = n.get("artifacts", [])
        need(isinstance(paths,list), f"invalid artifacts {i}")
        for p in paths: artifact(root,p)
        if k == "hypothesis":
            need(isinstance(n.get("falsifier"),str) and n["falsifier"].strip(), f"missing falsifier {i}")
        if k == "experiment":
            need(any(Path(p).name=="PROTOCOL.md" for p in paths), f"missing protocol {i}")
        by_id[i]=n
    for i,n in by_id.items():
        for dep in n["requires"]: need(dep in by_id, f"unknown dependency {dep}")
        for link in n["links"]:
            need(isinstance(link,dict) and link.get("rel") in RELATIONS and link.get("target") in by_id, f"bad link {i}")
        if n["status"]=="done":
            need(all(by_id[d]["status"]=="done" for d in n["requires"]), f"incomplete prerequisite {i}")
        if n["kind"]=="result":
            e=n.get("experiment")
            need(e in by_id and by_id[e]["kind"]=="experiment",f"bad result experiment {i}")
            need(n.get("outcome") in {"pass","fail","inconclusive"},f"bad outcome {i}")
            for field in ("scope","command"):
                need(isinstance(n.get(field),str) and n[field].strip(),f"missing {field} {i}")
            need(isinstance(n.get("execution_commit"),str) and re.fullmatch(r"[a-f0-9]{40}",n["execution_commit"]),f"invalid execution commit {i}")
            for field in ("raw","protocol"):
                ref=n.get(field,{})
                need(isinstance(ref,dict) and "path" in ref and "sha256" in ref,f"missing {field} {i}")
                need(digest(artifact(root,ref["path"]))==ref["sha256"],f"digest mismatch {i} {field}")
            need(n["protocol"]["path"] in by_id[e].get("artifacts",[]), f"protocol mismatch {i}")
    for i,n in by_id.items():
        if n["kind"]=="experiment" and n["status"] in {"done","failed"}:
            expected="pass" if n["status"]=="done" else "fail"
            need(any(r["kind"]=="result" and r.get("experiment")==i and r.get("outcome")==expected for r in nodes),f"missing result {i}")
    visiting, visited = set(), set()
    def visit(i):
        need(i not in visiting, f"dependency cycle at {i}")
        if i in visited: return
        visiting.add(i)
        for d in by_id[i]["requires"]: visit(d)
        visiting.remove(i);visited.add(i)
    for i in by_id: visit(i)
    return by_id

def ready(by_id):
    return sorted(i for i,n in by_id.items() if n["kind"] in EXECUTABLE and n["status"] in {"planned","active"} and all(by_id[d]["status"]=="done" for d in n["requires"]))

def mermaid(by_id):
    lines=["flowchart TD"]
    for i,n in sorted(by_id.items()):
        title=n["title"].replace('"',"'").replace("\n"," ")
        lines.append(f'    {i.replace("-","_")}["{i}: {title} ({n["status"]})"]')
    for i,n in sorted(by_id.items()):
        for d in sorted(n["requires"]):lines.append(f'    {d.replace("-","_")} --> {i.replace("-","_")}')
    return "\n".join(lines)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("command",choices=["check","next","graph"])
    parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    by_id=validate(json.loads((args.root/"research/graph.json").read_text(encoding="utf-8")),args.root)
    if args.command=="check": print(f"Graph valid: {len(by_id)} nodes")
    elif args.command=="graph": print(mermaid(by_id))
    else:
        for i in ready(by_id):print(f"READY {i} {by_id[i]['title']}")
        for i,n in sorted(by_id.items()):
            if n["kind"] in EXECUTABLE and n["status"] in {"planned","active"} and i not in ready(by_id):
                print(f"WAIT {i}: "+", ".join(d for d in n["requires"] if by_id[d]["status"]!="done"))
if __name__=="__main__":main()
