"""Run with Python 3.12 and big-mamba==1.0.0. No generated code is executed."""
import ast, csv
from pathlib import Path
rows=[]
from itertools import product
from collections import Counter
from bigmamba.lexer import tokenize
from bigmamba.parser import parse
from bigmamba.transpiler import transpile

def translate(s):
    return transpile(parse(tokenize(s), s), include_preamble=False)

def tree(s):
    return ast.dump(ast.parse(s, mode='eval'))

ops = '+ - * / % **'.split()
results = Counter()
for p,q in product(ops, repeat=2):
    for group, s in zip(('plain','left','right'),
                       (f'a {p} b {q} c',f'(a {p} b) {q} c',f'a {p} (b {q} c)')):
        out = translate(s)
        ok = tree(s)==tree(out)
        rows.append((group,s,out,int(ok)))
        results[group,ok]+=1
        if not ok:
            print(s,'=>',out)
print(results)
for sign in '+-':
    for pos in range(3):
        diff=[]
        for p,q in product(ops, repeat=2):
            tokens=['a',p,'b',q,'c']
            tokens[2*pos]=sign+tokens[2*pos]
            s=' '.join(tokens)
            out=translate(s)
            same = tree(s)==tree(out)
            rows.append((f"sign-{pos+1}",s,out,int(same)))
            assert same == (pos==2 or (p,q)[pos]!="**"), s
            if not same:
                diff.append((s,out))
        print(sign,pos,len(diff),diff[:1])
for s,ref in [('a <> b','a, b = b, a'),('n++','n += 1'),
              ('fn f(x):\n    ? x < 0:\n        ret -x\n    ret x',
               'def f(x):\n    if x < 0:\n        return -x\n    return x'),
              ('a // b','a')]:
    assert ast.dump(ast.parse(translate(s)))==ast.dump(ast.parse(ref))
    print(repr(s),repr(translate(s)))

assert len(rows)==324 and sum(row[-1] for row in rows)==300
with Path(__file__).with_name("cases.csv").open("w", newline="", encoding="utf8") as f:
    writer=csv.writer(f,lineterminator="\n")
    writer.writerow(("family","input","emitted","same_tree"))
    writer.writerows(rows)
print("324 expressions, 300 matches, 24 differences, 4 statement checks passed")
