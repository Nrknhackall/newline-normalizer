"""Convert UTF-8 newline sequences without modifying the source file."""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import re
import tempfile

NEWLINES={"lf":"\n","crlf":"\r\n","cr":"\r"}
def convert_bytes(data:bytes,style:str)->bytes:
    if style not in NEWLINES: raise ValueError("style must be lf, crlf, or cr")
    try: text=data.decode("utf-8")
    except UnicodeDecodeError as exc: raise ValueError("input must be valid UTF-8") from exc
    normalized=re.sub(r"\r\n|\r|\n","\n",text)
    return normalized.replace("\n",NEWLINES[style]).encode("utf-8")

def convert_file(source:Path,destination:Path,style:str)->None:
    src=source.resolve(); dest=destination.resolve()
    if src==dest: raise ValueError("source and destination must be different paths")
    result=convert_bytes(source.read_bytes(),style)
    destination.parent.mkdir(parents=True,exist_ok=True)
    fd,temp=tempfile.mkstemp(prefix=destination.name+".",suffix=".tmp",dir=destination.parent)
    try:
        with os.fdopen(fd,"wb") as stream: stream.write(result)
        os.replace(temp,destination)
    finally:
        if os.path.exists(temp): os.unlink(temp)

def main():
    parser=argparse.ArgumentParser(description="Convert UTF-8 CRLF/LF/CR line endings to one selected style.")
    parser.add_argument("source",type=Path); parser.add_argument("destination",type=Path); parser.add_argument("style",choices=NEWLINES)
    args=parser.parse_args()
    try: convert_file(args.source,args.destination,args.style)
    except (OSError,ValueError) as exc: print(f"error: {exc}"); return 2
    print(f"Wrote {args.destination} using {args.style} line endings."); return 0

if __name__=="__main__": raise SystemExit(main())
