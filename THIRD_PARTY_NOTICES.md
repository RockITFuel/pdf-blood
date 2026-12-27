# Third-party notices

## Referenced projects and specifications

These packages were written from scratch in pure Blood after the reading behaviour and reference tables of the following projects and specifications:

| Package | Project / Specification | Licence | What |
| --- | --- | --- | --- |
| `pdf_object`, `pdf_read` | [Mozilla PDF.js](https://github.com/mozilla/pdf.js) | Apache-2.0 | Reading behaviour, differential testing reference, and tables of glyphs, widths, encodings, and Unicode mappings |
| `pdf_object` | Adobe PDF 1.7 / ISO 32000-1 Standard-14 Font Metrics & Encodings | Specification | Standard-14 font widths (`Helvetica`, `Courier`, `Times`, `Symbol`, `ZapfDingbats`) and WinAnsi/MacRoman/Standard/PDFDoc/Symbol encodings |
| `pdf_crypt` | ISO 32000-1 / ISO 32000-2 & FIPS 197 | Specification | RC4, AES-CBC, and PDF 2.0 Revision 6 password hash algorithm test vectors |

## System libraries

None. Every package in `pdf-blood` is pure Blood with zero FFI and zero external dependencies.

## Blood standard library

Workspace packages depend only on the Blood standard library (`std`) distributed with [Blood](https://github.com/anomalyco/blood).
