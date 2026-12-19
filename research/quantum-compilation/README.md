# Verifieerbare quantumcompilatie

Onderzoek naar hergebruik, metingen en kosten in de drie taken van de
[Google Quantum AI-wedstrijd op Kaggle](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/overview).
Deze module staat los van de runtime van het MOLGANG-viscositeitslab.
Stand: 19 december 2026.

- [Onderzoekspaper 0.6, PDF, 26 pagina's](paper/v06/VQCC_v06.pdf)
- [Volledige bewerkbare hoofdtekst](paper/v06/paper.md)
- [Nieuwe componentproef en afwijkend verloop](paper/v06/addendum.md)
- [Meetrapport en broncode van de componentproef](analysis/slots_20261218/README.md)
- [Historisch vijfplaatsenplan van 18 december, agents.vqcc #12](analysis/circuit_reuse_20261218/SUBMISSION_PLAN_2026-12-18.md)
- [Broncode en bewijs van de laadcircuittest](analysis/circuit_reuse_20261218/README.md)

## Wat is gemeten?

De vastgelegde VQCC-06-ouder heeft een historische publieke score **33,62516**.
De nieuwe combinatie **VQCC09IC** is op 19 december om 07:51 UTC ontvangen
als **60101080**; de eerste status was **PENDING**, zonder publieke score.
De [vastgelegde status](evidence/slots_20261218/release_status.json) bewaart
de geauthenticeerde teruglezing. De inverse- en chemiekosten dalen lokaal
met respectievelijk 0,085983% en 0,059100%; drie volledige officiële lokale
taakcontroles slagen. De verbeterde componenten zijn gecrediteerde publieke
circuits. De eigen meerpoortproef leverde nul toepasbare herschrijvingen op.
Er is één nieuwe inzending verstuurd; de losse varianten blijven lokale ablaties.

De onderstaande laadcircuittest is het afzonderlijke resultaat van versie 0.5:

| Controle | Uitkomst |
|---|---|
| Eigen KMB-lezer | Alle 15 laders; 591.395 instructies |
| Geldig adresdomein | Alle 1.219 adressen, met geketende woordregisters |
| Symbolische fase | Alle HMR-uitkomsten in de ondersteunde voorwaartse gatefamilie |
| Rechtstreeks affine hergebruik van een bestaand CCX-product | 0 kandidaten; telling blijft 3.224 CCX per doorgang |
| Officiële woordteruglezing op node2 | PASS, 78.016 shots, inclusief de omgekeerde keten |
| Onafhankelijke woordvergelijking | Alle 15 hashes exact gelijk |
| Gerichte regressie- en foutinjectiecontroles | 10 geslaagd, inclusief een coherente vier-qubitsimulatie |

De officiële kruiscontrole berekent de chemische residuen en normalisatie
niet opnieuw. De eigen fasecontrole certificeert geen omgekeerde meettakken,
willekeurige woordregisterinvoer of gedrag buiten de geldige adresruimte.
Het resultaat bewijst geen ondergrens voor alle mogelijke circuits.

De optionele extra NPZ-tabel `angle_words` verschilt op 1.246 waarden van de
werkelijk geladen woorden. De officiële verifier negeert die metadata. Nieuwe
compilatie moet daarom de teruggelezen woorden als referentie nemen.

## Uitvoeren zonder wedstrijdarchieven

Vanuit de repositoryroot, met Python 3.11+ en NumPy:

```bash
python3 -m unittest discover -s research/quantum-compilation/analysis/circuit_reuse_20261218 -p 'test_*.py' -v
python3 -m unittest discover -s research/quantum-compilation/analysis/slots_20261218 -p 'test_*.py' -v
python3 research/quantum-compilation/analysis/circuit_reuse_20261218/qroam_screen.py
python3 research/quantum-compilation/analysis/race18/budget.py
```

Voor de volledige ouderanalyse is het afzonderlijk verkregen, exact passende
VQCC-06-archief nodig. De repository bevat uitsluitend de inventaris en hashes:

```bash
python3 research/quantum-compilation/analysis/circuit_reuse_20261218/audit.py \
  --archive /pad/naar/submission.zip \
  --baseline research/quantum-compilation/analysis/race18/baseline.json \
  --inventory research/quantum-compilation/analysis/race18/loaders.csv \
  --out /tmp/vqcc-audit.json
```

`crosscheck_official.py` vraagt daarnaast de rechtmatig verkregen officiële
wedstrijdsimulator en verifiercode. Hij roept de officiële woordcontrole
ongewijzigd aan. Er worden geen wedstrijddata, circuitarchieven of
simulatorbinaries meegeleverd.

De PDF opnieuw bouwen vraagt ReportLab, PyMuPDF en Georgia/Arial op macOS
of DejaVu op Linux:

```bash
python3 research/quantum-compilation/paper/v06/build.py
```

De gepubliceerde opmaak is op macOS gecontroleerd. Andere fonts kunnen de
opmaak en PDF-hash wijzigen; het script stopt bij te volle pagina's.
De map `paper/v04` is een bewaarde bronsnapshot met aanvullende rekenhulpen.
De gepubliceerde [versie 0.5](paper/v05/VQCC_v05.pdf) blijft behouden.

## Herkomst en grenzen

[sources.json](analysis/circuit_reuse_20261218/sources.json) legt de geraadpleegde
GitHub-bronnen vast op commit en blob. De code van Qualtran, Caterpillar,
Unqomp en Qrisp is onderzocht, niet opgenomen of uitgevoerd. De QROAM-prijs
is een berekening met een bronformule, geen gecompileerd vervangingscircuit.

Credits van de oorspronkelijke circuitlijn staan in [NOTICE.md](NOTICE.md)
en de [volledige aanvullende bronverklaringen](evidence/slots_20261218/credits).
De bijdrage hier bestaat uit de eigen lezer, analyse, controles en papertekst.
De paper is een onderzoekstekst zonder peerreview.
