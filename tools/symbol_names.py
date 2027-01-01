"""Writes pdf_read/tables_symbols.blood: glyph names that the Adobe Glyph List does not have, or has for another purpose.

Usage: python3 tools/symbol_names.py ZAPFDINGBATS_TXT

The argument is zapfdingbats.txt of https://github.com/adobe-type-tools/agl-aglfn (BSD-3-Clause), commit
4036a9ca80a62f64f9de4f7321a9a045ad0ecfd6.

The names of TeX are those in the encodings of the Type 1 fonts of Computer Modern, AMS, LaTeX, St Mary's Road and Latin Modern.
Their characters are chosen here, by what the command that draws the glyph means (`\\curlyvee` is U+22CE).
"""
import sys
from pathlib import Path

TEX = """
angbracketleft 27E8 angbracketright 27E9 dotlessj 0237 circlecopyrt 20DD intercal 22BA
zerooldstyle 30 oneoldstyle 31 twooldstyle 32 threeoldstyle 33 fouroldstyle 34 fiveoldstyle 35 sixoldstyle 36 sevenoldstyle 37
eightoldstyle 38 nineoldstyle 39
epsilon1 3F5 rho1 3F1 pi1 3D6 lscript 2113 Ifractur 2111 Rfractur 211C slurabove 2322 slurbelow 2323 flat 266D natural 266E sharp 266F
star 22C6 vector 20D7 triangleleft 25C1 triangleright 25B7
arrowbothv 2195 arrowdblbothv 21D5 arrowvertexdbl 2016 ceilingleft 2308 ceilingright 2309 floorleft 230A floorright 230B
circledivide 2298 circledot 2299 circleminus 2296 coproduct 2A3F diamondmath 22C4 equivasymptotic 224D follows 227B followsequal 2AB0
precedesequal 2AAF greatermuch 226B lessmuch 226A intersectionsq 2293 unionsq 2294 unionmulti 228E latticetop 22A4 mapsto 21A6
negationslash 338 owner 220B similarequal 2243 subsetsqequal 2291 supersetsqequal 2292 triangle 25B3 triangleinv 25BD
turnstileleft 22A2 turnstileright 22A3 wreathproduct 2240 visiblespace 2423
Yen A5 anticlockwise 27F2 clockwise 27F3 arrowparrleftright 21C6 arrowparrrightleft 21C4 arrowtailleft 21A2 arrowtailright 21A3
arrowtripleleft 21DA arrowtripleright 21DB between 226C check 2713 circleR AE circleS 24C8 circleasterisk 229B circleequal 229C
circlering 229A complement 2201 curlyleft 21AB curlyright 21AC dblarrowdwn 21CA dblarrowup 21C8 dblarrowheadleft 219E
dblarrowheadright 21A0 defines 225C diamondsolid 2666 difference 224F dotplus 2214 downfall 22CE uprise 22CF equaldotleftright 2252
equaldotrightleft 2253 equalorfollows 22DF equalorprecedes 22DE equalorgreater 2A96 equalorless 2A95 equalsdots 2251 followsorcurly 227D
followsorequal 227F precedesorcurly 227C precedesorequal 227E forces 22A9 forcesbar 22AA fork 22D4 frown 2322 smile 2323
geomequivalent 224E greaterdbleqlless 2A8C greaterdblequal 2267 greaterlessequal 22DB greaterorapproxeql 2A86 greaterorequalslant 2A7E
greaterorsimilar 2273 harpoondownleft 21C3 harpoondownright 21C2 harpoonupleft 21BF harpoonupright 21BE harpoonleftright 21CC
harpoonrightleft 21CB intersectiondbl 22D2 uniondbl 22D3 lessdbleqlgreater 2A8B lessdblequal 2266 lessequalgreater 22DA
lessorapproxeql 2A85 lessorequalslant 2A7D lessorsimilar 2272 maltesecross 2720 measuredangle 2221 multimap 22B8 multiopenleft 22CB
multiopenright 22CC nand 22BC orunderscore 22BB perpcorrespond 2A5E primereverse 2035 revasymptequal 22CD revsimilar 223D
rightanglene 231D rightanglenw 231C rightanglese 231F rightanglesw 231E ringinequal 2256 satisfies 22A8 shiftleft 21B0 shiftright 21B1
sphericalangle 2222 square 25A1 squaredot 22A1 squareimage 228F squareminus 229F squaremultiply 22A0 squareoriginal 2290 squareplus 229E
squaresmallsolid 25AA squaresolid 25A0 squiggleleftright 21AD squiggleright 21DD subsetdbl 22D0 supersetdbl 22D1 subsetdblequal 2AC5
supersetdblequal 2AC6 triangledownsld 25BC triangleleftsld 25C0 trianglerightsld 25B6 trianglesolid 25B2 triangleleftequal 22B4
trianglerightequal 22B5
Digamma 3DC Finv 2132 Gmir 2141 Omegainv 2127 approxorequal 224A archleftdown 21B6 archrightdown 21B7 barshort 2223 beth 2136 daleth 2138
dividemultiply 22C7 downslope 2572 upslope 2571 epsiloninv 3F6 equalorsimilar 2242 follownotdbleqv 2ABA follownotslnteql 2AB6
followornoteqvlnt 22E9 precedenotdbleqv 2AB9 precedenotslnteql 2AB5 precedeornoteqvlnt 22E8 greaterdot 22D7 lessdot 22D6
greaternotdblequal 2A8A greaternotequal 2A88 greaterornotdbleql 2269 greaterornotequal 2269 greaterornotsimilar 22E7 integerdivide 2216
lessnotdblequal 2A89 lessnotequal 2A87 lessornotdbleql 2268 lessornotequal 2268 lessornotsimilar 22E6 multicloseleft 22C9
multicloseright 22CA notapproxequal 2247 notarrowboth 21AE notarrowleft 219A notarrowright 219B notbar 2224 notdblarrowboth 21CE
notdblarrowleft 21CD notdblarrowright 21CF notexistential 2204 notfollows 2281 notfollowsoreql 2AB0+338 notforces 22AE
notforcesextra 22AF notgreaterdblequal 2267+338 notgreaterequal 2271 notgreaterorslnteql 2A7E+338 notlessdblequal 2266+338
notlessequal 2270 notlessorslnteql 2A7D+338 notprecedesoreql 2AAF+338 notsatisfies 22AD notshortbar 2224 notshortparallel 2226
notsimilar 2241 notsubseteql 2288 notsubsetordbleql 2AC5+338 notsubsetoreql 228A notsuperseteql 2289 notsupersetordbleql 2AC6+338
notsupersetoreql 228B nottriangeqlleft 22EC nottriangeqlright 22ED nottriangleleft 22EA nottriangleright 22EB notturnstile 22AC
parallelshort 2225 subsetnoteql 228A subsetornotdbleql 2ACB subsetornoteql 2ACB supersetnoteql 228B supersetornotdbleql 2ACC
supersetornoteql 2ACC
llbracket 27E6 rrbracket 27E7 dblbracketleft 27E6 dblbracketright 27E7
Germandbls 1E9E SS 53+53 baht E3F bigcircle 25EF blanksymbol 2422 copyleft 1F12F discount 2052 divorced 26AE guarani 20B2 hyphenchar 2D
hyphendbl 2E40 interrobang 203D married 26AD mho 2127 naira 20A6 ohm 2126 permyriad 2031 perthousandzero 2031 peso 20B1 published 2117
quillbracketleft 2045 quillbracketright 2046 recipe 211E servicemark 2120
"""
# The fonts of latexsym name their glyphs by code alone.
LASY = "a1 22B2 a2 22B4 a3 22B3 a4 22B5 a48 2127 a50 25A1 a51 25C7 a60 228F a61 2290"


