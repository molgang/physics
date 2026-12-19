# Bijlage H   Twee onafhankelijke componenten
## Een vooraf vastgelegde 2 × 2-proef
Op 18 december om 21:23:52 UTC zijn voorspellingen vastgelegd voor ouder 00, alleen inversevervanging 10, alleen chemievervanging 01 en combinatie 11. De DQI-bytes bleven gelijk. De nieuwe componenten komen uit de publieke lijn van Kaliden Aiarys / Syed Asad Ali en het coherente chemiepakket van maoxin123. Dit zijn gecrediteerde integraties, geen eigen ontdekking van deze circuits.
||Variant|Kost inverse|Kost chemie|Lokale score
|Ouder 00|60.127,726565|244.258.991,929|33,57386991
|Alleen I 10|60.076,026955|244.258.991,929|33,58349803
|Alleen C 01|60.127,726565|244.114.635,975|33,58048652
|Combinatie 11|60.076,026955|244.114.635,975|33,59011654
! Tabel H1. Volledige lokale officiële taakcontroles. DQI-kost telkens 306.423.123.329,58777. De losse varianten hergebruiken expliciet het eindrapport van dezelfde DQI in de combinatie; hun eigen onderbroken DQI-controle is niet als voltooid gerapporteerd.
De combinatie heeft drie eigen volledige PASS-rapporten: 200.540.928 inverse-uitvoeringen, 78.016 chemie-uitvoeringen en 102.400 DQI-uitvoeringen. DQI gaf één waardefout en nul fasefouten, met exact dezelfde taakprijs als de lokale ouder. Het programma en de standaard meetinstellingen zijn vastgelegd; er is geen selectie tussen DQI-hashes of salts gedaan.
## Stelling H1   Nulinteractie bij onafhankelijke kosten
Als de twee wijzigingen uitsluitend C_I en C_C veranderen en C_D in alle vier portefeuilles gelijk blijft, volgt uit het scoremodel exact:
> log S_11 − log S_10 − log S_01 + log S_00 = 0.
Bewijs. In elke logscore staan de drie negatieve logkosten gedeeld door drie, plus dezelfde referentieconstante. Iedere term valt tweemaal met tegengesteld teken weg. In de meettabel is de uitkomst −4,44 × 10^(-16), passend bij afronding. Deze controle toont consistente samenstelling, geen extra architecturale synergie.
De lokale winst is 0,01624663 punt. De vooraf gepubliceerde conditionele prognose vanaf de historische publieke 33,62516 is 33,64143145. De nieuwe publieke score was bij het afsluiten van deze bijlage nog onbekend. Lokale en publieke evaluaties worden niet verwisseld.
---
# Bijlage I   Een exacte herschrijfproef
## Producten door veranderende controles volgen
De eerdere affine-spanproef zocht een al beschikbaar product. Een tweede eigen prototype volgt twee CCX-producten door tussenliggende X- en CX-poorten, ook wanneer de controles veranderen. Alleen vensters met hetzelfde doel t en zonder tussentijds gebruik van t zijn toegestaan. Meet- en fasepoorten vormen een grens.
Schrijf de begincontroles als affine Booleaanse vormen a en b. Door de tussenliggende omkeerbare lineaire afbeelding worden de latere controles vormen c en d in dezelfde invoervariabelen. De totale toevoeging aan t is dan het polynoom ab + cd over F_2, met x² = x. We zoeken één product uv waarvan de kwadratische termen exact overeenkomen, en behouden alle resterende lineaire en constante termen.
> t ← t + ab + cd = t + uv + ℓ, met ℓ affine.
Als zo'n factorisatie bestaat, kunnen pariteiten omkeerbaar worden opgebouwd, één CCX worden uitgevoerd, de pariteiten worden hersteld en de termen van ℓ worden toegevoegd. Als de kwadratische termen geheel verdwijnen, zijn alleen affine poorten nodig. Als de factorisatie of de voorwaarden falen, wordt het venster afgewezen. De gebruikte poorten zijn exact; er wordt geen foutmarge verbruikt.
## Toets en resultaat
Zes tests behandelen factorisatie, herstelde pariteiten, lineaire resttermen en verboden vensters. Daaronder vallen 500 kleine willekeurige vensters; bij elke geaccepteerde vervanging zijn alle 64 invoeren van een zesdraads voorbeeld vergeleken. Dit valideert de geteste identiteiten, geen volledige compiler.
||Scan op de vastgelegde ouder|Aantal
|Opeenvolgende CCX-paren|2.885
|Paren met hetzelfde doel|456
|Vensters die aan alle voorwaarden voldoen|0
|Toegepaste vervangingen|0
Alle onderzochte zelfde-doelvensters raken de doeldraad tussendoor of overschrijden een toegelaten grens. Het prototype levert daarom geen nieuwe kandidaat en gebruikt geen inzendplaats. Dit begrensde nulresultaat sluit andere vensters of globale hersynthese niet uit.
! Reproduceerbaar: analysis/slots_20261218/affine_cone.py, test_affine_cone.py en affine_cone_report.json. De proef betreft uitsluitend de vijftien chemieladers.
---
# Bijlage J   Herkomst en rekenkundige marges
## Een coherent chemiepakket
De nieuwe chemie bevat zes gewijzigde laadcircuits en een gewijzigde NPZ. De factorisatie en werkelijk geladen woorden horen bij elkaar. De verandering van 3.224 naar 3.220 CCX per doorgang verlaagt de totale Toffoli-prijs van 12.870 naar 12.862. Tegelijk stijgt λ_eff van ongeveer 46,861586795 naar 46,863021893. Alleen acht poorten aftrekken zou de besparing dus overschatten.
> C_C,nieuw / C_C,oud = (λ_nieuw/λ_oud) × (12.862/12.870) × (405/405).
De volledige nieuwe kost is 244.114.635,97508946, een daling van 0,059100%. De residuen zijn 0,0199985904641 en 0,0199988168133 hartree. De afstand van de tweede waarde tot 0,020 is ongeveer 1,18319 microhartree. Dit is de marge van deze uitvoering; er wordt geen robuustheid op alle andere numerieke omgevingen uit afgeleid.
## Inversewortel met dezelfde breedte
De inversekost daalt met 0,085983%, tot 60.076,02695518964 bij 36 qubits. Het officiële rapport geeft 33 rotaties en maximaal 0,998823411865 van de toegestane fout. De volledige domeincontrole slaagt. Deze controle vervangt geen universeel hardwarefoutmodel; de tolerantie behoort bij de wedstrijdspecificatie.
## Reproduceerbare herkomst
De inversecomponent heeft SHA-256 f926b359206ae809acbf7fd62ea7c4f178004359bb5292421210dd84182d5452. Het chemiepakket is uit letterlijke payloads van de geïnspecteerde maoxin123-bronclaim v5 gereconstrueerd, zonder het notebook uit te voeren. Hashes van bronnotebooks, basispakket, nieuwe arrays en alle onderdelen zijn bewaard.
De volledige upstreamverklaringen en Apache-2.0-licentie staan naast het bewijs. Onze bijdrage is de integratie, eigen register- en fasecontrole, herschrijfproef, berekening en rapportage. Er is geen bevestigde externe onafhankelijke reviewer. De nieuwe eigen voorwaartse fasecontrole dekt het geldige adresdomein en de ondersteunde gatefamilie, met dezelfde expliciete beperkingen als bijlage C.
[Inversebron: Kaliden Aiarys, seven-controls / DFTHC refit](https://www.kaggle.com/code/kalidenaiarys/vqcc-33-64318-lb-seven-controls-dfthc-refit)
[Chemiebron: maoxin123, 3.220-CCX chemistry loader](https://www.kaggle.com/code/maoxin123/qcc-33-632-3-220-ccx-chemistry-loader)
---
# Bijlage K   Inzending en afwijkend verloop
## Eén combinatie ontvangen op 19 december
Kaggle heeft de combinatie VQCC09IC ontvangen onder referentie 60101080, op 19 december 2026 om 07:51 UTC. De eerste geauthenticeerde teruglezing gaf PENDING en geen publieke score. Het ZIP-archief bevat achttien bestanden; alle uitgepakte hashes zijn vóór verzending opnieuw vergeleken met het vastgelegde manifest.
> Archief-SHA-256: 5c3910d97474f459effa90cfcb4fb33bea1ffd0e63bf9269a18e5bffe94598c8.
De namen VQCC07I en VQCC08C duiden lokale ablaties aan. Ze zijn niet bij Kaggle ingediend. Bij de voorcontrole waren vijf plaatsen beschikbaar en was vandaag nog geen inzending zichtbaar. Deze actie gebruikte één plaats. Een ontvangstbevestiging, lokale PASS en publieke score zijn verschillende bewijsstappen.
## Afwijking van het plan van 18 december
Het op AgentBus vastgelegde vijfplaatsenplan gebruikte op 18 december nul plaatsen. Verbindingen met drie controllers vielen weg. De afzonderlijke taakrapporten werden op de werker geschreven; de samengestelde eindrapporten ontbraken. Voor de combinatie bleven alle drie officiële eindrapporten bewaard. Van de losse varianten ontbrak het eigen DQI-eindrapport.
Bij herstel zijn acht uitsluitend aan deze proef gekoppelde verweesde processen gestopt. Er is daarbij geen nieuwe verifier uitgevoerd. De twee losse varianten gebruiken expliciet het bewijs van de byte-identieke DQI in de combinatie, met dezelfde geprikte programma's en standaard meetinstellingen. Ze tellen daarom niet als twee extra onafhankelijke DQI-replicaties.
De combinatie is na herstel duurzaam verpakt. Op 19 december zijn dag en quota opnieuw gecontroleerd. De bestaande toestemming voor de kandidaat is voortgezet; er is geen inzending teruggedateerd. De eigen meerpoortproef had geen kandidaat, zodat die plaats leeg bleef. De overige plaatsen worden niet automatisch gevuld.
## Bewijs en grenzen
De ontvangstbevestiging, archiefmanifesten, ongewijzigde taakrapporten, bronverklaringen, voorspellingen en herstelnotitie staan in evidence/slots_20261218. Het oorspronkelijke veld pending in de voorbereidingsaudit blijft historisch behouden; latere statussen staan afzonderlijk. De wedstrijdarchieven, invoerdata en simulatorbinaries worden niet meegeleverd.
! De historische hoofdstukken en bijlagen C–G bewaren de stand van 18 december. Bijlagen H–K voegen de gecontroleerde proef en ontvangst van 19 december toe. Een latere publieke score vraagt een nieuwe gedateerde statusnotitie.
