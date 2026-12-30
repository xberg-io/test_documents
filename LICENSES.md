# Licensing

`test_documents` is part of **xberg** (<https://github.com/xberg-io/xberg>), which is **MIT-licensed,
public, non-commercial open-source**. Kreuzberg, Inc.'s commercial product lives in a separate repo.

## What the MIT license covers

The repository's MIT `LICENSE` covers **our own work**: the corpus tooling
(`tools/benchmark-harness/scripts/*`), the `corpus_manifest.json`, this file, `ATTRIBUTIONS.md`, and
`README.md`. It does **not** relicense third-party dataset content. Each source document and its
upstream ground truth **retain their own upstream license** (see the table below and
`ATTRIBUTIONS.md`). Our GFM-normalized ground truth is a derivative work carried under its source's
license.

## Government edicts

The corpus contains one municipal ordinance: City of Sugar Land, Texas, Ordinance No. 2197. The
ordinance's enacted legal text is classified as a US public-domain edict of government and is
therefore in the `vendor` class. Its citation, source, scope, and modifications are recorded in
`ATTRIBUTIONS.md` under _City of Sugar Land, Texas — Ordinance No. 2197_.

This classification is specific to that ordinance. Publication by a state or local government does
not by itself place a work in the public domain; agendas, minutes, staff reports, attachments, and
third-party submissions require their own copyright and redistribution review before inclusion.

## Redistribution policy

Datasets are handled by license class:

- **vendor** — permissively licensed (MIT / Apache-2.0 / CC-BY / CC0 / US public-domain). Source PDFs
  and ground truth are **committed** into this repo, with attribution in `ATTRIBUTIONS.md`.
- **reference** — non-commercial (CC-BY-NC), ShareAlike (CC-BY-SA / -NC-SA), or research-only terms.
  These are **not committed**. `build_corpus.py` fetches them to local staging on demand; they are
  used only for **non-commercial benchmarking** of this open-source library and are **never
  redistributed** here. Their manifest entries carry the source URL + license for provenance.

The isolated benchmark acquisition index also uses **reference-only** for files whose individual
content rights are unreviewed. A dataset or database license is not treated as a grant over every
included PDF. The acquisition tool writes original PDFs and raw annotations only to an external
cache, never to this repository or its public bucket; local use remains subject to the applicable
upstream terms. See `BENCHMARK_UPSTREAMS.md`.

This keeps the public MIT repo free of content it cannot redistribute, while still letting the
non-commercial benchmark use non-commercial data.

## Sources

| dataset                                                                                                                                                                                                                             | license                                                    | policy                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | -------------------------------------------- |
| [lazyc/READoc](https://huggingface.co/datasets/lazyc/READoc)                                                                                                                                                                        | MIT                                                        | per-doc                                      |
| [llamaindex/ParseBench](https://huggingface.co/datasets/llamaindex/ParseBench)                                                                                                                                                      | Apache-2.0 annotations; individual PDF rights unreviewed   | reference                                    |
| [allenai/olmOCR-bench](https://huggingface.co/datasets/allenai/olmOCR-bench)                                                                                                                                                        | ODC-BY-1.0 database; individual content rights unreviewed  | reference                                    |
| [bsmock/FinTabNet.c](https://huggingface.co/datasets/bsmock/FinTabNet.c)                                                                                                                                                            | CDLA-Permissive-2.0                                        | vendor                                       |
| [federalregister.gov](https://www.federalregister.gov)                                                                                                                                                                              | US-PD (17 U.S.C. §105)                                     | vendor                                       |
| [apache/tika](https://github.com/apache/tika) (WordPerfect)                                                                                                                                                                         | Apache-2.0                                                 | vendor                                       |
| [LibreOffice/core](https://github.com/LibreOffice/core) (writerperfect)                                                                                                                                                             | MPL-2.0                                                    | vendor                                       |
| [ross-spencer/opf-format-corpus](https://github.com/ross-spencer/opf-format-corpus)                                                                                                                                                 | CC0                                                        | vendor                                       |
| [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick)                                                                                                                                                               | ImageMagick (Apache-2.0-derivative)                        | vendor                                       |
| [ndl-lab/pdmocrdataset-part1](https://github.com/ndl-lab/pdmocrdataset-part1)                                                                                                                                                       | Public Domain Mark 1.0                                     | vendor                                       |
| [naver-clova-ix/cord-v2](https://huggingface.co/datasets/naver-clova-ix/cord-v2)                                                                                                                                                    | CC-BY-4.0                                                  | vendor                                       |
| [EUR-Lex](https://eur-lex.europa.eu) (72 PDFs, `pdf/eurlex/`)                                                                                                                                                                       | reuse under Commission Decision 2011/833/EU, attribution   | vendor                                       |
| [doc-analysis/XFUND](https://github.com/doc-analysis/XFUND)                                                                                                                                                                         | CC-BY-NC-SA-4.0                                            | reference (private bucket, `reference_ocr/`) |
| [opendatalab/OmniDocBench](https://huggingface.co/datasets/opendatalab/OmniDocBench)                                                                                                                                                | none (research use only, not commercial)                   | reference (private bucket, `reference_ocr/`) |
| [TextOCR](https://textvqa.org/textocr/)                                                                                                                                                                                             | CC-BY-4.0                                                  | vendor                                       |
| [ds4sd/DocLayNet](https://huggingface.co/datasets/ds4sd/DocLayNet-v1.1)                                                                                                                                                             | CDLA-Permissive-1.0                                        | vendor                                       |
| [executablebooks/MyST-NB](https://github.com/executablebooks/MyST-NB)                                                                                                                                                               | BSD-3-Clause                                               | vendor                                       |
| [google-research-datasets/hiertext](https://github.com/google-research-datasets/hiertext)                                                                                                                                           | CC-BY-SA-4.0                                               | reference (ShareAlike — not committed)       |
| regression corpus: [PubMed Central OA](https://europepmc.org), [Project Gutenberg](https://www.gutenberg.org), [govdocs1](https://digitalcorpora.org), [arXiv](https://arxiv.org)                                                   | CC-BY-4.0 / CC0 / US-PD, per document                      | vendor (1,816)                               |
| regression corpus, restricted subset                                                                                                                                                                                                | CC-BY-SA, CC-BY-NC*, arXiv nonexclusive-distrib            | reference (1,459, not committed)             |
| PDF regression pages: single pages from arXiv, PLOS, OpenStax, Project Gutenberg and US federal publications (GovInfo, Federal Register, IRS, NASA, NIST, USGS, FAA, SBA, Treasury), and synthetic pages generated for xberg issues | CC-BY-4.0 / CC0 / US-PD, per page                          | vendor (342)                                 |
| math corpus (136 documents, ~70 upstream projects)                                                                                                                                                                                  | MIT / Apache-2.0 / CC-BY / CC0 / US-PD / MPL-2.0           | vendor                                       |
| PDF regression pages, synthetic: generated by `scripts/build_section_sign_pages.py`, not cut from a document                                                                                                                        | CC0-1.0                                                    | vendor (8)                                   |
| PDF regression pages, synthetic: generated by `scripts/build_unclosed_dict_pages.py`, not cut from a document                                                                                                                       | CC0-1.0                                                    | vendor (2)                                   |
| PDF regression pages, synthetic: generated by `scripts/build_regression_pages_3710.py`, not cut from a document                                                                                                                     | CC0-1.0                                                    | vendor (7)                                   |
| Format sample documents, synthetic: each file that `scripts/build_format_samples.py` writes, invented text                                                                                                                          | CC0-1.0                                                    | vendor (63)                                  |
| math corpus, copyleft subset (12 documents)                                                                                                                                                                                         | CC-BY-SA / GPL / GFDL                                      | reference (not committed)                    |
| EPUB edge-case corpus (36 documents): Project Gutenberg, Standard Ebooks, IDPF, W3C epub-tests, epubcheck, epub.js, epublib, Internet Archive, synthesized                                                                          | US-PD / CC0 / W3C / BSD-3 / Apache-2.0 / MIT, per document | vendor                                       |
| City of Sugar Land, Texas, Ordinance No. 2197                                                                                                                                                                                       | US-PD, edict of government                                 | vendor                                       |
| [EvalMatch public corpus](https://evalmatch.com/#corpus) (27 files, `pdf/evalmatch/`, `images/evalmatch_*`): EvalMatch synthetic business documents plus pages of public US federal, arXiv and City of Austin documents             | as published by EvalMatch for benchmarking                 | vendor                                       |

Source-specific provenance is recorded in `ATTRIBUTIONS.md`. WordPerfect corpus provenance is in
`wordperfect/PROVENANCE.md`; math corpus provenance is in `MATH_PROVENANCE.md`; and EPUB edge-case
corpus provenance is in `EPUB_EDGE_CASES.md`; PDF regression page provenance is in
`REGRESSION_PAGES_PROVENANCE.md`; EvalMatch corpus provenance is in
`EVALMATCH_PROVENANCE.md`.
