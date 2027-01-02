# pdf-blood

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> [!WARNING]
> **Experimental AI slop — not production software.**
> This is an AI-generated experiment put online as-is in case anyone wants to waste some tokens exploring or building on it. Expect rough edges and no maintenance guarantees.

Pure-[Blood](https://github.com/anomalyco/blood) (`0.0.28`) PDF reader (positioned text, vector drawings, Standard Security Handler decryption, structured tables, Markdown output, scan/OCR-gate inspection, CMaps, damaged-file repair), PDF writer (text, lines, rectangles, multi-page tables, pages copied from existing PDFs), and PDF cipher primitives — a zero-dependency, zero-FFI [PDF.js](https://github.com/mozilla/pdf.js) alternative for Blood.

## Packages

| Package | Folder | Dependencies | What it does |
| --- | --- | --- | --- |
| `pdf.object` | `pdf_object/` | None (pure Blood) | PDF object model, byte serialization, Standard-14 font metrics, and PDF encodings |
| `pdf.read` | `pdf_read/` | `pdf.object`, `pdf_crypt` | Reads PDFs from bytes: pages, positioned text (`TextItem`), vector drawings (`Drawing`), Standard Security Handler decryption (RC4-40/128, AES-128/256-CBC, revisions 2–6), structured tables (`Table`), Markdown output, scan/OCR-gate inspection (`PageInspection`), ToUnicode/CMaps, Flate/LZW/ASCII filters, and damaged xref repair |
| `pdf.write` | `pdf_write/` | `pdf.object`, `pdf.read` | Generates deterministic PDF 1.7 files with Standard-14 fonts, lines, rectangles, and multi-page wrapping tables, and appends pages of existing PDFs |
| `pdf_crypt` | `pdf_crypt/` | None (pure Blood) | PDF cipher primitives (RC4, AES-128/256-CBC, ISO 32000-2 Rev 6 hash) |

All four packages are **100% pure Blood** (`caps: []`, no FFI, no C libraries, no external dependencies).

## Install

Blood `0.0.28`. Add the packages you need to `deps` in your `package.blood`, then run `blood pkg lock && blood check`. No `grants` or `allow_ffi` are required.

```blood
deps: [
    Dep {
        name: "pdf.object"
        source: .Git { url: "https://github.com/RockITFuel/pdf-blood", tag: "v0.1.0", path: "pdf_object" }
    }
    Dep {
        name: "pdf.read"
        source: .Git { url: "https://github.com/RockITFuel/pdf-blood", tag: "v0.1.0", path: "pdf_read" }
    }
    Dep {
        name: "pdf.write"
        source: .Git { url: "https://github.com/RockITFuel/pdf-blood", tag: "v0.1.0", path: "pdf_write" }
    }
    Dep {
        name: "pdf_crypt"
        source: .Git { url: "https://github.com/RockITFuel/pdf-blood", tag: "v0.1.0", path: "pdf_crypt" }
    }
]
```

`pdf.read` pulls `pdf.object` and `pdf_crypt` automatically as workspace siblings, and `pdf.write` pulls `pdf.object` and `pdf.read` — you only need to list `pdf.object` or `pdf_crypt` directly if your own code imports them.

## Quick example

### Write a PDF

```blood
let doc = pdf.write.Document.new()
let page = doc.add_page(pdf.write.A4.0, pdf.write.A4.1)
doc.text(page, "Hello from Blood", pdf.write.TextStyle { x: 48.0, y: 760.0, size: 18.0 })
doc.line(page, (48.0, 748.0), (547.0, 748.0))
let bytes: Vec<u8> = doc.save()
```

### Put a cover page before existing PDFs

```blood
let bundle = pdf.write.Document.new()
let cover = bundle.add_page(pdf.write.A4.0, pdf.write.A4.1)
bundle.text(cover, "Contents", pdf.write.TextStyle { x: 48.0, y: 760.0, size: 18.0 })
let added: u64 = bundle.append_pdf(move first)?        // every page
let part: u64 = bundle.append_pages(move second, 2, 3)? // at most 3 pages, from the third on
let bytes: Vec<u8> = bundle.save()
```

### Read text, drawings, tables, Markdown, and OCR inspection from a PDF

```blood
// Opens unencrypted PDFs and owner-encrypted PDFs (empty user password) transparently:
let mut doc = pdf.read.open(move bytes)?
// Or unlock password-protected PDFs (Standard Security Handler R2-R6):
// let mut doc = pdf.read.open_with_password(move bytes, b"secret")?

let items = doc.text(0)?
let drawing = doc.drawing(0)?
let tables = doc.tables(0)?
let md = doc.markdown()?
let inspection = doc.inspect(0)? // PageKind: Text | Mixed | Scan | Empty | Unreadable

// The text together with what could not be read. Text that is lost is never left out in silence:
let page = doc.page_text(0)?
if !page.status.is_complete() {
    for fault in page.status.faults { warnings.push("${doc.font_name(fault.font)}: ${fault.glyphs} characters lost (${fault.reason})") }
}
```

## Features

- **Reader (`pdf.read`):**
  - Cross-reference tables and object streams, incremental updates, damaged/misplaced xref scanning and repair, content-stream parsing, `ToUnicode` CMaps, embedded font metrics, and configurable decompression/operator `Limits` against hostile inputs.
  - **Decryption:** Transparent Standard Security Handler decryption (ISO 32000-1 §7.6.3 / ISO 32000-2 §7.6.4, revisions 2–6: RC4-40/128, AES-128-CBC, AES-256-CBC) with automatic empty-password unlock and explicit user/owner password support via `open_with_password`.
  - **Text & drawings:** Positioned `TextItem` extraction and vector `Drawing` paths, strokes, fills, and layers.
  - **Chinese, Japanese and Korean:** the predefined CMaps of the PDF specification (`90ms-RKSJ-H`, `GBK-EUC-H`, `ETen-B5-H`, `KSCms-UHC-H`, `UniJIS-UTF16-H`, …, horizontal and vertical) and the characters of the collections Adobe-Japan1, GB1, CNS1 and Korea1. The font does not have to be in the file.
  - **TeX and mathematics:** the glyph names of the TeX, AMS, `stmaryrd` and LaTeX symbol fonts and of Zapf Dingbats. Where a `ToUnicode` leaves out codes, the glyph names fill the gaps, and for a composite font with an embedded TrueType program its `cmap` table.
  - **Nothing lost in silence:** a character without a known meaning is a U+FFFD in the text. `Document.page_text(page)` returns a `TextStatus` with how many characters were lost or guessed, which fonts lost them and why, and whether the content stream was read to its end.
  - **Structured tables:** `Document.tables(page, options)` supporting ruled grids, open-border grids, horizontal-rule/zebra-band tables, and aligned text columns (`TableStrategy`: `Auto`, `Lines`, `LinesStrict`, `Text`) with `Table.cell(row, col)` and `Table.to_markdown()`.
  - **Markdown rendering:** `Document.markdown_page(page)` and `Document.markdown()` combining headings, paragraphs, and extracted tables.
  - **Scan / OCR-gate inspection:** `Document.inspect(page)` returning `PageInspection` (`PageKind`: `Text`, `Mixed`, `Scan`, `Empty`, `Unreadable`, `OcrReason`, `OcrArea`, and `LargeImage` heuristics including undecodable glyphs, poor text layers, vector drawn text, and large unread pictures).
- **Writer (`pdf.write`):** Deterministic PDF 1.7 output, Standard-14 typefaces (`Helvetica`, `Courier`, `Times`), text width measurement and line wrapping, lines, filled/stroked rectangles, and multi-page `Table` layout. `Document.append_pdf(bytes)` and `Document.append_pages(bytes, first, most)` copy pages of existing PDFs, with their streams still packed; they come after the drawn pages. An encrypted PDF that opens without a password is copied decrypted.
- **Objects (`pdf.object`):** All nine PDF object types (`Null`, `Bool`, `Number`, `Name`, `Text`, `Array`, `Dictionary`, `Ref`, `Stream`), ordered dictionaries, Standard-14 widths, and standard encodings.
- **Ciphers (`pdf_crypt`):** Pure-Blood RC4, AES-128/256-CBC, and ISO 32000-2 Algorithm 2.B Revision 6 password hash (for PDF compatibility only — do not use RC4 or table-based AES to protect new secrets).

## Honest limitations

- `pdf.read` does not rasterize pages to pixels/bitmaps (it extracts structured text, positions, vector drawings, tables, Markdown, and OCR-gate inspection metadata).
- Public-key PDF security handlers (PKCS#7 / certificate-based encryption) are not supported; `pdf.read` implements the Standard Security Handler (revisions 2–6).
- The CMaps in UTF-8 and UTF-32, `KSC-Johab` and the collection Adobe-KR are not included. Their text is reported as lost (`FontFaultReason.UnknownCMap` or `NoUnicode`).
- A Flate, LZW or ASCII85 stream that is cut off is reported (`ContentState.Missing`). `inspect` only asks for OCR of such a page when nothing on it is readable, because OCR sees the same cut off page: check `status.content` too. A cut off RunLength or ASCIIHex stream is not, and neither is a Flate stream with changed bytes that still unpack: the checksum is not compared, because some writers leave it out.
- `pdf.write` targets Standard-14 fonts (no custom TrueType font embedding or image embedding yet).
- Copied pages lose the outline, form fields list and structure tree of their file. A link to another page of the file brings that page along as an unused object, and does not lead to its copy.
- JPEG2000 / JBIG2 image decoders are not included.

## Tests

```sh
blood check --all-errors
blood lint
./test.sh
```

## Credits & Upstream Attribution

`pdf-blood` is an independent pure-Blood implementation inspired by, adapting algorithms from, and differentially tested against the following open-source projects and standards:

- **[Mozilla PDF.js](https://github.com/mozilla/pdf.js)** — primary inspiration, PDF reading behaviour, differential testing reference, and generated glyph/width/encoding/Unicode tables (Apache-2.0).
- **[pdfblood](https://github.com/ohernandezdev/pdfblood)** (Omar Hernández, Copyright (c) 2026 Omar Hernandez) — MIT-licensed decryption architecture, ruled/open-border/word-aligned table extraction algorithms, Markdown structure conventions, and scan/OCR-gate page inspection heuristics adapted for `pdf_read`.
- **Adobe PDF 1.7 (ISO 32000-1) & PDF 2.0 (ISO 32000-2)**, **Adobe Glyph List (AGL)**, **Adobe CMap resources**, and **Adobe Core 14 / Standard-14** font metrics & encodings — PDF object, glyph, CMap, encoding, content stream, and cipher specifications.
- **[Blood](https://github.com/anomalyco/blood)** — compiler, language runtime, and standard library.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for full third-party license notices (including the complete MIT license text for `ohernandezdev/pdfblood`).

## License

MIT — see [LICENSE](LICENSE).
