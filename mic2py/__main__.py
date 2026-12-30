import pathlib
import sys
import mic2py.lexer
import mic2py.parser
import mic2py.emitter

# mic2py
# by las-r

def main():
    if len(sys.argv) == 2:
        srcf = sys.argv[1]
        outf = str(pathlib.Path(srcf).with_suffix(".py"))
    elif len(sys.argv) == 3:
        srcf = sys.argv[1]
        outf = sys.argv[2]
    else:
        print("usage: python -m mic2py src.mic [out.py]")

    with open(srcf) as f:
        code = f.read()
    
    tokens = mic2py.lexer.tokenize(code)
    nodes = mic2py.parser.parse(tokens)
    out = mic2py.emitter.Emitter(nodes).emit()
    print(out)
    
    with open(outf, "w") as f:
        f.write(out)

main()