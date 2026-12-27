# pdf-blood

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> [!WARNING]
> **Experimental AI slop — not production software.**
> This is an AI-generated experiment put online as-is in case anyone wants to waste some tokens exploring or building on it. Expect rough edges and no maintenance guarantees.

Pure-[Blood](https://github.com/anomalyco/blood) (`0.0.25`) PDF reader (positioned text, vector drawings, CMaps, damaged-file repair), PDF writer (text, lines, rectangles, multi-page tables), and PDF cipher primitives — a zero-dependency, zero-FFI [PDF.js](https://github.com/mozilla/pdf.js) alternative for Blood.

## Packages

| Package | Folder | Dependencies | What it does |
| --- | --- | --- | --- |
| `pdf.object` | `pdf_object/` | None (pure Blood) | PDF object model, byte serialization, Standard-14 font metrics, and PDF encodings |
| `pdf.read` | `pdf_read/` | `pdf.object` | Reads PDFs from bytes: pages, positioned text (`TextItem`), vector drawings (`Drawing`), ToUnicode/CMaps, Flate/LZW/ASCII filters, and damaged xref repair |
| `pdf.write` | `pdf_write/` | `pdf.object` | Generates deterministic PDF 1.7 files with Standard-14 fonts, lines, rectangles, and multi-page wrapping tables |
| `pdf_crypt` | `pdf_crypt/` | None (pure Blood) | PDF cipher primitives (RC4, AES-128/256-CBC, ISO 32000-2 Rev 6 hash) for reading/extending encrypted PDFs |

All four packages are **100% pure Blood** (`caps: []`, no FFI, no C libraries, no external dependencies).

## Install

Blood `0.0.25`. Add the packages you need to `deps` in your `package.blood`, then run `blood pkg lock && blood check`. No `grants` or `allow_ffi` are required.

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
    // Optional: PDF encryption cipher primitives (RC4, AES-CBC, Rev 6 hash)
    Dep {
        name: "pdf_crypt"
        source: .Git { url: "https://github.com/RockITFuel/pdf-blood", tag: "v0.1.0", path: "pdf_crypt" }
    }
]
```

`pdf.read` and `pdf.write` pull `pdf.object` automatically as a workspace sibling — you only need to list `pdf.object` directly if your own code imports `pdf.object`.

## Quick example

### Write a PDF

```blood
let doc = pdf.write.Document.new()
let page = doc.add_page(pdf.write.A4.0, pdf.write.A4.1)
doc.text(page, "Hello from Blood", pdf.write.TextStyle { x: 48.0, y: 760.0, size: 18.0 })
doc.line(page, (48.0, 748.0), (547.0, 748.0))
let bytes: Vec<u8> = doc.save()
```

### Read text and vector drawings from a PDF

```blood
let doc = pdf.read.open(move bytes)?
let items = doc.text(0)?
let drawing = doc.drawing(0)?
```

## Features

- **Reader (`pdf.read`):** Cross-reference tables and object streams, incremental updates, damaged/misplaced xref scanning and repair, content-stream parsing, positioned `TextItem` extraction, vector `Drawing` paths/colours/layers, `ToUnicode` CMaps, embedded font metrics, and configurable decompression/operator `Limits` against hostile inputs.
- **Writer (`pdf.write`):** Deterministic PDF 1.7 output, Standard-14 typefaces (`Helvetica`, `Courier`, `Times`), text width measurement and line wrapping, lines, filled/stroked rectangles, and multi-page `Table` layout.
- **Objects (`pdf.object`):** All nine PDF object types (`Null`, `Bool`, `Number`, `Name`, `Text`, `Array`, `Dictionary`, `Ref`, `Stream`), ordered dictionaries, Standard-14 widths, and standard encodings.
- **Ciphers (`pdf_crypt`):** Pure-Blood RC4, AES-128/256-CBC, and ISO 32000-2 Algorithm 2.B empty-password hash (for PDF compatibility only — do not use RC4 or table-based AES to protect new secrets).

## Honest limitations

- `pdf.read` does not rasterize pages to pixels/bitmaps (it extracts structured text, positions, and vector drawings).
- `pdf.read` does not yet wire `pdf_crypt` into automatic encrypted-document decryption in `v0.1.0` (`pdf_crypt` provides the standalone cipher primitives).
- `pdf.write` targets Standard-14 fonts (no custom TrueType font embedding or image embedding in `v0.1.0`).
- JPEG2000 / JBIG2 image decoders are not included.

## Tests

```sh
blood check --all-errors
blood lint
./test.sh
```

## Credits & Upstream Attribution

`pdf-blood` is an independent pure-Blood implementation inspired by and differentially tested against the following open-source projects and standards:

- **[Mozilla PDF.js](https://github.com/mozilla/pdf.js)** — primary inspiration, PDF reading behaviour, differential testing reference, and generated glyph/width/encoding/Unicode tables (Apache-2.0).
- **Adobe PDF 1.7 (ISO 32000-1) & PDF 2.0 (ISO 32000-2)** — PDF object, Standard-14 font/encoding, content stream, and cipher specifications.
- **[Blood](https://github.com/anomalyco/blood)** — compiler, language runtime, and standard library.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for full notices.

## License

MIT — see [LICENSE](LICENSE).