def table(name, about, text):
    words = text.split()
    pairs = sorted((words[i], "".join(chr(int(c, 16)) for c in words[i + 1].split("+"))) for i in range(0, len(words), 2))
    assert len({n for n, _ in pairs}) == len(pairs), [n for n, _ in pairs if [m for m, _ in pairs].count(n) > 1]
    spell = lambda s: '"' + "".join(c if c.isascii() else f"\\u{{{ord(c):x}}}" for c in s) + '"'
    out = f"/// {about}\n"
    for suffix, values in ("NAMES", [spell(n) for n, _ in pairs]), ("TEXTS", [spell(t) for _, t in pairs]):
        lines, line = [], "   "
        for value in values:
            if len(line) + len(value) > 130:
                lines.append(line)
                line = "   "
            line += f" {value},"
        out += f"{"" if name == "TEX" else "priv "}const {name}_{suffix}: [str; {len(pairs)}] = [\n" + "\n".join([*lines, line]) + "\n]\n\n"
    return out


dingbats = " ".join(line.strip().replace(";", " ") for line in Path(sys.argv[1]).read_text().splitlines() if line and line[0] != "#" and not line.startswith("space"))
out = """/// Names of symbols that the Adobe Glyph List does not have, or has for another purpose, and what they stand for.
/// Generated by tools/symbol_names.py (Zapf Dingbats: Adobe, BSD-3-Clause, see THIRD_PARTY_NOTICES.md); do not edit.
namespace pdf.read

"""
out += table("TEX", "The fonts of TeX.", TEX) + table("LASY", "The fonts of latexsym.", LASY) + table("DINGBATS", "Zapf Dingbats.", dingbats)
(Path(__file__).resolve().parent.parent / "pdf_read" / "tables_symbols.blood").write_text(out.rstrip("\n") + "\n")
