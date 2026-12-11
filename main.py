"""Entry for make.fun bounty: One Line: The Moon's Review of Earth."""
import os
TEXT='Four billion years of tides, and your finest trick is still leaving every light on and calling the dark empty.'
def main():
    assert 1<=len(TEXT)<=140
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
