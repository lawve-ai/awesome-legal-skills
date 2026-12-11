# Canada

## Courts and their paths

`CA.COUR_SUPREME`, the Supreme Court of Canada. `CA.COUR_APPEL`, the courts of appeal by province (`CA.COUR_APPEL.ONTARIO`, `.COLOMBIE_BRITANNIQUE`, `.NOUVELLE_ECOSSE`, `.TERRE_NEUVE_ET_LABRADOR`, `.YUKON`), the Federal Court of Appeal (`CA.COUR_APPEL.FEDERALE`) and the Court Martial Appeal Court. `CA.TRIBUNAL_PREMIERE_INSTANCE`, the superior and provincial courts. `CA.TRIBUNAL_ADMINISTRATIF`, the tribunals: the Immigration and Refugee Board's divisions (`.APPEL_REFUGIES`, `.PROTECTION_REFUGIES`), the Social Security Tribunal (`.SECURITE_SOCIALE`), the human rights tribunals, the labour boards, Ontario's Landlord and Tenant Board (`.ONTARIO_LOCATION_IMMOBILIERE`)… Seat names are French: read them from `facets.seat`.

## Language

Decisions are in English, in French in Québec; the Supreme Court and the federal courts decide in either and publish in both. Query in English, and once more in French for Québec or a federal court.

## Reading a line

`solution` is set on a small share of Canadian decisions: read `facets.solution` against the court's count, run every sweep without `solution` too, and sort the directions by reading. Precedent binds: the Supreme Court binds every court, a court of appeal the courts of its province; a decision of another province persuades without binding. Say which kind each authority is.

## Who speaks

The majority's reasons are the holding; concurring and dissenting reasons are not, and a headnote is the reporter's summary, never the court's words. Reasons are numbered by paragraph, and a quotation is pinpointed to its paragraph. A judgment often quotes earlier cases at length: a passage between quotation marks inside the reasons is the earlier court's words, cited as quoted by the later one.

## Citing

The case name and its neutral citation, with the paragraph: « <A> v. <B>, <year> SCC <n>, at para. <n> », in French « <year> CSC <n>, par. <n> »; the court's code says which court decided: ONCA (Ontario Court of Appeal), ONSC (Ontario Superior Court), BCCA (British Columbia Court of Appeal), FCA / CAF (Federal Court of Appeal), FC / CF (Federal Court). A case name or a docket goes in the query as is.

## Texts

`jurisdiction: "CA"` (`CA.LAW`, `CA.REGULATION`), with every version: the federal Acts and regulations from Justice Laws, the Criminal Code, the Divorce Act and the Immigration and Refugee Protection Act among them, and the laws of the provinces and territories under their codes (`CA.ON`, `CA.QC`, `CA.BC`, `CA.AB`, `CA.NB`, `CA.NL`, `CA.MB`, `CA.YT`). A federal Act is titled and served in French (`code-criminel`, `code-du-travail`), and an English query finds it: quote the French text served, and give the English one from Justice Laws, where `source_url` reads `/fra/lois/<chapter>/` and the English is at `/eng/acts/<chapter>/`. `code-du-travail` is also France's slug: pass `jurisdiction: "CA"` or the url. A provincial text's slug ends with the province's French name (`residential-tenancy-act-colombie-britannique`); a bilingual province's act can be titled in French while its English text is served (`loi-de-2006-sur-la-location-a-usage-d-habitation-ontario`): an English query finds it, take the slug from the hit. Québec's private law is the Code civil du Québec; the common-law provinces' private law is mostly case law, which `search_decisions` reaches.
