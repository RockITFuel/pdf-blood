# Third-party notices

## Referenced projects and specifications

These packages were written in pure Blood after the reading behaviour, algorithms, and reference tables of the following projects and specifications:

| Package | Project / Specification | Licence | What |
| --- | --- | --- | --- |
| `pdf_object`, `pdf_read` | [Mozilla PDF.js](https://github.com/mozilla/pdf.js) | Apache-2.0 | Reading behaviour, differential testing reference, and tables of glyphs, widths, encodings, and Unicode mappings |
| `pdf_read` | [pdfblood](https://github.com/ohernandezdev/pdfblood) (Omar Hernández; Copyright (c) 2026 Omar Hernandez) | MIT | Standard Security Handler decryption architecture, ruled/open-border/word-aligned table extraction algorithms (Neumaier edge snapping, collinear joining, open-border closure, intersection grid, cell finding, union-find grouping), Markdown structure conventions, and scan/OCR-gate inspection heuristics (`wording`, `inspect`, vector drawn-text detection) |
| `pdf_object`, `pdf_read` | Adobe PDF 1.7 / ISO 32000-1 Standard-14 (Core 14) Font Metrics, Adobe Glyph List (AGL), and Adobe CMap Resources | Specification / BSD-3-Clause (Adobe AGL / CMap) | Standard-14 / Core 14 font widths (`Helvetica`, `Courier`, `Times`, `Symbol`, `ZapfDingbats`), WinAnsi/MacRoman/Standard/PDFDoc/Symbol encodings, glyph-to-Unicode mappings, and CMap tables |
| `pdf_crypt` | ISO 32000-1 / ISO 32000-2 & FIPS 197 | Specification | RC4, AES-CBC, and PDF 2.0 Revision 6 password hash algorithm test vectors |

## System libraries

None. Every package in `pdf-blood` is pure Blood (`caps: []`) with zero FFI and zero external dependencies.

## Blood standard library

Workspace packages depend only on the Blood standard library (`std`) distributed with [Blood](https://github.com/anomalyco/blood).

## Full MIT notice for `ohernandezdev/pdfblood`

Portions of `pdf_read` (`decrypt.blood`, `tables.blood`, `markdown.blood`, `inspect.blood`) adapt algorithms and heuristics from [`ohernandezdev/pdfblood`](https://github.com/ohernandezdev/pdfblood) by Omar Hernández:

```text
MIT License

Copyright (c) 2026 Omar Hernandez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Apache-2.0 notice for Mozilla PDF.js

`pdf_object` and `pdf_read` reference reading behaviour and generated glyph/width/encoding/Unicode tables derived from [Mozilla PDF.js](https://github.com/mozilla/pdf.js), licensed under the Apache License, Version 2.0 (see <https://www.apache.org/licenses/LICENSE-2.0>).
