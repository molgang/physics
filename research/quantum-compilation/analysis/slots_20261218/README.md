# Gecontroleerde componentproef, 18–19 december 2026

VQCC09IC is op 19 december om 07:51 UTC ontvangen door Kaggle als **60101080**.
De eerste statuscontrole gaf **PENDING**. Er is één nieuwe inzending verstuurd.
Zie de [actuele vastgelegde status](../../evidence/slots_20261218/release_status.json),
[ontvangstbevestiging](../../evidence/slots_20261218/VQCC09IC/submission_receipt.json)
en [het archiefmanifest](../../evidence/slots_20261218/VQCC09IC/archive_manifest.json).
De namen VQCC07I en VQCC08C verwijzen naar lokale ablaties; die zijn niet ingediend.

## Gemeten lokale kosten

| Variant | Inversewortel I | Chemie C | DQI D | Lokale berekende score |
|---|---:|---:|---:|---:|
| VQCC06, ouder | 60.127,726565 | 244.258.991,929 | 306.423.123.329,588 | 33,57386991 |
| VQCC07I, alleen I | 60.076,026955 | 244.258.991,929 | gelijk, bewijs hergebruikt | 33,58349803 |
| VQCC08C, alleen C | 60.127,726565 | 244.114.635,975 | gelijk, bewijs hergebruikt | 33,58048652 |
| VQCC09IC, combinatie | 60.076,026955 | 244.114.635,975 | 306.423.123.329,588 | 33,59011654 |

De combinatie heeft drie eigen volledige officiële PASS-rapporten, met
200.540.928 / 78.016 / 102.400 uitvoeringen. DQI bevat één waardefout en
nul fasefouten en is byte-identiek aan de ouder. De lokale verbeteringen
zijn 0,085983% voor I en 0,059100% voor C. De chemische prijs verwerkt zowel
3.224 → 3.220 CCX per doorgang als de veranderde normalisatie.

De historische publieke ouderscore is 33,62516. De op 18 december vooraf
vastgelegde conditionele publieke prognose voor de combinatie is
33,64143145, mits de overige publieke kosten gelijk blijven. Dat is geen
gemeten publieke score. Het verschil tussen de lokale en historische
publieke oudermeting wordt niet als verbetering opgevoerd.

`factorial_report.py` reconstrueert de tabel uit de taakrapporten. De
log-interactie is numeriek nul (−4,44 × 10⁻¹⁶), zoals volgt uit het
geometrische scoremodel bij onafhankelijke taakvervanging. Dit is een
boekhoudkundige consistentiecontrole, geen bewijs voor nieuwe synergie.

## Herkomst en validatie

De verbeterde componenten zijn overgenomen uit gecrediteerde publieke
inzendingen, geen eigen circuitinnovatie:

- I: [Kaliden Aiarys, seven-controls / DFTHC refit](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-64318-lb-seven-controls-dfthc-refit),
  component `f926b359…d5452`, oorspronkelijke circuitlijn Syed Asad Ali.
- C: [maoxin123, 3.220-CCX chemistry loader](https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader),
  geïnspecteerde bronclaim v5; coherent pakket met gewijzigde NPZ en zes laders.

Volledige upstreamverklaringen en Apache-2.0-licentie staan in
[credits](../../evidence/slots_20261218/credits).
`prepare_chemistry.py` leest alleen letterlijke payloads met AST en controleert
de opgegeven hashes. De bronnotebooks worden niet uitgevoerd.
`source_audit.json` bewaart de **voorbereidingssnapshot** met destijds
`official_verification: pending`; de latere verificatie staat afzonderlijk
in de map van elke variant. Dat veld wordt niet met terugwerkende kracht gewijzigd.
Ook `submitted: false` in de bevroren archief- en verificatiemanifesten
beschrijft het moment van voorbereiding. De latere ontvangstbevestiging
en `release_status.json` leggen de daadwerkelijke inzending afzonderlijk vast.

Onze bijdrage bestaat uit de gecontroleerde integratie, eigen fase- en
registercontrole, exacte afbakening van een herschrijfproef, kostenanalyse en
reproduceerbare rapportage. Er is geen bevestigde externe onafhankelijke review.

## Eigen meerpoortproef: nulresultaat

`affine_cone.py` zoekt twee CCX-poorten met hetzelfde doel, gescheiden door
X/CX-logica die dat doel niet aanraakt. De producten worden symbolisch in
Booleaanse algebra samengenomen, gefactoriseerd en inclusief lineaire termen
terugvertaald. Metingen en fasepoorten zijn grenzen van een venster.

Zes tests controleerden de identiteiten, waaronder 500 kleine willekeurige
vensters met volledige waarheidstabellen bij een geslaagde factorisatie.
Op de ouder: 2.885 opeenvolgende CCX-paren, 456 met hetzelfde doel, nul
toegelaten vensters. Er is geen nieuwe kandidaat gemaakt. Dit bewijst geen
globale optimaliteit en zegt niets over grotere hersynthesevensters.

Uitvoeren vanuit de repositoryroot:

```bash
python3 -m unittest discover -s research/quantum-compilation/analysis/slots_20261218 -p 'test_*.py' -v
python3 research/quantum-compilation/analysis/slots_20261218/factorial_report.py \
  --reports research/quantum-compilation/evidence/slots_20261218 \
  --parent research/quantum-compilation/paper/v04/node2 --out /tmp/vqcc-factorial.json
```

De eigen chemie-audit controleert alle 1.219 geldige adressen voorwaarts,
met geketende woordregisters, schone scratch en symbolisch alle ondersteunde
meetuitkomsten. Voor willekeurige woordinvoer, paddingadressen en alle
omgekeerde meettakken wordt geen volledige eigen stelling geclaimd. De
volledige officiële chemiecontrole is een afzonderlijk PASS-rapport.

## Afwijking van het dagplan

Het plan van 18 december gebruikte die dag **nul plaatsen**. Drie controller-
verbindingen vielen weg. De drie eindrapporten van de combinatie bleven
bewaard; de losse varianten misten hun eigen DQI-eindrapport. Acht uitsluitend
aan deze proef gekoppelde verweesde werknemers zijn gestopt. Herstel draaide
geen nieuwe verifier. Voor de losse varianten is het DQI-bewijs uit de
combinatie expliciet hergebruikt op basis van byte-identieke invoer, dezelfde
geprikte programma's en hetzelfde standaardbeleid voor metingen.

Op 19 december zijn opnieuw historie en quota opgevraagd en alle 18
uitgepakte bestanden gecontroleerd. De combinatie is eenmaal ingediend;
vier van de vijf beschikbare plaatsen zijn niet door deze actie gebruikt.
Ontvangst, verificatie en publieke score blijven afzonderlijke statussen.
