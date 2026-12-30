import pathlib
import sys
import src.lexer
import src.parser
import src.emitter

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
    
    tokens = src.lexer.tokenize(code)
    nodes = src.parser.parse(tokens)
    out = src.emitter.Emitter(nodes).emit()
    print(out)
    
    with open(outf, "w") as f:
        f.write(out)

main()