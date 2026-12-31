"""The files, the writer of each one and the invented text that each one holds."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Row:
    """One file: its corpus path, its writer and the words of its text."""

    path: str
    writer: str
    adjective: str
    place: str
    subject: str
    unit: str
    number: str
    items: tuple[str, str, str]

    @property
    def extension(self) -> str:
        return self.path.rsplit(".", 1)[1]

    @property
    def title(self) -> str:
        return f"{self.place} {self.subject} report"

    @property
    def lead(self) -> str:
        return f"The {self.adjective} crew measured {self.number} {self.unit} at the {self.place} before sunrise."

    @property
    def bullets(self) -> tuple[str, str, str]:
        a, b, c = self.items
        return f"Check the {a}", f"Label the {b}", f"Store the {c}"

    @property
    def table(self) -> tuple[tuple[str, str], ...]:
        a, b, c = self.items
        return (("Item", "Count"), (a, "4"), (b, "7"), (c, "9"))

    @property
    def lines(self) -> tuple[str, ...]:
        """Every line of text, in reading order."""
        return (self.title, self.lead, *self.bullets, *(f"{name} {count}" for name, count in self.table))


def _row(path: str, writer: str, words: str) -> Row:
    adjective, place, subject, unit, number, a, b, c = words.split()
    return Row(path, writer, adjective, place, subject, unit, number, (a, b, c))


# ~keep Fields: adjective, place, subject, unit, decimal number, three items. Every file has other words.
_TABLE = (
    ("data_formats/sample_srt.srt", "subtitle", "quiet harbour tide metres 3.75 buoys ropes lanterns"),
    ("data_formats/sample_ass.ass", "subtitle", "early orchard frost degrees 1.5 apples ladders baskets"),
    ("data_formats/sample_ics.ics", "calendar", "patient library shelving hours 2.25 atlases folders stamps"),
    ("data_formats/sample_vcf.vcf", "contact", "cheerful bakery flour kilograms 12.6 trays ovens scales"),
    ("data_formats/sample_enw.enw", "endnote", "careful museum pottery centimetres 8.4 vases shards crates"),
    ("markup/sample_dj.dj", "djot", "steady vineyard pruning rows 6.5 shears twine posts"),
    ("markup/sample_doctags.doctags", "doctags", "modest foundry casting tonnes 4.8 moulds ingots tongs"),
    ("html/sample_xht.xht", "xhtml", "brisk marina mooring knots 7.2 cleats fenders pumps"),
    ("html/sample_xhtml.xhtml", "xhtml", "gentle meadow mowing hectares 0.9 scythes rakes barrows"),
    ("html/sample_mht.mht", "mhtml", "tidy workshop joinery millimetres 2.8 chisels clamps pegs"),
    ("html/sample_mhtml.mhtml", "mhtml", "bright theatre lighting lumens 9.5 spotlights cables gels"),
    ("jsonl/sample_ndjson.ndjson", "ndjson", "curious aquarium salinity grams 3.1 corals kelp snails"),
    ("docx/sample_docm.docm", "docx_variant", "eager printshop binding reams 1.8 staples glue covers"),
    ("docx/sample_dotx.dotx", "docx_variant", "sturdy quarry blasting cubic 5.4 drills wedges carts"),
    ("docx/sample_dotm.dotm", "docx_variant", "lively market pricing coins 0.45 stalls awnings crates"),
    ("odt/sample_fodt.fodt", "flat_text", "calm chapel tuning hertz 440.5 pipes bellows stops"),
    ("odt/sample_ott.ott", "office_text", "nimble stable feeding bales 3.5 buckets halters brushes"),
    ("data_formats/sample_fods.fods", "office_sheet", "frugal granary storage bushels 17.5 sacks scoops sieves"),
    ("odp/sample_odg.odg", "drawing", "clever observatory alignment arcseconds 0.8 mirrors tripods filters"),
    ("pptx/sample_potx.potx", "pptx_variant", "merry nursery seeding trays 24.5 pots compost markers"),
    ("pptx/sample_potm.potm", "pptx_variant", "solemn archive cataloguing boxes 13.5 ledgers ribbons seals"),
    ("ppt/sample_ppt_2.ppt", "ppt_binary", "hardy lighthouse rotation seconds 5.5 lenses gears lamps"),
    ("ppt/sample_ppt_3.ppt", "ppt_binary", "sleepy dairy churning litres 42.5 churns pails cloths"),
    ("ppt/sample_pot.pot", "ppt_binary", "plucky sawmill planing boards 31.5 planks blades sleds"),
    ("ppt/sample_pps.pps", "ppt_binary", "serene teahouse steeping minutes 3.2 kettles strainers cups"),
    ("xlsx/sample_xlsm.xlsm", "xlsx_variant", "diligent apiary harvest jars 19.5 frames smokers veils"),
    ("xlsx/sample_xlsm_2.xlsm", "xlsx_variant", "wary greenhouse watering gallons 7.8 sprinklers hoses timers"),
    ("xlsx/sample_xltm.xltm", "xlsx_variant", "jolly carnival ticketing rides 2.4 booths wheels flags"),
    ("xlsx/sample_xltx.xltx", "xlsx_variant", "humble forge quenching degrees 815.5 anvils hammers bellows"),
    ("xls/sample_xlt.xlt", "xls_binary", "swift bindery stitching folios 16.4 needles thread presses"),
    ("wordperfect/sample_wp5.wp5", "wordperfect", "prudent tannery curing days 21.5 vats hides frames"),
    ("wordperfect/sample_wp6.wp6", "wordperfect", "upbeat mill grinding quarts 11.5 stones hoppers chutes"),
    ("data_formats/sample_sqlite.sqlite", "sqlite", "mellow orchard cider casks 6.7 presses funnels corks"),
    ("data_formats/sample_sqlite3.sqlite3", "sqlite", "keen kennel grooming visits 8.9 combs leashes towels"),
    ("data_formats/sample_db.db", "sqlite", "placid pond stocking fingerlings 250.5 nets feeders sluices"),
    ("data_formats/sample_geojson.geojson", "geo", "daring ridge surveying paces 63.4 cairns stakes compasses"),
    ("data_formats/sample_gml.gml", "geo", "polite canal dredging fathoms 2.6 barges locks winches"),
    ("data_formats/sample_gpx.gpx", "geo", "rugged trail waymarking miles 14.3 signs blazes bridges"),
    ("data_formats/sample_kml.kml", "geo", "sunny terrace planting squares 4.2 herbs trellises urns"),
    ("data_formats/sample_kmz.kmz", "geo", "windy plateau mapping leagues 1.7 flags masts beacons"),
    ("data_formats/sample_gpkg.gpkg", "geo", "shaded grove thinning stems 92.5 saws wedges slings"),
    ("data_formats/sample_gpkx.gpkx", "geo", "muddy estuary sampling vials 18.5 waders augers coolers"),
    ("data_formats/sample_shp.shp", "geo", "frosty summit anchoring bolts 7.4 pitons axes crampons"),
    ("data_formats/sample_shz.shz", "geo", "dusty savanna tracking hooves 33.3 collars hides burrows"),
    ("data_formats/sample_dxf.dxf", "dxf", "exact hangar layout bays 12.4 jacks ramps chocks"),
    ("data_formats/sample_ifc.ifc", "ifc", "plain granary framing beams 5.9 rafters joists braces"),
    ("data_formats/sample_step.step", "step", "crisp clockshop gearing teeth 48.5 pinions springs dials"),
    ("data_formats/sample_stp.stp", "step", "spare kiln bracket flanges 2.9 rivets shims washers"),
    ("data_formats/sample_iges.iges", "iges", "smooth boatyard hull frames 27.5 keels ribs transoms"),
    ("data_formats/sample_igs.igs", "iges", "narrow turbine blade vanes 6.3 hubs spinners cowls"),
    ("archives/sample_tbz2.tbz2", "tar", "sober cellar cheese wheels 44.5 racks cloths brine"),
    ("archives/sample_txz.txz", "tar", "quaint tailor cutting yards 9.8 patterns thimbles bolts"),
    ("archives/sample_tzst.tzst", "tar", "amber brewery mashing barrels 3.9 hops kettles taps"),
    ("images_extra/sample_avif.avif", "avif", "vivid gallery hanging frames 15.5 hooks easels spirit"),
    ("images_extra/sample_j2c.j2c", "jpeg2000", "misty harbour dredge buckets 2.1 chains anchors floats"),
    ("images_extra/sample_jpc.jpc", "jpeg2000", "orange bakery proofing loaves 36.5 cloths peels tins"),
    ("images_extra/sample_jpg2.jpg2", "jpeg2000", "silver rink resurfacing laps 8.1 scrapers hoses pucks"),
    ("images_extra/sample_jb2.jb2", "jbig2", "golden depot sorting parcels 57.5 bins scales labels"),
    ("images_extra/sample_jbig2.jbig2", "jbig2", "violet studio glazing bowls 4.6 brushes kilns sponges"),
    ("images_extra/sample_hif.hif", "heif", "copper pier painting coats 2.7 rollers primers tarps"),
    ("images_extra/sample_heics.heics", "sequence", "ivory studio carving blocks 6.2 gouges rasps mallets"),
    ("images_extra/sample_heifs.heifs", "sequence", "indigo loft weaving spools 10.5 looms shuttles skeins"),
    ("images_extra/sample_avcs.avcs", "sequence", "crimson depot loading pallets 22.5 forks straps dollies"),
)

ROWS: tuple[Row, ...] = tuple(_row(*entry) for entry in _TABLE)
