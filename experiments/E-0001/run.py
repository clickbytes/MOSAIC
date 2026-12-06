"""Exact bounded synthetic partition oracle; no physical cost claims."""
from itertools import product, combinations
import json

NODES=("A","B","C","D")

def partitions(nodes):
    if not nodes:
        yield ()
        return
    first,*rest=nodes
    for p in partitions(rest):
        yield tuple(sorted(((first,),)+p))
        for i,g in enumerate(p):
            yield tuple(sorted(p[:i]+(tuple(sorted((first,)+g)),)+p[i+1:]))

def oracle(nodes):
    out=set()
    for assignment in product(range(len(nodes)),repeat=len(nodes)):
        groups={}
        for node,label in zip(nodes,assignment):
            groups.setdefault(label,[]).append(node)
        out.add(tuple(sorted(tuple(sorted(g)) for g in groups.values())))
    return out

def validate_edges(nodes,edges):
    seen=set()
    for a,b,w in edges:
        if a not in nodes or b not in nodes or a==b or type(w) is not int or w<0 or frozenset((a,b)) in seen:
            raise ValueError("invalid edge")
        seen.add(frozenset((a,b)))

def costs(p,edges):
    owner={v:i for i,g in enumerate(p) for v in g}
    return sum(w for a,b,w in edges if owner[a]!=owner[b]), sum(len(g)*(len(g)-1)//2 for g in p)

def dominates(a,b):
    return all(x<=y for x,y in zip(a,b)) and any(x<y for x,y in zip(a,b))

def run():
    parts=sorted(partitions(NODES))
    assert len(parts)==len(set(parts))==15 and set(parts)==oracle(NODES)
    cases={"empty":[],"uniform":[(a,b,1) for a,b in combinations(NODES,2)],"paired":[("A","B",10),("C","D",10)]}
    result={}
    for name,edges in cases.items():
        validate_edges(NODES,edges)
        pairs=[(p,costs(p,edges)) for p in parts]
        front=[(p,c) for p,c in pairs if not any(dominates(d,c) for _,d in pairs)]
        if name=="empty":assert len(front)==1 and front[0][1]==(0,0)
        elif name=="uniform":assert len(front)==15 and all(sum(c)==6 for _,c in pairs)
        else:
            assert len(front)==4
            assert set(p for p,_ in front)=={(("A",),("B",),("C",),("D",)),(("A","B"),("C",),("D",)),(("A",),("B",),("C","D")),(("A","B"),("C","D"))}
            assert sorted(c for _,c in front)==[(0,2),(10,1),(10,1),(20,0)]
        result[name]={"candidates":[{"groups":p,"cut_cost":c[0],"integration_cost":c[1],"module_count":len(p)} for p,c in pairs],
                      "frontier":[{"groups":p,"costs":c} for p,c in front]}
    invalid=0
    for edges in [[("A","X",1)],[("A","A",1)],[("A","B",1),("B","A",2)],[("A","B",-1)],[("A","B",1.5)]]:
        try:validate_edges(NODES,edges)
        except ValueError:invalid+=1
        else:raise AssertionError("invalid accepted")
    return {"protocol":"E-0001","scope":"synthetic arbitrary integer units; not hardware","partitions_per_case":len(parts),"cases":result,"invalid_rejected":invalid}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
