# Newline Normalizer

Convert a UTF-8 text file from mixed CRLF/LF/CR sequences to one selected newline style. The source stays untouched; write to a separate destination path. Output is replaced atomically after conversion succeeds.

```powershell
py -3.12 .\newline_normalizer.py .\input.txt .\output.txt lf
py -3.12 -m unittest discover -s tests -v
```

Choose `lf`, `crlf`, or `cr`. The converter preserves text content, UTF-8 BOM, and whether the file ends with a newline. Binary files and non-UTF-8 text are rejected.
