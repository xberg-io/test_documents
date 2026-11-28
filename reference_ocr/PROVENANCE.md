# Reference fixtures (private bucket)

Licence-restricted OCR and PDF fixtures that must stay out of git and out of the public `xberg-test-documents`
bucket. Only this note, the pattern file and the lock (paths, sha256, sizes) are committed. The bytes live in
the private bucket `gs://xberg-benchmark-corpus` under `objects/<sha256>`, published and fetched with the
corpus tooling's private-corpus mode into the gitignored `.reference-ocr-cache/`, which the public publisher
refuses to enumerate.

```sh
python3 scripts/fetch_corpus.py --manifest reference_ocr/corpus.lock.json --root .reference-ocr-cache \
  --bucket xberg-benchmark-corpus --auth
python3 scripts/publish_corpus.py --bucket xberg-benchmark-corpus --root .reference-ocr-cache \
  --manifest reference_ocr/corpus.lock.json --patterns reference_ocr/corpus-patterns.txt
```

Fetching needs read access to the bucket (Application Default Credentials). Use is limited to
non-commercial benchmarking of the open-source library, per `LICENSES.md`; nothing here may be
redistributed.

## XFUND (`images/xfund_<lang>_01..20.jpg`)

- **Source:** <https://github.com/doc-analysis/XFUND>, release `v1.0`, `val` split, retrieved 2026-11-27.
- **Licence:** CC BY-NC-SA 4.0 (<https://creativecommons.org/licenses/by-nc-sa/4.0/>). Repository README: "The
  content of this project itself is licensed under the Attribution-NonCommercial-ShareAlike 4.0 International
  (CC BY-NC-SA 4.0)". Non-commercial and ShareAlike, so `reference` class.
- **Citation:** Xu et al., "XFUND: A Benchmark Dataset for Multilingual Visually Rich Form Understanding",
  Findings of ACL 2022.
- **Content:** form templates into which "human annotators manually fill synthetic information" (LayoutXLM
  paper, arXiv:2104.08836), not real personal records.
- **Selection:** the first 20 documents of each language's `val` split by file index (`<lang>_val_0..19`).
- **Images:** the release zip's JPEG bytes, unmodified.
- **Ground truth:** `ground_truth/jpg/xfund_<lang>_NN.{txt,md}`, identical text: every annotated entity's
  `text` (human transcription), entities grouped into visual lines by vertical overlap, lines top to bottom,
  entities left to right, joined by one space. Derived from CC BY-NC-SA annotations, so held under the same
  licence in the private bucket.

### Release assets

| asset | url | sha256 |
|---|---|---|
| `de.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/de.val.json> | `c51f7b1de2622ec404ac46a457bcf3dad57894df45962b3a2b23608a66c9f230` |
| `de.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/de.val.zip> | `13dd9929bf6854a4c6a97889c277358b803609043a1e35335a8e2a1ac3f3eccc` |
| `es.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/es.val.json> | `780acc900d7996210819ed4a205b32f64bc0e4ee3d1088de0e8e67fa7fe4139d` |
| `es.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/es.val.zip> | `8c0994e9132396d80175da9261dba5c3cb4f8083139b92c02bd30b4e5401aa0c` |
| `fr.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/fr.val.json> | `67f031aff9be4df9563dd3ef820e95ef9e62a25b8a6b1a22b4f247c60ea2356c` |
| `fr.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/fr.val.zip> | `596857f8b51ed827b0c7ef2160eeb05bfd3cf15de9edc9e53ef547834e8f39b0` |
| `it.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/it.val.json> | `3a3d505790607b7cf3e2c581c29ba317abec9a4059f04f378cbb8c3fba47bb7a` |
| `it.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/it.val.zip> | `4e2232d9abb562bbd2b394cf8a2932ceda20f7402eeb61a7ef65859bbead9d16` |
| `ja.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/ja.val.json> | `fd92f2482abbd3987ea56a944768e457da70ae909dee1e4121698ed76f5bd01f` |
| `ja.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/ja.val.zip> | `ede7df922809e2675965a513002c4cc24132e5c5df6770331e1496a46f4954cd` |
| `pt.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/pt.val.json> | `10fd07ef1d9f66b0d72e55cb329a0172eee408d62e6f1dd271e1ff1a95a06c7b` |
| `pt.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/pt.val.zip> | `4c50146dfa75afa3dcacf4c850fb54359bf28e221ffb779eb4957c4d226535f6` |
| `zh.val.json` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/zh.val.json> | `b11140881255916a16670ea5006295d0185b8376287aa4aa76ae4e1107f61e3d` |
| `zh.val.zip` | <https://github.com/doc-analysis/XFUND/releases/download/v1.0/zh.val.zip> | `a30e6e5c274ea8236c9b00c46ab96d59829a5bcd08baee966fa433028b644456` |

### Files

| file | lang | source | size | bytes | sha256 |
|---|---|---|---|---:|---|
| `images/xfund_zh_01.jpg` | zh | `zh_val_0.jpg` | 2480x3508 | 1615174 | `4636f88abc9c7ad301d438eb4325ea2653c34779bcab2f2a8cdc22ff3c85fd81` |
| `images/xfund_zh_02.jpg` | zh | `zh_val_1.jpg` | 2480x3508 | 1851132 | `f636f02d1d653a2c05ac5b04cafb25cd45aadf7c7a8172333c419987dba04147` |
| `images/xfund_zh_03.jpg` | zh | `zh_val_2.jpg` | 2480x3508 | 1282565 | `65367f49bbc348a085f2f862b0bae21650d2d73da5aeb00f6108719895c27a28` |
| `images/xfund_zh_04.jpg` | zh | `zh_val_3.jpg` | 2480x3508 | 1188355 | `2a1f0df4e404c8352e348b20018e97168f5e4fe92d770bf97df030b1ac82ab10` |
| `images/xfund_zh_05.jpg` | zh | `zh_val_4.jpg` | 2480x3508 | 760745 | `290685942ccdb28e568ab8df867c17b698dbb4de65ab3bbe1ed6770353a370dc` |
| `images/xfund_zh_06.jpg` | zh | `zh_val_5.jpg` | 2480x3508 | 1008439 | `ac085617d2fc5f3f4c767d8da972c05088f98fe6fa23f625457459f9affe4644` |
| `images/xfund_zh_07.jpg` | zh | `zh_val_6.jpg` | 2480x3508 | 1461207 | `0b5388e99f0e7b0b9dd576f294b639e523c11907df9ce135fd6723cfae501fe1` |
| `images/xfund_zh_08.jpg` | zh | `zh_val_7.jpg` | 2480x3508 | 1132362 | `89e5bd27f20c32925078395df514b7228a00e910b0af5de63c7bfc6e2ee6904d` |
| `images/xfund_zh_09.jpg` | zh | `zh_val_8.jpg` | 2480x3508 | 1680053 | `6f8b99ca280e8cf307176af0b7cf66aa62031b5d58c7ec8330c44d55d5203295` |
| `images/xfund_zh_10.jpg` | zh | `zh_val_9.jpg` | 2480x3508 | 1217983 | `fe1a95b6967e588dfad2f928836e421f9836cd39e816c363989f20a89f87a4c0` |
| `images/xfund_zh_11.jpg` | zh | `zh_val_10.jpg` | 2480x3508 | 1216246 | `d6f710f74e5a864a8d4069341459c3d009998afe39b1605558827979703dbd08` |
| `images/xfund_zh_12.jpg` | zh | `zh_val_11.jpg` | 3508x2480 | 895003 | `bae9ebbca3b649065de80d92a3b50b35c51137996e36e4d0558baa2493ef5465` |
| `images/xfund_zh_13.jpg` | zh | `zh_val_12.jpg` | 3508x2480 | 1167459 | `34d390c5758bca60204a5747936e480fbc1f1b4b9d6e4b00ac848282876aa4af` |
| `images/xfund_zh_14.jpg` | zh | `zh_val_13.jpg` | 2480x3508 | 793343 | `70d1a929fe6483c70137bbd5865c30616d9043db5c36d7db9bd5293fc454bd97` |
| `images/xfund_zh_15.jpg` | zh | `zh_val_14.jpg` | 2480x3508 | 1417724 | `fca9b52ccfad52d40df4b67365319df0db39e64ab0d4b0b0c23cf429290160c3` |
| `images/xfund_zh_16.jpg` | zh | `zh_val_15.jpg` | 2480x3508 | 1388832 | `1893e04e87f62965e88b5e40180e24e65eaa98184fe84e87c1856da889ffbad1` |
| `images/xfund_zh_17.jpg` | zh | `zh_val_16.jpg` | 2480x3508 | 1213778 | `434759681abf2ec525f840431f46842e221132d3e92e9f0953f969ac1764a5ec` |
| `images/xfund_zh_18.jpg` | zh | `zh_val_17.jpg` | 2480x3508 | 920114 | `6e4d418ca8bdd7e28c7d474c3d7f39ffb87a50fc457530f5f3e105a6273acb2d` |
| `images/xfund_zh_19.jpg` | zh | `zh_val_18.jpg` | 2480x3508 | 1604952 | `eb7c1711451ad6ce3fbc338054fd1f0c115252fba5c5e59d0d7fbd6343afdc80` |
| `images/xfund_zh_20.jpg` | zh | `zh_val_19.jpg` | 2480x3508 | 964172 | `29b4bcac5097c9610304bdb5906ff0aabe8b96929ce0f280cc7f22cf07c8ed6c` |
| `images/xfund_ja_01.jpg` | ja | `ja_val_0.jpg` | 3507x2550 | 848585 | `735863af44c005079919f7ec803f9120e48dfd2291913b6a592fc7462d7dd417` |
| `images/xfund_ja_02.jpg` | ja | `ja_val_1.jpg` | 2480x3508 | 608333 | `eea095bb875313b19101f461c200d1f4df17bb2444125c3997ff5eb0e5d8355a` |
| `images/xfund_ja_03.jpg` | ja | `ja_val_2.jpg` | 2480x3508 | 519629 | `65321f14d1030baf24195fa2c272c4edf8f71bbd8bf6083666447548776109aa` |
| `images/xfund_ja_04.jpg` | ja | `ja_val_3.jpg` | 2480x3508 | 335154 | `3927737bf6508d25141f4dbee70778a3498e49bcc343fad342952b09941bdfef` |
| `images/xfund_ja_05.jpg` | ja | `ja_val_4.jpg` | 2480x3508 | 740765 | `34bfbc71064f25757f50460b881eee79737308d7c84a1bf59fc55d93132e8f28` |
| `images/xfund_ja_06.jpg` | ja | `ja_val_5.jpg` | 2480x3508 | 413095 | `ac4386cd6099e932c2d316c1e636bbbc31940074137e0fc9d573e27661c85680` |
| `images/xfund_ja_07.jpg` | ja | `ja_val_6.jpg` | 2480x3508 | 365389 | `0a603851134271356aa267b89fc099f563c98bbc96681b7b80cee94fea04f403` |
| `images/xfund_ja_08.jpg` | ja | `ja_val_7.jpg` | 2480x3508 | 700222 | `7e48d940c5fccee17f91157a760681dd79e23df5633b65680b01bb90648e7017` |
| `images/xfund_ja_09.jpg` | ja | `ja_val_8.jpg` | 2480x3508 | 560025 | `6fc4402eb30c3925d7334303e4cd7110a3a00df87ee1f3e79cfc25edddd38fd5` |
| `images/xfund_ja_10.jpg` | ja | `ja_val_9.jpg` | 2480x3508 | 301350 | `fadf9d834c60e415ded71cd595c42cce4bbf3fff00fa2634de307dac7bad0d77` |
| `images/xfund_ja_11.jpg` | ja | `ja_val_10.jpg` | 2480x3508 | 662994 | `cca1b901d87bb376ddbe3df10d16e36e95199d4d70af33ccac38acc4125395b3` |
| `images/xfund_ja_12.jpg` | ja | `ja_val_11.jpg` | 2480x3508 | 393529 | `3259423fbe2e5ede3dc42470716b75b1aedb969df14d7e6ace59e7917f41c8b6` |
| `images/xfund_ja_13.jpg` | ja | `ja_val_12.jpg` | 2480x3508 | 705560 | `4a7d9171cdb98273168dc02aad7785dc5cae0806aca27a758cc96cd1407f2235` |
| `images/xfund_ja_14.jpg` | ja | `ja_val_13.jpg` | 2480x3508 | 392886 | `7003f2f477cf659495852431dd67fb23545d859628c960201f0ba77c55bbb3a4` |
| `images/xfund_ja_15.jpg` | ja | `ja_val_14.jpg` | 2480x3508 | 828086 | `faac18a2311a250abe43c9635ed76a1e079b2014bb9443066e73b36ce419c27b` |
| `images/xfund_ja_16.jpg` | ja | `ja_val_15.jpg` | 2480x3508 | 327158 | `0fac7c1f9d87b4e16a135b41eeec79b89c292c1bc49e1a9f6649aa8e12aa2542` |
| `images/xfund_ja_17.jpg` | ja | `ja_val_16.jpg` | 3507x2550 | 5487333 | `5f15d3fdf1444d48c51a1a334f08598dfb9fe4deec14c49a2220df5650da7c78` |
| `images/xfund_ja_18.jpg` | ja | `ja_val_17.jpg` | 2480x3508 | 820241 | `6edd1475f9418d5f35b3a377f7a60fc7537cc8cbb1d803ef2b362f4f23ce47c3` |
| `images/xfund_ja_19.jpg` | ja | `ja_val_18.jpg` | 2480x3508 | 566824 | `e3769bc71d5fd8be58bb21fe5ed3cac259ac72c122f73261ae15265ef44fc366` |
| `images/xfund_ja_20.jpg` | ja | `ja_val_19.jpg` | 2550x3507 | 598120 | `38a408e21e6867d343edd07d98109f1f6ca5f58628f732988debe49624a1805c` |
| `images/xfund_es_01.jpg` | es | `es_val_0.jpg` | 2480x3508 | 1006701 | `50c1a2bc117d9087c7e9b8bfbbee0dad1362f9bfe44cfd604ad52cfc25bb6496` |
| `images/xfund_es_02.jpg` | es | `es_val_1.jpg` | 2480x3508 | 2240370 | `6391e9616ad6b7535b8710713717492190a7263d6cd80d3254531a58d8804bbb` |
| `images/xfund_es_03.jpg` | es | `es_val_2.jpg` | 2480x3508 | 938365 | `395884d9cbdd4ab3b381b4debd8e7669c19625a4f942821cea267e48d0a79022` |
| `images/xfund_es_04.jpg` | es | `es_val_3.jpg` | 2480x3508 | 1239553 | `299c1e0c73a80ee4a20c041376fab2865ca729c8ec7b6e127dae1c2dc49356dc` |
| `images/xfund_es_05.jpg` | es | `es_val_4.jpg` | 2480x3508 | 663172 | `f88aaa4b3ad7bccf00f17d9e9e2f7c59aee22762c1944784f8d21420ebd331a6` |
| `images/xfund_es_06.jpg` | es | `es_val_5.jpg` | 2480x3508 | 1328972 | `45067c13051d520ab81df9202625ac5d04219e57ff1df5de5d093f9e6504582f` |
| `images/xfund_es_07.jpg` | es | `es_val_6.jpg` | 2480x3508 | 2291802 | `4f269f8c77afa7c608334b821402db781f82dfd8d3f97db906c795f19e98e582` |
| `images/xfund_es_08.jpg` | es | `es_val_7.jpg` | 2480x3508 | 2206963 | `2c3dead9e0226a50fc02f72d53cb78e494d06192d594ed1c1cf6ff2f1b7b355e` |
| `images/xfund_es_09.jpg` | es | `es_val_8.jpg` | 2480x3508 | 2531811 | `ac45598776f7456a010e8e30fd05bcf18797d5279becc84a7f399fa2674bc81e` |
| `images/xfund_es_10.jpg` | es | `es_val_9.jpg` | 2480x3508 | 1625274 | `fde97eea2d987bf3c2371ad16b588d780738eaa76944c2cdbb41a626b0cf0950` |
| `images/xfund_es_11.jpg` | es | `es_val_10.jpg` | 2480x3508 | 1303592 | `31188a05e69dbf39cb09b6c0a7e1305144d6704d00dae81cf8924500cd380d5b` |
| `images/xfund_es_12.jpg` | es | `es_val_11.jpg` | 2480x3508 | 1851215 | `5345c4c417293177b236ec0cdfda89553c1eb1986778e3cb4f45e593dd3954cb` |
| `images/xfund_es_13.jpg` | es | `es_val_12.jpg` | 2480x3508 | 1458951 | `eb4bc66b4fad916c79e64f8455f5b79bdc527234fb20377d79d857b379ca932a` |
| `images/xfund_es_14.jpg` | es | `es_val_13.jpg` | 2480x3508 | 1304602 | `5b5fd1858b608307cd4aca23a3116a09631213f9b60aca1c362778ceb6adf2e9` |
| `images/xfund_es_15.jpg` | es | `es_val_14.jpg` | 2480x3508 | 2102715 | `5059340c7319ab58852b5c2e55f686712f3f822e38604f11c9e8513bb7bb0b44` |
| `images/xfund_es_16.jpg` | es | `es_val_15.jpg` | 2480x3508 | 1183945 | `8b51ef978ae5cd126b1741c17308c213bbe7d3af3c26860f747cf53a9c5c5bc9` |
| `images/xfund_es_17.jpg` | es | `es_val_16.jpg` | 2480x3508 | 1337045 | `37604406f2bc2468d68dbaaebce1c539cf3af0c70e11a42e5ff7948338d4730b` |
| `images/xfund_es_18.jpg` | es | `es_val_17.jpg` | 2480x3508 | 937128 | `08044b7d3e4aab0b425f329e3595668ca3b1406cc3329e86b1b52051c09b9532` |
| `images/xfund_es_19.jpg` | es | `es_val_18.jpg` | 2480x3508 | 1768538 | `be6b428d3482e72eb7d3f9efff80781330a7b258c396d294a2aaf0d23b7aa470` |
| `images/xfund_es_20.jpg` | es | `es_val_19.jpg` | 2480x3508 | 1132519 | `46c03504cb96f4649d7f744234ff9fff26cc0bc9bb6db1611cb85ac4273728d6` |
| `images/xfund_fr_01.jpg` | fr | `fr_val_0.jpg` | 2480x3508 | 546202 | `e58b3254cda870402aad1db663c29da0d7c52d2945d889e661e745c51df786d7` |
| `images/xfund_fr_02.jpg` | fr | `fr_val_1.jpg` | 3508x2480 | 1865916 | `85ddc1fced813ddb2b425cb358c7fe1525078d5ba9468aed46555a293094a0ce` |
| `images/xfund_fr_03.jpg` | fr | `fr_val_2.jpg` | 2480x3508 | 357795 | `f6e369bd93138bf55b06bc662bde9e5f6a90515abddd8289dad9b9a56582d6e2` |
| `images/xfund_fr_04.jpg` | fr | `fr_val_3.jpg` | 2480x3508 | 652778 | `3381c558628ccc6e1b3aaa683c6c74d0cde44011c4601dbcd4817837b0c55338` |
| `images/xfund_fr_05.jpg` | fr | `fr_val_4.jpg` | 2480x3508 | 402891 | `76d9177bf1e175aa6ae506e53aa15a849136225e30675ff3efc210e96bb4523a` |
| `images/xfund_fr_06.jpg` | fr | `fr_val_5.jpg` | 2480x3508 | 409998 | `0b3a00f9f15e970aaf499171ba2362ac0653737d19700714bc103f368b732bcc` |
| `images/xfund_fr_07.jpg` | fr | `fr_val_6.jpg` | 2480x3508 | 395020 | `8fb7048075efebd2db057dbbdffcde2adf6341ef4090425c77995399d62a9773` |
| `images/xfund_fr_08.jpg` | fr | `fr_val_7.jpg` | 2480x3508 | 452204 | `da0e7f5c745ad043863523b3a85d7dad20ae7d919bd985aa1739a5ea7af75c29` |
| `images/xfund_fr_09.jpg` | fr | `fr_val_8.jpg` | 2480x3508 | 579608 | `6b788eaa499a14a4ade5bb41f63ba97de08a6e87b990de89fb62766b0e600d59` |
| `images/xfund_fr_10.jpg` | fr | `fr_val_9.jpg` | 2480x3508 | 363342 | `9a823946ddac361f923d2d43323ab75b41012ce315e8636f41b51e3fee66d6da` |
| `images/xfund_fr_11.jpg` | fr | `fr_val_10.jpg` | 2480x3508 | 479526 | `8e66366d4196b1506d566c79fcc7255bcd95d722c9cb2c6dcb650970c5791641` |
| `images/xfund_fr_12.jpg` | fr | `fr_val_11.jpg` | 2480x3508 | 565863 | `d988e05c7ffffe172ec81e8e92754e7711fa37ab7e9d79453ec10171ec3e3bf3` |
| `images/xfund_fr_13.jpg` | fr | `fr_val_12.jpg` | 2550x3507 | 377755 | `7b93712e6f8705c63f12b74564bfc231a804b081263c6e9a87f3b6062e33bb18` |
| `images/xfund_fr_14.jpg` | fr | `fr_val_13.jpg` | 2480x3508 | 560376 | `7831edd9421051d50432d8b4814843f06653ef7dbb76cbc1e6968a78591d2d5f` |
| `images/xfund_fr_15.jpg` | fr | `fr_val_14.jpg` | 2480x3508 | 561992 | `db1fc047a190744bb6c28877658691ed8df9238678a9afcb59bdcd73293a752a` |
| `images/xfund_fr_16.jpg` | fr | `fr_val_15.jpg` | 2480x3508 | 424088 | `dc9e0ca65007077aa17e837ea943ec005d2d6bb38eb4733acb2c9c5750f9b1e6` |
| `images/xfund_fr_17.jpg` | fr | `fr_val_16.jpg` | 2480x3508 | 688655 | `d22b336b0157a7e589fa8ec0a1a77208fa2a789812be3edd5fee02a576674e61` |
| `images/xfund_fr_18.jpg` | fr | `fr_val_17.jpg` | 2480x3508 | 817636 | `b0a0d9cb5e875ea4d870db55391d7b31af6f6b2fc16831a0867c8fe699d63e05` |
| `images/xfund_fr_19.jpg` | fr | `fr_val_18.jpg` | 2480x3508 | 379067 | `34a8b3ff7012bea147e7021269c11aaaf6599872b3fc8422ae35341fd7a6143c` |
| `images/xfund_fr_20.jpg` | fr | `fr_val_19.jpg` | 2480x3508 | 912125 | `19906cc86ecb45ec184e0da212467ff31c6a28f134016320a8706a208c94e80a` |
| `images/xfund_it_01.jpg` | it | `it_val_0.jpg` | 2480x3508 | 591976 | `e81642ace03cc990075bec5f9d74f5a7e917548710a5a220f71284836e55778a` |
| `images/xfund_it_02.jpg` | it | `it_val_1.jpg` | 2480x3508 | 625438 | `65951727292599ab5a2f259d864e834264a325b55048d0c29c84a52c30e6a1e2` |
| `images/xfund_it_03.jpg` | it | `it_val_2.jpg` | 2480x3508 | 665601 | `f61552a15704ff6d8a8df727aca063de51caff61de196bb3ec0a078d3859971b` |
| `images/xfund_it_04.jpg` | it | `it_val_3.jpg` | 2480x3508 | 707627 | `2a465bfbeb366d4c277e8b6821f94c662e7b49ff81cceac5ebb008d1202b807b` |
| `images/xfund_it_05.jpg` | it | `it_val_4.jpg` | 2480x3508 | 860604 | `7ebb48ae4a895175aa8970c6c86de97c3219dfd1ae1e94b51b857828909d2f18` |
| `images/xfund_it_06.jpg` | it | `it_val_5.jpg` | 2480x3508 | 719329 | `0bdccbb9b338596e4691752e1cca122152bde0235413523356981401d1f6e4f7` |
| `images/xfund_it_07.jpg` | it | `it_val_6.jpg` | 2480x3508 | 731219 | `96d6bd5961b83c337759e3644201e6acad4208c8d152464ab5087a063ac50e14` |
| `images/xfund_it_08.jpg` | it | `it_val_7.jpg` | 2480x3508 | 639399 | `d4800f3b6e063dba39ed9a5a7693bb9b36e109778aa01d5654ace38914e0d9fd` |
| `images/xfund_it_09.jpg` | it | `it_val_8.jpg` | 2480x3508 | 481730 | `6f695d5074292790bb5df40cd35f4b6d2e86cec2e0d4ee2104eecf58cfa86328` |
| `images/xfund_it_10.jpg` | it | `it_val_9.jpg` | 2480x3508 | 539460 | `a15e8b684a380751127bb1cf1b77cb400c32ad0b3b07253e9ff3fcbb1bf2716a` |
| `images/xfund_it_11.jpg` | it | `it_val_10.jpg` | 2480x3508 | 913608 | `96c54c05f1e2972164de97e89ad45312f17dc19e6087847fcd325db299aba7d6` |
| `images/xfund_it_12.jpg` | it | `it_val_11.jpg` | 2480x3508 | 704351 | `d12ff8a6ad49de7fa0e048e1e731ed07412b9a6eb41752edf86c08058b1a748b` |
| `images/xfund_it_13.jpg` | it | `it_val_12.jpg` | 2480x3508 | 682977 | `8294919a326bf36cc6d41b7515cf26d36300879fc60cfd9832801da8d171fefc` |
| `images/xfund_it_14.jpg` | it | `it_val_13.jpg` | 2480x3508 | 381232 | `7f3ee0b2a3bc3a02a48599cea84b4bceab3cc033431b68b7381e35716d615810` |
| `images/xfund_it_15.jpg` | it | `it_val_14.jpg` | 2480x3508 | 564125 | `d4cb5b218defc357926a31309c9293f814b69699ca839d506961354b8f223c41` |
| `images/xfund_it_16.jpg` | it | `it_val_15.jpg` | 2480x3508 | 700079 | `df0286704ea482aad37ed1abc478e0e751cf047e2026f74e29c24aa273635402` |
| `images/xfund_it_17.jpg` | it | `it_val_16.jpg` | 2480x3508 | 813846 | `cecb6cceb81aedb42108403985ed82b9980d29fd034936fc7dd6ebdcf526d275` |
| `images/xfund_it_18.jpg` | it | `it_val_17.jpg` | 2480x3508 | 854086 | `b6cc3138a89afe9b162f4f5a522507d9825c2a2526a5562ae3cdec7e65c2eed0` |
| `images/xfund_it_19.jpg` | it | `it_val_18.jpg` | 2480x3508 | 499577 | `2d58708fdfcfc32f0cf2e4741e415de8e75460a47de247cb305ab967d8105b7c` |
| `images/xfund_it_20.jpg` | it | `it_val_19.jpg` | 2480x3508 | 515693 | `1c2fb193e504b05d493dd73ae14b807ff14527a16ba516d29dd850bf9e727caa` |
| `images/xfund_de_01.jpg` | de | `de_val_0.jpg` | 2480x3508 | 2106284 | `fd1b96cd7c1e9f2af1b8022e75fc06a211742aa16ee9ec97e16665966e0db91e` |
| `images/xfund_de_02.jpg` | de | `de_val_1.jpg` | 2480x3508 | 1438921 | `4a2ee3606bfdf568cab1732ad7cb8a7940c207e4b00b77b927095e63e0565524` |
| `images/xfund_de_03.jpg` | de | `de_val_2.jpg` | 2480x3508 | 1344449 | `dd54e243b1d6f629d216531cd24613459e00c576c3c8ac1b496d453a41e3b26e` |
| `images/xfund_de_04.jpg` | de | `de_val_3.jpg` | 2480x3508 | 734394 | `a05ca0c22cf98690cc1e50d9cdd03706c6df928e1d2c6e9f419e4f1a7dc5ad26` |
| `images/xfund_de_05.jpg` | de | `de_val_4.jpg` | 2480x3508 | 710302 | `bda791eaac3908a1902d275fb11a77967335cac5b11bf982620b1369c771c251` |
| `images/xfund_de_06.jpg` | de | `de_val_5.jpg` | 2480x3508 | 1050057 | `2acf76f4c43be7f52ca7349adb7edb3a1fec8a2fbda274e8c1e42b2b42204963` |
| `images/xfund_de_07.jpg` | de | `de_val_6.jpg` | 2480x3508 | 874293 | `17431d03383a27c193abf22f30fd0ad89a3953ef747b89a16e86bc96a158cb7c` |
| `images/xfund_de_08.jpg` | de | `de_val_7.jpg` | 2480x3508 | 1276006 | `1e56f7243a112fe979a0fd2056085f8ac91ee18acc54647babcdc52d9464050d` |
| `images/xfund_de_09.jpg` | de | `de_val_8.jpg` | 2480x3508 | 1306763 | `30fb1d7745d6f68a2b8896bbcf8d3d84d119a4cf3032472623869d0fb6ca1c42` |
| `images/xfund_de_10.jpg` | de | `de_val_9.jpg` | 2480x3508 | 2460421 | `bd09ad26099ecdc719c504dd43cf14665665c2309216048b2cc85d7c7ec0ea9b` |
| `images/xfund_de_11.jpg` | de | `de_val_10.jpg` | 2480x3508 | 888641 | `ff8623ed9d35631be3d6b6c7d88c0f6243bacdaf3dee9274afef47fa2f894d6e` |
| `images/xfund_de_12.jpg` | de | `de_val_11.jpg` | 2480x3508 | 1794317 | `26a6f813e2f89129b20147a1d27ab4b4a7a04a776a8f3cae6ce5cad60495b272` |
| `images/xfund_de_13.jpg` | de | `de_val_12.jpg` | 2480x3508 | 2124128 | `8a7296aa19265c8c0a8b13823669c1ebf7c0b6944aac13f76410a4191371ee3c` |
| `images/xfund_de_14.jpg` | de | `de_val_13.jpg` | 2480x3508 | 783083 | `6e5abfe6ffc862d664ec27ab5b7429bc6373e5e2b6d43ce6d5e4fe55adac7c0a` |
| `images/xfund_de_15.jpg` | de | `de_val_14.jpg` | 2480x3508 | 1584525 | `f5effaf954715274e569819982701806ad54f4e4d2f7736c926e230b18f47219` |
| `images/xfund_de_16.jpg` | de | `de_val_15.jpg` | 2480x3508 | 1568472 | `001f6039696fc0139830d1f6d867dbd8ff4aa0a38e49901a00ea98885f11abdf` |
| `images/xfund_de_17.jpg` | de | `de_val_16.jpg` | 2480x3508 | 1468244 | `5905baf9c515ce2365ae679ad494fd95f10f2a82da2058b8db03ea23d2ff7e23` |
| `images/xfund_de_18.jpg` | de | `de_val_17.jpg` | 2480x3508 | 1430562 | `bc16177f8ead508c32a5d15bf96ea9732aa43cfebef27be1ae5c72d2ecb64521` |
| `images/xfund_de_19.jpg` | de | `de_val_18.jpg` | 2480x3508 | 2391927 | `4fe7fe1a0084baddd2fc6b96132e19606b2fee3d51216d459011cc587f7155ab` |
| `images/xfund_de_20.jpg` | de | `de_val_19.jpg` | 2480x3508 | 1727592 | `3af7e1cf74d8ab0efd26920e82fa9811ab813ce994eb7bc1bc8416dabe1d8939` |
| `images/xfund_pt_01.jpg` | pt | `pt_val_0.jpg` | 2480x3508 | 720366 | `e549cce7ca4963a15803bd62d701864149e94177ef032277d3434328ea2f37b8` |
| `images/xfund_pt_02.jpg` | pt | `pt_val_1.jpg` | 2480x3508 | 663844 | `628069000aae873264bd3b63f2f001d34095b28ee7defcb1033bdc918e440969` |
| `images/xfund_pt_03.jpg` | pt | `pt_val_2.jpg` | 2480x3508 | 702609 | `fd29c5491dd7044a82443edfe0b7bfe8a485edea301737935cfa367abb6d9d68` |
| `images/xfund_pt_04.jpg` | pt | `pt_val_3.jpg` | 2480x3508 | 564216 | `32225892348cc711df7e90833de8c50ce529c91cea68af1dc9a1c9a65c3399b4` |
| `images/xfund_pt_05.jpg` | pt | `pt_val_4.jpg` | 2480x3508 | 580797 | `6efd66872071244f8c61fc7637a342bf3491b222699ec5455b02ec7e9ce9904a` |
| `images/xfund_pt_06.jpg` | pt | `pt_val_5.jpg` | 2480x3508 | 600373 | `10e79831e0f2d090f1c145db02489a80cc39d5659c58d038563c7fc9e07f89dc` |
| `images/xfund_pt_07.jpg` | pt | `pt_val_6.jpg` | 2480x3508 | 337166 | `86eff7790b5413e1a251467934c744ebb74d6a32f32cf2df68905888c4af6ce0` |
| `images/xfund_pt_08.jpg` | pt | `pt_val_7.jpg` | 2480x3508 | 616662 | `d969e6721dcb098f60faa07303f83ae730277f4175a974f028a5bc875c211ad6` |
| `images/xfund_pt_09.jpg` | pt | `pt_val_8.jpg` | 2480x3508 | 1012256 | `696a34aebdf68045e90fb54b081c8cae8fc3180694053c780fb372848f429d06` |
| `images/xfund_pt_10.jpg` | pt | `pt_val_9.jpg` | 2480x3508 | 728916 | `9610967758fd9fce7aa75b762ab0726c40e4415b554395426c6107698bb67c1d` |
| `images/xfund_pt_11.jpg` | pt | `pt_val_10.jpg` | 2480x3508 | 586617 | `86052b614b153a0ca9646bbe3291c7e47fef20795d297fbbf443c1388e19e7c4` |
| `images/xfund_pt_12.jpg` | pt | `pt_val_11.jpg` | 2480x3508 | 602159 | `d737e40746bb3122d8480d70146470c21aa2f42a9666275c948ace45306a4f7e` |
| `images/xfund_pt_13.jpg` | pt | `pt_val_12.jpg` | 2480x3508 | 523388 | `73f711656389abcaf0108147ddde2113a54e3ba0ebd6ca101d7732afe60c9277` |
| `images/xfund_pt_14.jpg` | pt | `pt_val_13.jpg` | 2480x3508 | 459180 | `6f247c563d48d17164793d64e1f66bf5263ee5657e13c79d5ec9a27f1b8387e7` |
| `images/xfund_pt_15.jpg` | pt | `pt_val_14.jpg` | 2480x3508 | 560940 | `da37cbef687bc59507ca79b87f66218b26d09f2f524a03de7c4a58c35a5ca5df` |
| `images/xfund_pt_16.jpg` | pt | `pt_val_15.jpg` | 2480x3508 | 284552 | `e063626735315df6387b130a58d18c177a19a8c83bc7f035a756da25e8baa567` |
| `images/xfund_pt_17.jpg` | pt | `pt_val_16.jpg` | 2480x3508 | 690259 | `cf5da0082500e82882549d77cfc7fde4f7d08b434f3ded1976f9b9facc1fb858` |
| `images/xfund_pt_18.jpg` | pt | `pt_val_17.jpg` | 2480x3508 | 912887 | `b1b45909d3a798d5494ce2374da33d1876b45d79199c7c3391cdc176ff42ed09` |
| `images/xfund_pt_19.jpg` | pt | `pt_val_18.jpg` | 2480x3508 | 641946 | `32f83c46119562cfef0c960f64ca0c301521e6106252feb6645cf63cccc40ad1` |
| `images/xfund_pt_20.jpg` | pt | `pt_val_19.jpg` | 2480x3508 | 615897 | `21454dc68f82e1d6af3c04433c084810c9adf9ebcde81daf2a5e2df40eb6a908` |

## OmniDocBench (`omnidocbench/`)

- **Source:** <https://huggingface.co/datasets/opendatalab/OmniDocBench>. Annotations: v1.6 `OmniDocBench.json`
  at revision `aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec`. PDFs: `ori_pdfs/` at revision
  `f5f559bddf50e36f7f9899d842d0006f13ce8afc`, the last revision before v1.5 deleted the original PDFs. Ground-truth
  rules follow the upstream evaluator <https://github.com/opendatalab/OmniDocBench> at
  `baf13e5a009cb3bc7400ab7891b6a05d7fd330b7`. Retrieved 2026-11-28; every downloaded file was checked against the
  pinned Hub tree (`scripts/data/benchmark-upstreams.json`, namespace `omnidocbench-v1`).
- **Licence:** none. The dataset card declares no licence and states "The dataset is for research purposes only
  and not for commercial use"; the PDFs are third-party documents "collected from public online channels and
  community user contributions". So `reference` class: held only in the private bucket, never in git or the
  public bucket.
- **Citation:** Ouyang et al., "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive
  Annotations", arXiv:2412.07626.
- **Selection:** 150 pages, made by xberg's `tools/benchmark-harness/scripts/import_omnidocbench.py --stratify`
  (seed 20261128) and frozen in xberg's `tools/benchmark-harness/cohorts/omnidocbench-v1.selection.json`. A page
  goes to the `native` cohort (100) when `pdftotext -l 1` yields at least 50 non-space characters, otherwise to
  the `ocr` cohort (50); each cohort is stratified by data source x language x layout.
- **PDFs:** `omnidocbench/pdf/<fixture>.pdf`, the upstream `ori_pdfs/` bytes, unmodified.
- **Ground truth:** `omnidocbench/ground_truth/pdf/<fixture>.{md,txt,html,structural.json,formulas.json,
  ignorable.json,layout.json}`, derived from the OmniDocBench annotations (text, tables, formulas, ignorable
  headers/footers/captions, and the original annotations), so held under the same restriction.

### Files

| file | cohort | source page | data source | language | bytes | sha256 |
|---|---|---|---|---|---:|---|
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_120.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_120.pdf` | PPT2PDF | en_ch_mixed | 1718958 | `0007ff95ba771fa9b47cb0ab1d15d6294991065119d698458189a26bb1c4f605` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_5945.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_5945.pdf` | PPT2PDF | en_ch_mixed | 268298 | `adc86cffeed44d0c81e182adcc209f7acff0f935aaf5d15d03c087a70a7b2f62` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_SE20_pdf_2_eb2d3060.pdf` | native | `ori_pdfs/yanbaopptmerge_SE20.pdf_2.pdf` | PPT2PDF | english | 280543 | `e7514078fa559a2548db04568a20b9c6413d4a5749dec726b6ba2a2576bf6208` |
| `omnidocbench/pdf/omnidoc_yanbaor2_yanbaoPPT_916.pdf` | native | `ori_pdfs/yanbaor2_yanbaoPPT_916.pdf` | PPT2PDF | simplified_chinese | 347345 | `5c23a864794a68d8544b53cb43f0928dccb351139b7ef746597eba36e9c76e0c` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_1090.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_1090.pdf` | PPT2PDF | simplified_chinese | 2188735 | `f1517f6fd0cacc97beb7d6a5e0393e0b63d66d4897fc63f0536a1c3fc11d57a4` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_2460.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_2460.pdf` | PPT2PDF | simplified_chinese | 954665 | `01b83d51690aead574dcb78dd4df4292023e9cf39666a118d9de70ba9190814d` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_1225.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_1225.pdf` | PPT2PDF | simplified_chinese | 742501 | `ba030411c0f40560041d3536fac7f121b1ab787dc631b0f8729258754d40dacc` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_1820.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_1820.pdf` | PPT2PDF | simplified_chinese | 2414790 | `42bb0ad9d6b2f6624883788778f8ea4b04867e4aa36e0c7f56c8a1742e7c2aa4` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_2545.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_2545.pdf` | PPT2PDF | simplified_chinese | 361666 | `69616c223d1598eae4693e5df82cc571cbd51cccaa88013de734c79532abc655` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_2950.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_2950.pdf` | PPT2PDF | simplified_chinese | 791792 | `38b5987efbe636af008c62214f0f11da4e6859417413a7bcb24d0f65fb4798f6` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_4285.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_4285.pdf` | PPT2PDF | simplified_chinese | 725605 | `7289bba7ca09185b880ffe0a927d4db5b7e212be7f7bf82bf439a54bc7104da9` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_4460.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_4460.pdf` | PPT2PDF | simplified_chinese | 1024331 | `13552a1bb9a196cc1101f3bd2bfbd01fab539fe585537e3a3155cfae9f35bac8` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_4660.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_4660.pdf` | PPT2PDF | simplified_chinese | 1991836 | `18ed77e4fe2648be4bcddba49e538241386b08bfb47fe0e6a67c9e407b560a78` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_685.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_685.pdf` | PPT2PDF | simplified_chinese | 636610 | `8271235235cf5f623111fe436ee4a3ae4a17dc686f078180523526b15f2d1da7` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_70.pdf` | native | `ori_pdfs/yanbaopptmerge_yanbaoPPT_70.pdf` | PPT2PDF | simplified_chinese | 487176 | `951189deca4fe74a72ae3d8d584dde9b36ce85d8ee8affd6d1417645a6d260f1` |
| `omnidocbench/pdf/omnidoc_yanbaor2_5e0df1ef7b30d8982c5cd3665f60d5b7a92d3ba7bb1b76c61b8a01777cebc7a6_pdf_19_410ddbf3.pdf` | native | `ori_pdfs/yanbaor2_5e0df1ef7b30d8982c5cd3665f60d5b7a92d3ba7bb1b76c61b8a01777cebc7a6.pdf_19.pdf` | PPT2PDF | simplified_chinese | 237274 | `0ca45b1f5444887df198aaf9188eb5dac78f3f5886ac60ab2988cfd8e0c5937d` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-j_msec_2003_09_055_pdf_1_c50bc295.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-j.msec.2003.09.055.pdf_1.pdf` | academic_literature | english | 60765 | `da81c066df3bedbfc2bcad93d2a53798e0290ebb22118b14a3b659fd354648b7` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-s0167-8655_2801_2900019-8_pdf_10_a550e863.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-s0167-8655%2801%2900019-8.pdf_10.pdf` | academic_literature | english | 20337 | `eefed7644724e57599141c1071affcac61b3fc5682fb83f6bc74e21acab195bf` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-s10653-010-9369-8_pdf_11_b31a0502.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-s10653-010-9369-8.pdf_11.pdf` | academic_literature | english | 68943 | `76fbdb849c0baf704da802a34cf24b31eeaf6e5526a30ef252f6856bec05ed2a` |
| `omnidocbench/pdf/omnidoc_scihub_jee_2Ftoaa103_pdf_2_2674d391.pdf` | native | `ori_pdfs/scihub_jee%2Ftoaa103.pdf_2.pdf` | academic_literature | english | 81456 | `46c541eb0aed2b7c199e0e6bb0d3d077c0107e93f5367cfc90f426553f92d816` |
| `omnidocbench/pdf/omnidoc_scihub_mol_66_4_921_pdf_1_5ed040e8.pdf` | native | `ori_pdfs/scihub_mol.66.4.921.pdf_1.pdf` | academic_literature | english | 27517 | `6e936132c4d72373a17512a2cdbeecb24f2f73c5831bc4d070bad94600b76d92` |
| `omnidocbench/pdf/omnidoc_scihub_pssa_201330411_pdf_0_5b076ece.pdf` | native | `ori_pdfs/scihub_pssa.201330411.pdf_0.pdf` | academic_literature | english | 82725 | `b9aefb184d4f858b748961960c2d571417d1918b6efe37866970eebf8532022d` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-ajhb_10190_pdf_5_f8730adf.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-ajhb.10190.pdf_5.pdf` | academic_literature | english | 57078 | `ba414cec4ac293e7a2ffdf4636ceac94a56ab3275589e902ff24266ee04ee2c9` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-j_physletb_2004_02_015_pdf_4_deb60bbd.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-j.physletb.2004.02.015.pdf_4.pdf` | academic_literature | english | 42519 | `07d304704f6ecd51eaf1f8eade7eade70b991f4925c4d97ac0442a24a0ce3fa1` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-s00128-007-9344-y_pdf_5_b87adf01.pdf` | native | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-s00128-007-9344-y.pdf_5.pdf` | academic_literature | english | 64098 | `f69c96ca299eee248f42676eff0b82a29edd03edc922dffec09134d056a118c7` |
| `omnidocbench/pdf/omnidoc_scihub_j_1528-1167_2008_01552_x_pdf_3_2681144f.pdf` | native | `ori_pdfs/scihub_j.1528-1167.2008.01552.x.pdf_3.pdf` | academic_literature | english | 45740 | `819a05a0d491dff85316f6dd4869082b4750af8ff574c962d57bb2ddc2d163e8` |
| `omnidocbench/pdf/omnidoc_scihub_s00586-010-1656-7_pdf_3_0f333610.pdf` | native | `ori_pdfs/scihub_s00586-010-1656-7.pdf_3.pdf` | academic_literature | english | 64092 | `7960e250819ce6c754bb2ed43e5f1cdaa6b1b3920c8e70de2475c12cb8314ec9` |
| `omnidocbench/pdf/omnidoc_scihub_s00894-012-1568-z_pdf_2_43336cfd.pdf` | native | `ori_pdfs/scihub_s00894-012-1568-z.pdf_2.pdf` | academic_literature | english | 93176 | `fb585064954cbacee2695a47cb17c44dfb6ba1eefd3337988b2d78d1ac730e92` |
| `omnidocbench/pdf/omnidoc_scihub_s00381-021-05138-3_pdf_3_b14554b6.pdf` | native | `ori_pdfs/scihub_s00381-021-05138-3.pdf_3.pdf` | academic_literature | english | 36832 | `c2c4406d990e7a0ebb1b2fc925889b8523ab6c0ff05291b151c4f8c01353ada3` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-the-eye-o_O-1995_2418_pdf_1_6f134a48.pdf` | native | `ori_pdfs/docstructbench_llm-raw-the-eye-o.O-1995_2418.pdf_1.pdf` | academic_literature | english | 11329 | `626fc456a0064ebd43a21936dab0b044a500f959bde3c11b1b7fbbcf9386d0b2` |
| `omnidocbench/pdf/omnidoc_yanbaor2_f832cad1f46c067198e9df95ae7b150213f16805037c1a5725e72245010d3e97_pdf_3_e6bf4953.pdf` | native | `ori_pdfs/yanbaor2_f832cad1f46c067198e9df95ae7b150213f16805037c1a5725e72245010d3e97.pdf_3.pdf` | book | en_ch_mixed | 310827 | `2a3c8a1b07808f9c328933332c1b96a4455c7f1ad592d1505b099952214ede2a` |
| `omnidocbench/pdf/omnidoc_yanbaor2_e2f6b15971d68a7f081216b0c0d8538cab413124fc8911f4db4fbb3d17f167c4_pdf_14_e72abe6c.pdf` | native | `ori_pdfs/yanbaor2_e2f6b15971d68a7f081216b0c0d8538cab413124fc8911f4db4fbb3d17f167c4.pdf_14.pdf` | book | english | 501182 | `774a60c22d9a5ec02c4727eb623087d2850c914f4bd945d12a6ed81f491f0b15` |
| `omnidocbench/pdf/omnidoc_yanbaor2_ey-political-guidelines-next-commission_pdf_14_b0c31ac4.pdf` | native | `ori_pdfs/yanbaor2_ey-political-guidelines-next-commission.pdf_14.pdf` | book | english | 591931 | `5c8554de167f9154f77b0cb78894bdbd334eba8c8d0717d8fd053eb04b11ac6b` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_math-134115_pdf_670_71186b95.pdf` | native | `ori_pdfs/jiaocaineedrop_math-134115.pdf_670.pdf` | book | english | 323653 | `a7f03f9f1bb90b445b7a55623ea213054c80222c68df44412d13a5bfe0597c18` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_e60b3b61281e87ddf42f9321a9e6ef9d_pdf_159_ece7f258.pdf` | native | `ori_pdfs/yanbaopptmerge_e60b3b61281e87ddf42f9321a9e6ef9d.pdf_159.pdf` | book | english | 112698 | `668ae702c9de730f45d7ad2b73b6ab079a9651bd32fe8a552d6dbd02a9102b17` |
| `omnidocbench/pdf/omnidoc_docstructbench_enbook-zlib-o_O-17208435_pdf_105_5c9f1f59.pdf` | native | `ori_pdfs/docstructbench_enbook-zlib-o.O-17208435.pdf_105.pdf` | book | english | 72363 | `a53b50cb0d3dd33c43393f0d9031a19ffe6b3d3e41ae84f8512a882970599864` |
| `omnidocbench/pdf/omnidoc_yanbaor2_22297b092df74748ad1cd50ad9045024d5bac9f423854a04cc8dbfb428c4deb7_pdf_5_2176208b.pdf` | native | `ori_pdfs/yanbaor2_22297b092df74748ad1cd50ad9045024d5bac9f423854a04cc8dbfb428c4deb7.pdf_5.pdf` | book | simplified_chinese | 359949 | `0b0b2e471816e7ee019038ad6977b052ceaa6a592abba950c23c835dedd6e3f3` |
| `omnidocbench/pdf/omnidoc_docstructbench_dianzishu_zhongwenzaixian-o_O-63690689_pdf_134_a7715f7b.pdf` | native | `ori_pdfs/docstructbench_dianzishu_zhongwenzaixian-o.O-63690689.pdf_134.pdf` | book | simplified_chinese | 698600 | `4d5d95b1cc3d8e3a44cf1e2921811f3d86d4441762e8db107a79a1b7502c8e26` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_3928.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_3928.pdf` | book | simplified_chinese | 124220 | `37f3d19b0b43e1d439830a369f024168e583bfa5974e844659842e04e25ff905` |
| `omnidocbench/pdf/omnidoc_docstructbench_dianzishu_zhongwenzaixian-o_O-61465568_pdf_186_cf89f233.pdf` | native | `ori_pdfs/docstructbench_dianzishu_zhongwenzaixian-o.O-61465568.pdf_186.pdf` | book | simplified_chinese | 875896 | `ed55b41a855775f85cf14b506c4458bbc687d85a82dee05b473ac71928544e93` |
| `omnidocbench/pdf/omnidoc_docstructbench_dianzishu_zhongwenzaixian-o_O-61570078_pdf_315_d1456e13.pdf` | native | `ori_pdfs/docstructbench_dianzishu_zhongwenzaixian-o.O-61570078.pdf_315.pdf` | book | simplified_chinese | 943630 | `010018f60cb8eac06282017efc2ffc8d8c404815ec4cf08327ffd128116b8013` |
| `omnidocbench/pdf/omnidoc_docstructbench_dianzishu_zhongwenzaixian-o_O-63674848_pdf_101_ed34508b.pdf` | native | `ori_pdfs/docstructbench_dianzishu_zhongwenzaixian-o.O-63674848.pdf_101.pdf` | book | simplified_chinese | 1079162 | `f5df3f98eb609d9289afc102870be0804f5a7e6867e3d0abef0c1fa0fed89302` |
| `omnidocbench/pdf/omnidoc_docstructbench_dianzishu_zhongwenzaixian-o_O-63711094_pdf_56_3eca3649.pdf` | native | `ori_pdfs/docstructbench_dianzishu_zhongwenzaixian-o.O-63711094.pdf_56.pdf` | book | simplified_chinese | 311344 | `35b758c087b64fe5fc4ea94fd253c9a229115f5f051ffb3362f0caca5dcd85cb` |
| `omnidocbench/pdf/omnidoc_yanbaor2_0aa9545ccbc482a37e3b55c96897f0f24cee08bb80c7addfb0c219814af44a3b_pdf_27_d2c0a73c.pdf` | native | `ori_pdfs/yanbaor2_0aa9545ccbc482a37e3b55c96897f0f24cee08bb80c7addfb0c219814af44a3b.pdf_27.pdf` | book | simplified_chinese | 751955 | `d6c50d9ba4d39c555746e1f7a33d0db7a5796f79952c718b56c3d71c25ce405f` |
| `omnidocbench/pdf/omnidoc_yanbaor2_0ef01b835238626f3589faa671abdfb832f2b98987eadad53cb2e35699dcc039_pdf_13_2a4ba038.pdf` | native | `ori_pdfs/yanbaor2_0ef01b835238626f3589faa671abdfb832f2b98987eadad53cb2e35699dcc039.pdf_13.pdf` | book | simplified_chinese | 288823 | `634b860909d884680681f00d9242d56108600eaae80d256f8ad5b755571f3143` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1840.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1840.pdf` | colorful_textbook | en_ch_mixed | 196910 | `6262eb7494915b85e9ebb09b10fff4be72ea5759f3d844165b8e29cbbbf672dc` |
| `omnidocbench/pdf/omnidoc_docstructbench_enbook-zlib-o_O-17761417_pdf_894_97f83604.pdf` | native | `ori_pdfs/docstructbench_enbook-zlib-o.O-17761417.pdf_894.pdf` | colorful_textbook | english | 61921 | `af0bd68faf0a07db42bab22bc447ccad12f7c55f19d1606ba70342b771a5c303` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_glossary_pdf_7_490bfe6c.pdf` | native | `ori_pdfs/jiaocaineedrop_glossary.pdf_7.pdf` | colorful_textbook | english | 245809 | `56858f66776a599789ea5921b0d10ca66756479675161a8d32e1c975190cdf2a` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_chap10_pdf_8_4b61d03c.pdf` | native | `ori_pdfs/jiaocaineedrop_chap10.pdf_8.pdf` | colorful_textbook | english | 509603 | `fb5a9042ef2500fa564ec7aad5e9c515dcbc2279edd2a666bb5513c18cb22ee6` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_chem-97961_pdf_128_d14b4011.pdf` | native | `ori_pdfs/jiaocaineedrop_chem-97961.pdf_128.pdf` | colorful_textbook | english | 128074 | `da505c05016125daf9857409baa766eb93d28d126e521930dc5c35d65ad16553` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1417.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1417.pdf` | colorful_textbook | simplified_chinese | 918658 | `3639de99ae3aac6dbf79f6ee80d91286da2661cb4d193b75b51b174f4d1d7da9` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_541.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_541.pdf` | colorful_textbook | simplified_chinese | 158633 | `8f84799d7c3622115d506d2d52e98f869310a2d47644ec9d6aff4b119670abd3` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_472.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_472.pdf` | colorful_textbook | simplified_chinese | 1124423 | `eb4dca1be3107ddbfb266fd8af768b6fbd56a187d16233fc07056ec8bd385cd6` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2002.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2002.pdf` | colorful_textbook | simplified_chinese | 185255 | `f9fc4cbaf73a84348e6cdd438c0fac1ba2cb2232bcef5cc3ce12f6bd8c34b9ab` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2412.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2412.pdf` | colorful_textbook | simplified_chinese | 302058 | `9b809830c24b69ad59e2ffcba67b6e5785930509bcc175e5992da208c8521208` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_397.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_397.pdf` | exam_paper | en_ch_mixed | 95066 | `d62da633705870fe5b5925b2d11a338df370934847efac1e2795087b8440c9f6` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_Chapter9_pdf_46_f1088d40.pdf` | native | `ori_pdfs/jiaocaineedrop_Chapter9.pdf_46.pdf` | exam_paper | english | 151663 | `d42b649d2d40306fd037240f7244419a3396339a68cac760ddadef386fcf31ce` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-the-eye-o_O-Character_20Sheet_20-_20Form_20Fillable_pdf_2_29a5aa87.pdf` | native | `ori_pdfs/docstructbench_llm-raw-the-eye-o.O-Character%20Sheet%20-%20Form%20Fillable.pdf_2.pdf` | exam_paper | english | 67575 | `2b46fba0894753d842b074ad98152073226a6a8e41d5abab407f00684700eee0` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_AMC8_V5_pdf_64_f9f5eb60.pdf` | native | `ori_pdfs/jiaocaineedrop_AMC8_V5.pdf_64.pdf` | exam_paper | english | 466966 | `83edeb14dfaae5a441eac82e44b91c40a57b9ab797b94f4c9e329470a0619dfc` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_chap5_pdf_4_97b6b078.pdf` | native | `ori_pdfs/jiaocaineedrop_chap5.pdf_4.pdf` | exam_paper | english | 188469 | `49ef3f33107f1cf5c8dbb41e70f69017300f87c10c6725292bae2660f6070a80` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2193.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2193.pdf` | exam_paper | simplified_chinese | 2676122 | `285884593e30aee1fd5a31a132c322cecc4b5b077ee7fd6b89a01e8788511035` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2554.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2554.pdf` | exam_paper | simplified_chinese | 200224 | `1b8243b1cd63afc9d99abde8a33831ca330f89b731e0a6c2897db116fcd386b5` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_664.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_664.pdf` | exam_paper | simplified_chinese | 147814 | `8f149ceb413689b24ee39467e14dba60a388af6f8af8bea74a2b62ec6b9397d9` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_3146.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_3146.pdf` | exam_paper | simplified_chinese | 203841 | `69362ed1601ec782f4548a5bc59c33956d22219bee9e4b76c929d293383313f2` |
| `omnidocbench/pdf/omnidoc_yanbaor2_yanbaoPPT_5627.pdf` | native | `ori_pdfs/yanbaor2_yanbaoPPT_5627.pdf` | magazine | english | 31625 | `fc3e55b2e6a7c09ce4666ba6b126e3fc7289847669765471e9d5345c50b6098c` |
| `omnidocbench/pdf/omnidoc_yanbaor2_ey-icl-harnessing-the-power-of-data_pdf_13_36361eda.pdf` | native | `ori_pdfs/yanbaor2_ey-icl-harnessing-the-power-of-data.pdf_13.pdf` | magazine | english | 527061 | `836d3a2a5a4b9ae8d7ba29fdf58262f021e4ea406e2701d4479944e537d372a9` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-the-eye-o_O-TFT-Traveller_pdf_6_d312200c.pdf` | native | `ori_pdfs/docstructbench_llm-raw-the-eye-o.O-TFT-Traveller.pdf_6.pdf` | magazine | english | 120345 | `d35a25b85d08b14dbbb4b7c2343115c98291b26405cc2491395bfc73f5a3f7e7` |
| `omnidocbench/pdf/omnidoc_yanbaor2_yanbaoPPT_3745.pdf` | native | `ori_pdfs/yanbaor2_yanbaoPPT_3745.pdf` | magazine | english | 263584 | `ecca5604db4f8e62741204a430d7a1a1a0cb0819057d69ed5e47be5ca9badfdf` |
| `omnidocbench/pdf/omnidoc_docstructbench_enbook-zlib-o_O-21882649_pdf_3_b178d3f5.pdf` | native | `ori_pdfs/docstructbench_enbook-zlib-o.O-21882649.pdf_3.pdf` | magazine | english | 207747 | `9ad9cb41ab7947defc9cad5ab30c506d17c8fbc5c29aa7eda474ca9585df51d5` |
| `omnidocbench/pdf/omnidoc_yanbaor2_decf70a006d6f8f66725ead2f27b248a911016d258a236cefcdd26c6aff1d463_pdf_40_1846ed64.pdf` | native | `ori_pdfs/yanbaor2_decf70a006d6f8f66725ead2f27b248a911016d258a236cefcdd26c6aff1d463.pdf_40.pdf` | magazine | simplified_chinese | 956487 | `e03a8a040e7c474dc319ad653dcd4d5de22942e09898c939b4b88315f7409f0b` |
| `omnidocbench/pdf/omnidoc_yanbaor2_2bb182d656d09ada0534548b3ed375c020750a3e5e949d4ea0ea20536bcbeb20_pdf_0_2a8c4299.pdf` | native | `ori_pdfs/yanbaor2_2bb182d656d09ada0534548b3ed375c020750a3e5e949d4ea0ea20536bcbeb20.pdf_0.pdf` | magazine | simplified_chinese | 324482 | `0826b265b4cdc18b9093de65f213b3d657911b6c6c61a55567ff8f36641d356d` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1812.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1812.pdf` | magazine | simplified_chinese | 704810 | `a1d72a8d51662063f3820f7cc29cd82cb3b5a19334d3e4ed85f7445419188ee9` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_947.pdf` | native | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_947.pdf` | magazine | simplified_chinese | 786364 | `be33899a51ccc54dc3edd03e4b101a024c420fc25efdaf2a6379e07476f371d5` |
| `omnidocbench/pdf/omnidoc_yanbaor2_ec10ef335b55af1612e6ab51b5ebdff506d496da9eb8c17c74fe2751661c22f7_pdf_1_2e04cfa3.pdf` | native | `ori_pdfs/yanbaor2_ec10ef335b55af1612e6ab51b5ebdff506d496da9eb8c17c74fe2751661c22f7.pdf_1.pdf` | magazine | simplified_chinese | 437728 | `89e2c63236fe2925cd0ccfd5796d8e6ddbb59a5de9a9ee722ff319b08d60b341` |
| `omnidocbench/pdf/omnidoc_yanbaor2_bc193526614fd5857f7b5254e67bced76222cf3396b01e516303b92609a20075_pdf_14_43e38350.pdf` | native | `ori_pdfs/yanbaor2_bc193526614fd5857f7b5254e67bced76222cf3396b01e516303b92609a20075.pdf_14.pdf` | magazine | simplified_chinese | 524964 | `854410cce136c8f65ed87980eb1a1756197a0a8d4650d0cdd5834cf5a2444def` |
| `omnidocbench/pdf/omnidoc_yanbaor2_9be04f6bcbe2c6afc83f0751eb05e361872f9673ccd4bec49cf844c66f34bff0_pdf_19_683c30b9.pdf` | native | `ori_pdfs/yanbaor2_9be04f6bcbe2c6afc83f0751eb05e361872f9673ccd4bec49cf844c66f34bff0.pdf_19.pdf` | magazine | simplified_chinese | 765954 | `a1eb1759ef31bdd71020270d12a44884a10c6c5571b496fa844cf228726e35f8` |
| `omnidocbench/pdf/omnidoc_newspaper_fe5ed29024932fad071afc53807b16ba_4.pdf` | native | `ori_pdfs/newspaper_fe5ed29024932fad071afc53807b16ba_4.pdf` | newspaper | english | 30305 | `b6afa25a02c6e5fe274b9fcb106343b7f683aab84f20314d8fa066a4b95d3dd2` |
| `omnidocbench/pdf/omnidoc_newspaper_5e266dfd9c498cab274e12a7b4a75755_3.pdf` | native | `ori_pdfs/newspaper_5e266dfd9c498cab274e12a7b4a75755_3.pdf` | newspaper | english | 65227 | `60b2d9f4d1c2413743c2f331fb5d796fb46a993c43dc9d30516391132dcd7714` |
| `omnidocbench/pdf/omnidoc_newspaper_d4ed0f39df940849b16439f49873ff5c_1.pdf` | native | `ori_pdfs/newspaper_d4ed0f39df940849b16439f49873ff5c_1.pdf` | newspaper | english | 94849 | `aaaf6e4d9b66033de87dd650d0a0c9e01e1b2a86c352309e1db0cdc00de84e9d` |
| `omnidocbench/pdf/omnidoc_newspaper_d7fe1132386670993aae3dabc6247bc9_2.pdf` | native | `ori_pdfs/newspaper_d7fe1132386670993aae3dabc6247bc9_2.pdf` | newspaper | english | 76140 | `5e81302386d223db4965f02f4472e86f3430429d723bbeda3e62e1f209601d69` |
| `omnidocbench/pdf/omnidoc_newspaper_fe5ed29024932fad071afc53807b16ba_1.pdf` | native | `ori_pdfs/newspaper_fe5ed29024932fad071afc53807b16ba_1.pdf` | newspaper | english | 45402 | `8275c948efc2f0ccd199b715a4deb790f2cfe0a7c831f67a07ad6772ac98a05e` |
| `omnidocbench/pdf/omnidoc_newspaper_0b1bb8d03b4287eb95f67b68c2cf9f92_1.pdf` | native | `ori_pdfs/newspaper_0b1bb8d03b4287eb95f67b68c2cf9f92_1.pdf` | newspaper | simplified_chinese | 822366 | `3ea8d045f19b51adee8264e34351c5cdb55071f9df17b2f39ca855a63a4f0208` |
| `omnidocbench/pdf/omnidoc_newspaper_2140e879cd0d3c1b5ba2ea1e3a75aab6_1.pdf` | native | `ori_pdfs/newspaper_2140e879cd0d3c1b5ba2ea1e3a75aab6_1.pdf` | newspaper | simplified_chinese | 928600 | `6a8e84b650a5a084a8db1b336039a0c36019884d23ced0bd33781f9a24125150` |
| `omnidocbench/pdf/omnidoc_newspaper_26f4ed67a5e8922e7d42b35d317ebf4b_1.pdf` | native | `ori_pdfs/newspaper_26f4ed67a5e8922e7d42b35d317ebf4b_1.pdf` | newspaper | simplified_chinese | 2053868 | `d9c9f95b589210387305786bcac35dcdc473cd3227d234af39e89709f5494143` |
| `omnidocbench/pdf/omnidoc_newspaper_4b4ad1f6cba28a4844d7ffa9306223a4_1.pdf` | native | `ori_pdfs/newspaper_4b4ad1f6cba28a4844d7ffa9306223a4_1.pdf` | newspaper | simplified_chinese | 4045701 | `ca715997b6d475c6f5c3999d1f015a5ba8c818facd5249bea3abff3243197153` |
| `omnidocbench/pdf/omnidoc_newspaper_73fc8720a9b2798307ba43a8b8e47b5e_1.pdf` | native | `ori_pdfs/newspaper_73fc8720a9b2798307ba43a8b8e47b5e_1.pdf` | newspaper | simplified_chinese | 1316252 | `347ee4323fa18d585538083b363567d9d07423456f6556d14babbc7c9f29004d` |
| `omnidocbench/pdf/omnidoc_newspaper_75bb60c3be9959e1be400d6b8281fea1_1.pdf` | native | `ori_pdfs/newspaper_75bb60c3be9959e1be400d6b8281fea1_1.pdf` | newspaper | simplified_chinese | 1796275 | `2102ea53a85be1cfb87a6edeb021b05915e2e4688280a94b7a90412aa55a221c` |
| `omnidocbench/pdf/omnidoc_newspaper_7746db2ad2ea24c827eac60244375bbf_1.pdf` | native | `ori_pdfs/newspaper_7746db2ad2ea24c827eac60244375bbf_1.pdf` | newspaper | simplified_chinese | 925869 | `7993454fc1a9c21d9f2f506223b1802f8071f212afde34632ef9a283086d977a` |
| `omnidocbench/pdf/omnidoc_newspaper_b95d1d8eb0d756cc94a5d8b5db3cf69b_1.pdf` | native | `ori_pdfs/newspaper_b95d1d8eb0d756cc94a5d8b5db3cf69b_1.pdf` | newspaper | simplified_chinese | 1836438 | `4587103b8ee2e04329bd89d2e4a2badd8b68c964d01817db1ffd420b9b82ca94` |
| `omnidocbench/pdf/omnidoc_newspaper_fe2c8b45b2a086cd75984640bb3080e1_1.pdf` | native | `ori_pdfs/newspaper_fe2c8b45b2a086cd75984640bb3080e1_1.pdf` | newspaper | simplified_chinese | 1006296 | `1bdad37893e0787fdfcf0ce5de06c5e8a6bb532e2d34ef4b2d516c84f4666761` |
| `omnidocbench/pdf/omnidoc_eastmoney_34d623c64d12b5f02ffe4bff74f464b368270b1d6930192876bfe353d8fd6c30_pdf_0_3a87c032.pdf` | native | `ori_pdfs/eastmoney_34d623c64d12b5f02ffe4bff74f464b368270b1d6930192876bfe353d8fd6c30.pdf_0.pdf` | research_report | simplified_chinese | 193940 | `bbedff6c6da1b252bb82812fce5675441e9c371960626790237f6b7d396c4743` |
| `omnidocbench/pdf/omnidoc_yanbaor2_8072f7ea9b3083ff5e8f9bfbba591771e61115039c96fda1c8ea391a7570f098_pdf_5_ebe9df30.pdf` | native | `ori_pdfs/yanbaor2_8072f7ea9b3083ff5e8f9bfbba591771e61115039c96fda1c8ea391a7570f098.pdf_5.pdf` | research_report | simplified_chinese | 1053481 | `22e8b384eac925c53934e42af5463ce1a7508f352daa02bfe0a875186ab0647e` |
| `omnidocbench/pdf/omnidoc_eastmoney_7c25f92e2ab21d83e1eada0e40a68e3151e7c1c2d673ddb12b0242fa3ab931ab_pdf_13_9ca7b0f3.pdf` | native | `ori_pdfs/eastmoney_7c25f92e2ab21d83e1eada0e40a68e3151e7c1c2d673ddb12b0242fa3ab931ab.pdf_13.pdf` | research_report | simplified_chinese | 535563 | `efad338af6fff269c1dad1bf0c602fe19b7829e47483abe80a5a4bd9db550fe3` |
| `omnidocbench/pdf/omnidoc_eastmoney_8b3e01e3cd92a034f45945887a5170602774a8480effda5bd791451578a93b7d_pdf_5_1e411ff6.pdf` | native | `ori_pdfs/eastmoney_8b3e01e3cd92a034f45945887a5170602774a8480effda5bd791451578a93b7d.pdf_5.pdf` | research_report | simplified_chinese | 298719 | `98f10dc3645983412aafd0b5063d7e800e76dc0f2d7aeae413031bf99f805d1e` |
| `omnidocbench/pdf/omnidoc_eastmoney_c1c12db90c6ecfae16a8eafa49caecfbc0e5f5654140320fe127f7c09bde96c9_pdf_1_ce637eab.pdf` | native | `ori_pdfs/eastmoney_c1c12db90c6ecfae16a8eafa49caecfbc0e5f5654140320fe127f7c09bde96c9.pdf_1.pdf` | research_report | simplified_chinese | 244045 | `0906776399c870c18576bc04eeb4f1196bf782041a9257eb4616ac032e145610` |
| `omnidocbench/pdf/omnidoc_eastmoney_d08a4020e49029cf68b5dbf69e5ecaa40e969f918819c62579e5f4b1a357422f_pdf_3_1c8b2b31.pdf` | native | `ori_pdfs/eastmoney_d08a4020e49029cf68b5dbf69e5ecaa40e969f918819c62579e5f4b1a357422f.pdf_3.pdf` | research_report | simplified_chinese | 295638 | `5909137de825608058a4388da5e1538acc837b4eb7a22f8589d99135c1231560` |
| `omnidocbench/pdf/omnidoc_eastmoney_ea59610b9b1a8f0df46f7a89da1116cbf256c772e1148f26017991e28c8bca21_pdf_18_eb20e34c.pdf` | native | `ori_pdfs/eastmoney_ea59610b9b1a8f0df46f7a89da1116cbf256c772e1148f26017991e28c8bca21.pdf_18.pdf` | research_report | simplified_chinese | 239464 | `2149b46372aad49f40ea267f01ce65fdfbab883ad66e63006b3c467b0a1c76ca` |
| `omnidocbench/pdf/omnidoc_eastmoney_fca0676d8b0c4d3926a2d02229fa3372f87a45dbfbf7472773c6dbe04d35af65_pdf_3_3ffa05b6.pdf` | native | `ori_pdfs/eastmoney_fca0676d8b0c4d3926a2d02229fa3372f87a45dbfbf7472773c6dbe04d35af65.pdf_3.pdf` | research_report | simplified_chinese | 152852 | `602a08bf005b44a30bc8085c9b7c41eca4145b07510518f7cbdd09ff20a797a3` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_5473246b8da789b9bfdeef53a70c4d72afd480415d5cbcedb83d105856710328_pdf_8_1060dd8b.pdf` | native | `ori_pdfs/yanbaopptmerge_5473246b8da789b9bfdeef53a70c4d72afd480415d5cbcedb83d105856710328.pdf_8.pdf` | research_report | simplified_chinese | 247400 | `fd22e671d6d8a332ad070862f7ba0313cc11b4f948a8f3b3db0470e8ee3eaf86` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_baa6d02928efcac46ccf7dfd3859de565cfb0bea918ae0ec0eed50944a7c20b4_pdf_11_b14e3f08.pdf` | native | `ori_pdfs/yanbaopptmerge_baa6d02928efcac46ccf7dfd3859de565cfb0bea918ae0ec0eed50944a7c20b4.pdf_11.pdf` | research_report | simplified_chinese | 547697 | `fcd418fee8d33a80832a9e644951f2c184201188704021c65554227c27d878f6` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_485.pdf` | ocr | `ori_pdfs/yanbaopptmerge_yanbaoPPT_485.pdf` | PPT2PDF | english | 930396 | `0f43b39c908e5300e26d9aa1d1cf8bf2365705c671e10982373d0ccd0a494ad3` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_4150.pdf` | ocr | `ori_pdfs/yanbaopptmerge_yanbaoPPT_4150.pdf` | PPT2PDF | simplified_chinese | 801295 | `b1ea9e547e4eab13a859ba84cc5210248d9cea9939d45fdcb1c79bfce3ce5f6e` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_4710.pdf` | ocr | `ori_pdfs/yanbaopptmerge_yanbaoPPT_4710.pdf` | PPT2PDF | simplified_chinese | 552515 | `69c9ee1b1fda1eefd4fbd437b117f5ec61aaaccf4e9b523269f3c3810dff2cb8` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_yanbaoPPT_520.pdf` | ocr | `ori_pdfs/yanbaopptmerge_yanbaoPPT_520.pdf` | PPT2PDF | simplified_chinese | 394511 | `5d5b0681eb8543a09f0c60ad10eee1b18b535101be50b38505778799a13b5abf` |
| `omnidocbench/pdf/omnidoc_docstructbench_llm-raw-scihub-o_O-s001280000131_pdf_5_1edc9467.pdf` | ocr | `ori_pdfs/docstructbench_llm-raw-scihub-o.O-s001280000131.pdf_5.pdf` | book | english | 29948 | `d8be9c3ae30a68de8c0b9a8c3c2f7be3bc42d5ad8c516144527ab7427101e1cd` |
| `omnidocbench/pdf/omnidoc_yanbaor2_yanbaoPPT_2432.pdf` | ocr | `ori_pdfs/yanbaor2_yanbaoPPT_2432.pdf` | book | simplified_chinese | 238877 | `3c95979dcbd8fa9717641a834c55d28c3f3346b84bc668ef0031efd5f9a7306a` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_3009.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_3009.pdf` | book | simplified_chinese | 20144 | `6c2ef77c5928e5c60ae00bf52ccfeab56ac01e96d68811c902f7357592c2aae0` |
| `omnidocbench/pdf/omnidoc_yanbaor2_yanbaoPPT_5877.pdf` | ocr | `ori_pdfs/yanbaor2_yanbaoPPT_5877.pdf` | book | simplified_chinese | 749569 | `5033e5ed496a20ab6aaaa22c831df7c7ff365d8db0678f53a2d66d74fb5774aa` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1449.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1449.pdf` | colorful_textbook | en_ch_mixed | 333452 | `2bcb1e166a7a875ac88b8ff3d25dc1fc539d556e81c320937288c387a56d6ae5` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_942.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_942.pdf` | colorful_textbook | en_ch_mixed | 384656 | `26a6f8110913de70c11962e082a8726239329fc8ed505bb5a811a59df5d7d774` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_961.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_961.pdf` | colorful_textbook | english | 187320 | `c0a3f70525723547d79de9021cb3eea5575f4bb9dfa754ab75c42a6bfd6cf053` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2198.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2198.pdf` | colorful_textbook | english | 585971 | `fbb733ebf0b878415dc2306f66d1df49f2193f37f79fd49ead367e684ff84d7e` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_835.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_835.pdf` | colorful_textbook | simplified_chinese | 276735 | `67456d63dcdf33c6339713853de9246b394a1cd277c9da5c83126e5e625f71a9` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_913.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_913.pdf` | colorful_textbook | simplified_chinese | 135775 | `0baf41bc7d9cd3a170ad66a2c118be4e77870109c59d9b37c311b03318576c89` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_952.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_952.pdf` | colorful_textbook | simplified_chinese | 623172 | `a1dcce0225827d18b556f6e224a2dab8ca5715886926e6c397a8119b7c813551` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1959.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1959.pdf` | colorful_textbook | simplified_chinese | 1073089 | `76ea2b8513c089ef519df691f7ceae601c9853253f1b87ce336a11d46d706ffd` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2263.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2263.pdf` | colorful_textbook | simplified_chinese | 1928951 | `6ffc0b0a530a3d0ce8172bf718877c3fe842d56f2040dd8d50ef0540a8db581c` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_467.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_467.pdf` | exam_paper | en_ch_mixed | 479078 | `444b59c222742042bcd51ffaa41018aeb456f3a5ab5602eaaab2cb708c901cfa` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_482.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_482.pdf` | exam_paper | en_ch_mixed | 530247 | `6ad2529dde9819bf362ec0e317ebee1e5453bc4cca56a408ebd2f5fc1441a9aa` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2124.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2124.pdf` | exam_paper | en_ch_mixed | 999903 | `bd9340343e661ed39bbb4b12e738e0bfbd801191bed47a292b312500a37d53e2` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_980.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_980.pdf` | exam_paper | en_ch_mixed | 357893 | `3738c7ba006daccdacd922d2115303fa6226bb9fd3c3077c189cd3f39c06adf2` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_769.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_769.pdf` | exam_paper | en_ch_mixed | 198193 | `95219d3a71edd2030a0e4ebe294762afe484b52dbc4949f44f2a3e2f8575f567` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_2005_QP_pdf_5_2a3d5562.pdf` | ocr | `ori_pdfs/jiaocaineedrop_2005_QP.pdf_5.pdf` | exam_paper | english | 19540 | `7ffca071f1a2e65193f8aa4262a18045f746d5dae1efc1ed4d26568b0080074b` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_625.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_625.pdf` | exam_paper | simplified_chinese | 511453 | `152d1f07d366754c5eb69605a50888449922ff0458610d16db5c4efaf519f9b1` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2360.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2360.pdf` | exam_paper | simplified_chinese | 205562 | `e36fbbd5ade0ae97ff4116abfe316b68b2c733d68f7777a7935c3ee259755ac3` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_1290.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_1290.pdf` | exam_paper | simplified_chinese | 402428 | `a4a31848c9ce14adb5d41fd5e40a686c4f6d2d8013eeb78063ce65428005e4ab` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_85.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_85.pdf` | exam_paper | simplified_chinese | 365832 | `7261a92adf5bfee4b68930ad025f5a873b15c6d3a71f3ac007211e2a8f8332a1` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_2604.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_2604.pdf` | exam_paper | simplified_chinese | 623076 | `077a8b2f55aa680b294ad731a7bc37ebac7e26e976f36dbe811a56c4ab1403be` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_bde81e42743067b574946698491d7f19_pdf_14_ee105fc4.pdf` | ocr | `ori_pdfs/jiaocaineedrop_bde81e42743067b574946698491d7f19.pdf_14.pdf` | magazine | english | 54933 | `b645ab4793c85fb915e57abe775f3d56c378ba0545baa43c7270f34c17ff173d` |
| `omnidocbench/pdf/omnidoc_jiaocai_f32828acecb4282c87eaa554d2e1db74e418cd6845843012463a3324028bdd9d_pdf_9_41a89c5b.pdf` | ocr | `ori_pdfs/jiaocai_f32828acecb4282c87eaa554d2e1db74e418cd6845843012463a3324028bdd9d.pdf_9.pdf` | magazine | english | 804709 | `48cea81c1487ee0f1070bac858c62eaaa191c69a17e4a187980acca1c8fc5bf5` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_3747.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_3747.pdf` | magazine | simplified_chinese | 628791 | `3033ed1ada240fa99a10d4836cd387f71a3f9a6eea6cd28fd335408ad0c35868` |
| `omnidocbench/pdf/omnidoc_jiaocaineedrop_jiaocai_needrop_en_678.pdf` | ocr | `ori_pdfs/jiaocaineedrop_jiaocai_needrop_en_678.pdf` | magazine | simplified_chinese | 400706 | `3e54aa9fbd29ffcadd9e5bad15a4d7d86e4a0d14f1185f060945bed57d0fe3c2` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_113.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_113.pdf` | note | en_ch_mixed | 312648 | `4537369e92dd27677e7f67d578e222dd999aa40f0babf79121038168da94884c` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_31.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_31.pdf` | note | en_ch_mixed | 411136 | `820f49e4debb0611602f858aed4a65010b03d4f615988f24b4df663159cb7a2b` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_51.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_51.pdf` | note | en_ch_mixed | 386183 | `d29f5c36686eb347ed57eb2f5718e310f6a29bdddf113d8dde0d67367865a8c2` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_69.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_69.pdf` | note | en_ch_mixed | 325639 | `ec80cd0551a4b9e4ce6184fde705ebd73fcaada02792bbc81c199a1988ea5997` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_8.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_8.pdf` | note | en_ch_mixed | 293997 | `063c519308a94af387e05f1eb2d241cf82a8d2f10934540ca747b514b0c08ce9` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_97.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_97.pdf` | note | en_ch_mixed | 402805 | `317c103f6c0a78431c777d381e30cb7705ba7890a418c82691f2d26dfe0cff5a` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_11.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_11.pdf` | note | simplified_chinese | 244493 | `1907e1099b4af63c4da1168bd2e67c0b68a1c8719d9a7f107f53c190fd43eba8` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_30.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_30.pdf` | note | simplified_chinese | 249713 | `414cdbad0b19d30fc9d25e0cba7a61d73c8347f015414b9a945a951948e3918c` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_33.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_33.pdf` | note | simplified_chinese | 334406 | `4409533732531c280dce53d862163b1438443761b88cfea03c18157ebe74b457` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_54.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_54.pdf` | note | simplified_chinese | 263530 | `4f1b88a56b4d33ad587838cfa45ca7742817f438767b4c700626ae5a5b636e36` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_56.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_56.pdf` | note | simplified_chinese | 318780 | `bacc4979e8ac172e9765dda3c8c4de58e5a7af1e902d5ed48536fbed61650330` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_59.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_59.pdf` | note | simplified_chinese | 313275 | `f699b58e46f8600f006e3d5a22c4f908635c0e60617d19787310dbf0d1436c2a` |
| `omnidocbench/pdf/omnidoc_notes_1ba14cb325bc448f7201b20502ecf2b5_9.pdf` | ocr | `ori_pdfs/notes_1ba14cb325bc448f7201b20502ecf2b5_9.pdf` | note | simplified_chinese | 265550 | `d5231892193e94ef2d004deb1625fa6188f0d51cce8efdcfe6c5012db85f06fc` |
| `omnidocbench/pdf/omnidoc_notes_9e951846094758afac08c620144e3a76_15.pdf` | ocr | `ori_pdfs/notes_9e951846094758afac08c620144e3a76_15.pdf` | note | simplified_chinese | 431451 | `963bc9dbb3eb2ce2b61e04514a52b016b663ad2c2b0c8b10e1d28c8dbeb75338` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_2.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_2.pdf` | note | simplified_chinese | 296098 | `22f0f17f95f0be7568dc62c88087c29e182409397658e4c69e64b406332b2cc8` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_3.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_3.pdf` | note | simplified_chinese | 276530 | `e9bbb87c3eae34bcfb690fae06e9d40ddfefe42c3653bcef416d6db37d16e37d` |
| `omnidocbench/pdf/omnidoc_notes_f7f010b78016aeebd76e56d9283eb67f_92.pdf` | ocr | `ori_pdfs/notes_f7f010b78016aeebd76e56d9283eb67f_92.pdf` | note | simplified_chinese | 456125 | `d7bdbc1ef0c7f0a507d09ef957e8b25a341d3f994561d9611aa20950af6c6afc` |
| `omnidocbench/pdf/omnidoc_yanbaopptmerge_e3b48594d5a2a6dc86b51244737f24867a0c1781e9f0e4fb52d96bbc6f9d95c7_pdf_3_cda49d53.pdf` | ocr | `ori_pdfs/yanbaopptmerge_e3b48594d5a2a6dc86b51244737f24867a0c1781e9f0e4fb52d96bbc6f9d95c7.pdf_3.pdf` | research_report | simplified_chinese | 347635 | `6c5aed54055d4666320ad0d90f7347703f291adf9c41de67d5c678955aaeb46d` |


## Considered and not stored

UN Official Document System PDFs were requested and not downloaded beyond licence checking. The UN Terms
and Conditions of Use (<https://www.un.org/en/about-us/terms-of-use>, retrieved 2026-11-27) grant permission
"to download and copy the information, documents and materials ... for the User's personal, non-commercial
use, without any right to resell or redistribute them or to compile or create derivative works therefrom",
and UN Publications' Rights & Permissions page (<https://shop.un.org/rights-permissions>) states "Permission
is required to reuse content from any and all United Nations' online platforms and databases". A rendered,
degraded scan of each page is a derivative work and a shared bucket is redistribution, so the documents need
written permission (<mailto:permissions@un.org>) before they can be used.
