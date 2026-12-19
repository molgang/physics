# Verifieerbare quantumcompilatie
## Welke verbeteringen zijn meetbaar in een portfolio van drie circuits?
Technische studie van de Google Quantum AI-wedstrijd op Kaggle. Versie 0.6 bouwt voort op de onderzoeksstrategie van 6 december. De eerdere hoofdstukken bewaren de stand van 18 december; bijlagen H–K voegen de gecontroleerde proef van 19 december 2026 toe. De analyse betreft uitsluitend de drie wedstrijdtaken. [1–3]
## Samenvatting
Een lagere poorttelling kan samengaan met een slechtere wedstrijdscore. De reden verschilt per taak. Een rotatie met weinig foutmarge kost extra synthese, een zeldzame uitvoeringsfout verhoogt de herhalingskosten en een kleinere chemische representatie kan de nauwkeurigheidsgrens overschrijden. Deze studie ontleedt de drie effecten en toetst welke uitspraken zeven publieke inzendingen daadwerkelijk toelaten.
> Hoofdresultaat     33,62516 gemeten    /    35,20788 theoretisch bij alleen breedtewinst
De verplichte DQI-registers beslaan 840 van de 900 posities. Zelfs als alle tijdelijke posities vervallen, blijft de score bij gelijkblijvende overige factoren onder de kopscore van 36,81243. Een statische scan van 132.046.043 instructies bereikt bovendien in twee modellen alle 60 tijdelijke posities. De eerste conclusie is een algebraïsche grens. De tweede geldt voor de onderzochte instructievolgorde en aannames.
Bij twee opeenvolgende archieven veranderde één bestand. De voorspelde scorewinst door lagere chemiekosten is 0,00001875. Publiek verscheen 0,00007 verschil. Zonder herhaalde, gecontroleerde metingen blijft de oorzaak van het restant onbekend.
## Bijdrage en afbakening
De bijdrage bestaat uit een controle van de bestanden, een gevoeligheidsanalyse met exacte grensgevallen en een toetsbaar experimenteel ontwerp. We rapporteren geen nieuwe winnende inzending. De voorgestelde leermethode is nog niet getraind. Alle scenariowaarden zijn conditionele berekeningen.
! Leeswijzer     2 scoremodel   •   3 fase   •   4 DQI   •   5 geheugenanalyse   •   6 chemie   •   7 bewijs   •   8 experimenten   •   9 prognoses   •   10 hardware   •   11–12 cluster   •   13 replicatie   •   14 bronnen   •   15 statistiek   •   16 toepassing
---
# 1   Doelfunctie en identificeerbaarheid
Noem de drie taken I, D en C. Elke kandidaat x bestaat uit een fasecircuit, een DQI-circuit en een factorisatie met vijftien laadcircuits. Het domein van toegelaten x wordt bepaald door de drie officiële controles. Een afwijzing rapporteren we apart van een eindige kost. Definieer B als de vaste referentiekosten en C als de gemeten kosten. [1–3]
> S(x) = [(B_I/C_I) × (B_D/C_D) × (B_C/C_C)]^(1/3)
## Stelling 1   Exacte vergelijking zonder kalibratie van B
Voor twee toegelaten portfolio’s x en y, geëvalueerd met dezelfde referentiekosten, zet r_j = C_j(y)/C_j(x). Dan geldt
> log S(y) − log S(x) = − [log r_I + log r_D + log r_C] / 3.
Bewijs. Deel de twee geometrische gemiddelden. Elke factor B valt weg. De logaritme van het resterende product is de som van de logaritmen. Dit is exact voor de betreffende realisaties van de kosten. De verwachting van de logscore is in het algemeen ongelijk aan de logaritme van de verwachte score.
## Consequenties voor prioritering
De elasticiteit van S ten opzichte van elke afzonderlijke kost is −1/3. Voor een relatieve daling d in één taak is de relatieve scorewinst exact (1 − d)^(-1/3) − 1. De Taylorreeks begint met d/3 + 2d²/9. Bij grote wijzigingen gebruiken we de exacte vergelijking.
||Doel op 18 december|Score|Daling één taak|Daling elke taak
|Top 100|33,78901|1,448%|0,485%
|Top 15|34,88373|10,438%|3,608%
|Top 3|36,23979|20,120%|7,215%
|Eerste plaats|36,81243|23,790%|8,658%

! Tabel 1. Voor de drempel T zijn de kolommen respectievelijk 1 − (S/T)³ en 1 − S/T. Afronding op drie decimalen. Voor voorbijgaan is een strikt grotere verbetering vereist.
Een publieke score identificeert slechts het kostenproduct. Er zijn oneindig veel taakverdelingen met hetzelfde product. De strategie van concurrenten is daarom niet uit hun totaalscore af te leiden.
---
# 2   Inverse wortel en fasebudget
De eerste taak verlangt voor ieder geheel getal x van 1 tot en met 3.133.452 een fase van 1/√x omwentelingen, modulo één. Het invoerregister van 22 qubits moet terugkeren naar x. Alle hulpqubits moeten eindigen op nul. De standaardcontrole voert per x 64 metingen uit, samen 200.540.928 uitvoeringen. [2, I]
## Fasefout op de cirkel
Voor gemeten fase a en doel b is de afstand de kleinste absolute waarde van a − b − k over gehele k. De kortste weg van 0,999 naar 0,001 is dus 0,002. De verifier vergelijkt in vastekommarekenkunde met 64 fractionele bits. De tolerantie is 2^(-24)/√x.
Laat m de kleinste resterende tolerantie in omwentelingen over alle gecontroleerde gevallen zijn. Laat N het gemiddelde aantal te synthetiseren rotaties zijn, F de gemiddelde Toffoli-telling en t het overige aantal T-poorten. Het officiële model voor N groter dan nul is
> ε = πm/N                 g(ε) = 0,56 log2(1/ε) + 5,3
> C_I = Q × [F + (t + N g(ε))/4].
Bij N gelijk aan nul vervalt de rotatieterm. Anders vereist de implementatie strikt positieve marge. Een zuivere reductie in poorten die de gehele marge verbruikt kan daardoor worden afgewezen.
## Gevolg voor lokale optimalisatie
Houd Q, F, t en N vast en halveer de positieve marge. De logaritme stijgt met één. De extra kosten bedragen exact 0,14 QN. Een bewerking die tegelijk h Toffoli’s bespaart compenseert dit verlies pas als h groter is dan 0,14 N. Dit geeft een falsifieerbare voorspelling voor een gecontroleerde proef met identieke uitvoeringspaden.
De gemelde verandering van 60.127,7853 naar 60.127,7266 is bij verder gelijke kosten ongeveer 0,000011 scorepunt waard. Eén afgeronde publieke score geeft hiervoor weinig zekerheid. Bij de replicatie was N gelijk aan 33. Voor Q = 36 kost een halvering van de marge dan 166,32 kosteneenheden. De bestaande breedte-audit op 36 qubits vond binnen de onderzochte herschrijvingen geen directe besparing. De aanvullende begrensde scan brak symbolische producten met meer dan 64 termparen af. Beide nulresultaten laten andere circuitvormen open.
! Bronnen voor de lokale vergelijking zijn SUBMISSIONS.md, de breedte-audit van 16 december en analysis/race18/probe.py. Deze audit is geen formeel optimaliteitsbewijs.
---
# 3   DQI en onzekere foutkansen
De tweede taak vergelijkt de toestand van de registers en de fase op getrokken invoer. De verifier telt per uitvoering maximaal één fout. Laat K het aantal fouten in n = 102.400 uitvoeringen zijn. Onder het binomiale model bepaalt de eenzijdige bovengrens p de herhalingsfactor. [2, D en 4]
> P(Bin(n, p) ≤ K) = δ                  δ = 2^(-128)
Voor K kleiner dan n is dit het bovenstaartkwantiel van een bètaverdeling met parameters K + 1 en n − K. Voor K = 0 volgt direct uit (1 − p)^n = δ dat p = 1 − δ^(1/n). Numeriek gebruiken we de inverse overlevingsfunctie, omdat 1 − δ in standaard dubbele precisie tot 1 afrondt.
> R(p) = ln(2) / [−ln(0,5 + 2√p)]               C_D = R(p) Q² T
T is hier het gemiddelde aantal uitgevoerde Toffoli-equivalenten volgens de DQI-teller. De verifier verwerpt p vanaf 1/16. Bij n zoals hierboven is R zelfs zonder waargenomen fouten groter dan één.
||Fouten K|Bovengrens p|Factor R|Δ score t.o.v. K=0
|0|0,000866059|1,191260|0
|1|0,000910420|1,196731|−0,05132
|2|0,000948816|1,201388|−0,09475
|5|0,001047950|1,213105|−0,20306
|10|0,001188030|1,229011|−0,34786

! Tabel 2. Conditionele verschillen met een fictieve nul-foutenreferentie van 33,62516 bij constante Q en T. Dit reconstrueert geen verborgen fouten van een Kaggle-inzending.
## Onafhankelijke numerieke controle
Voor deze vijf waarden vergeleken we de bètakwantielen van SciPy met de twee statistische functies uit de lokale officiële bron. De absolute afwijking voor p bleef kleiner dan 10^(-12). Deze controle betreft de berekening na het tellen van fouten. Ze valideert de circuituitvoering zelf niet.
De bovengrens beschrijft de foutkans onder de voorgeschreven invoerverdeling. Het interval geeft geen betrouwbaarheidsgrens voor de rangpositie of voor de scorewinst van twee adaptief geselecteerde kandidaten.
---
# 4   Breedte en tijdelijke opslag
De binaire representatie bevat 4.165 registers. Daarvan zijn 70 syndroomregisters van elk 12 qubits. De resterende 4.095 registers bevatten klassieke meetgegevens. De verifier controleert dat de quantumposities onderling disjunct zijn. [2, D]
## Stelling 2   Een grens aan winst door breedte alleen
Omdat de 70 verzamelingen van telkens 12 posities disjunct zijn, bevat hun vereniging precies 840 posities. Dus Q is minstens 840. Houd alle andere kosten en de herhalingsfactor vast. Uit stelling 1 en de kwadratische factor Q² volgt voor elke toegelaten wijziging van uitsluitend de breedte
> S_nieuw ≤ 33,62516 × (900/840)^(2/3) = 35,20788.
Dit is een bovengrens. De berekening levert geen constructie die 840 bereikt. Zelfs op de grens moet het product R × T nog met ruim 12,5% dalen om de kopscore alleen via DQI te evenaren.
## Methode voor de statische scan
De lezer volgt de operandkolommen van het vastgelegde KMB-bestand. De 840 gereserveerde draden blijven buiten de telling. Een tijdelijke positie telt vanaf de eerste aanraking tot een herkende reset. We tellen vóór de vrijgave. Het eerste model geeft uitsluitend vrij bij een onvoorwaardelijke reset. Het tweede doet dit ook bij bewaakte resets, zelfs wanneer de voorwaarde mogelijk onwaar is.
||Vrijgave na reset|Piek|Index eerste piek|Operaties op piek
|Onvoorwaardelijk|60|82.302.967|25.877.081
|Ook voorwaardelijk|60|82.302.967|21.585.955

! Tabel 3. Index vanaf nul in de volledige stroom. De laatste kolom telt uitsluitend de 42.234.340 instructies met quantumoperanden. Bronbestanden zijn width.cpp en width.txt.
Het tweede model onderschat mogelijk de bezetting na een overgeslagen reset. Beide modellen kunnen juist overschatten doordat ze een door omkeerbare logica herstelde nul niet herkennen. Ook volgen ze de verplaatsing van nulwaarden door een SWAP niet. Geen van beide uitkomsten bewijst dat alle 900 fysieke posities noodzakelijk zijn. De volgende test vergelijkt de statische telling op kleine, controleerbare voorbeelden met een uitvoeringstrace.
---
# 5   Chemie en numerieke robuustheid
Voor FeMoCo met 76 ruimtelijke orbitalen en 113 elektronen levert het portfolio een factorisatie en vijftien laadcircuits. De verifier reconstrueert de werkelijk geladen woorden. De twee residuen zijn Frobeniusnormen voor de één- en tweelichaamscomponenten. Beide mogen hoogstens 0,020 hartree bedragen. Elk afzonderlijk laadcircuit mag hoogstens 128 qubits gebruiken. [2, C]
> λ_eff = √[G (2Λ − G)]                  C_C = λ_eff × T_totaal × Q_totaal
G is het energieverschil volgens de SOS-constructie en Λ de LCU-normalisatie. Bij de opgeslagen VQCC-06-meting zijn Λ = 282,42551188 en G = 3,9148990772. De grenzen Λ groter dan 49 en G groter dan 3,914898 zijn strikt. De berekende kosten bedragen 46,86158679 × 12.870 × 405 = 244.258.991,93 na afronding.
||Grootheid|Waarde in Ha|Grens in Ha|Speling in µHa
|Residu 1|0,019998704|≤ 0,020|1,2961
|Residu 2|0,019998800|≤ 0,020|1,1997
|Energieverschil|3,914899077|> 3,914898|1,0772

! Tabel 4. Eén microhartree is 10^(-6) hartree. De afstanden zijn uit de ongeronde waarden berekend. Dit zijn deterministische marges van één uitvoering, geen geschatte standaardfouten.
## Waarom eerst de geladen woorden constant houden?
Bij gelijkblijvende heuristiek, breedte en woorden bestaat T uit 6.422 vaste eenheden plus tweemaal het aantal CCX-poorten per doorgang. De matrix W heeft dimensies 9 × 127 × 45. De 1.219 × 75 opgeslagen hoekwoorden liggen tussen 0 en 127. De inventaris telt 3.224 CCX. Eén minder projecteert een winst van 0,001742 punt. De onderliggende factorisatie blijft dan buiten de vergelijking, mits de teruggelezen woorden werkelijk gelijk blijven.
De grootste lader telt 245 CCX. Het eerste experiment vergelijkt voor alle geldige adressen de geleverde woorden, herstelde hulpbits en fasen met de referentie. Bij gelijk resultaat volgt de officiële integrale controle. Een variatie in de factorisatie krijgt een eigen experiment omdat die tegelijkertijd G, Λ en de residuen kan verplaatsen.
---
# 6   Welke effecten zijn waargenomen?
De zeven publieke beoordelingen omvatten drie inzendingen met dezelfde beschreven publieke basis. De referentie komt uit de publieke lijn van alexchilton en goodpjw2008. VQCC-03 gebruikt de aan David Pilný toegeschreven ACC1-variant. VQCC-04 introduceert een eigen rotatieaanpassing. De latere varianten bevatten ook de aan maoxin123 toegeschreven gewijzigde lader. [3]
||Kaggle-ID|Variant|Publieke score|Δ vorige rij
|59313697|Publieke basis|33,62335|—
|59313713|VQCC-01|33,62340|+0,00005
|59456051|VQCC-02|33,62335|−0,00005
|59468334|VQCC-03|30,17216|−3,45119
|59512295|VQCC-04|33,62335|+3,45119
|59536407|VQCC-05|33,62509|+0,00174
|59569478|VQCC-06|33,62516|+0,00007

! Tabel 5. Volgorde volgens de Kaggle-tijdstempels. De verschillen zijn beschrijvend. De grote sprong bij VQCC-04 omvat de terugkeer naar het eerdere DQI-circuit.
## Een gecontroleerd bestandsverschil
We herberekenden de SHA-256 van beide laatste ZIP-bestanden en alle 36 uitgepakte leden. Van de achttien leden per archief veranderde alleen dfthcsos/submission.npz. Dit is bewijs voor één bestandswijziging. Binnen een NPZ kunnen meerdere parameters tegelijk veranderen.
Met 244.259.400,46 als eerdere geraamde chemiekost en 244.258.991,93 als nieuwe meting geeft stelling 1 een voorspelde winst van 0,00001875. Publiek verscheen 0,00007. Het restant van 0,00005125 is groter dan de maximale gezamenlijke afrondingsfout van 0,00001 bij afronding van twee scores op vijf decimalen.
Daarmee volstaat afronding alleen niet als verklaring onder dit kostenmodel. Mogelijke verklaringen zijn verschillen in bemonstering en afwijkingen van de geraamde kosten. De drie basisinzendingen leveren onvoldoende gegevens om deze mechanismen te scheiden. De geobserveerde spreiding van 0,00005 is geen universele detectiedrempel.
---
# 7   Een experiment per wijziging
## Primaire onderzoeksvraag
Levert een vooraf gespecificeerde aanpassing een positieve gemiddelde logscorewinst op nieuwe testinvoer, zonder een grotere kans op afwijzing? Registreer voor de start de ouderhash, het gewijzigde onderdeel, de voorspelde winst, de rekenbegroting en de primaire uitkomst. Gebruik dezelfde softwareversies voor ouder en kandidaat.
## Gepaarde waarnemingen
In de officiële code wordt de standaardzaadwaarde afgeleid van de circuithash en eventueel een salt. Dezelfde salt geeft bij een andere hash doorgaans een andere toevalsreeks. Gebruik daarom voor een lokale gepaarde proef dezelfde expliciete seeds waar ondersteund. Controleer daarnaast de invoer per batch. Afwijkend toevalsverbruik kan de feitelijke koppeling verbreken. Laat de officiële eindcontrole ongewijzigd.
> d_j = log S_nieuw,j − log S_ouder,j       Δ = gemiddelde van de d_j
De koppeling verlaagt de variantie alleen bij positieve covariantie. Uit Var(A − B) = Var(A) + Var(B) − 2 Cov(A,B) volgt waarom we per paar zowel de kosten als de gemeten correlatie bewaren. Het terugtransformeren met exp(Δ) − 1 geeft de relatieve verandering van het geometrische gemiddelde.
## Ontwikkeling, selectie en bevestiging
Gebruik acht vooraf gekozen seedparen als verkennende controle. Leg daarna het ontwerp vast en reserveer onafhankelijke paren voor bevestiging. Als de geschatte standaardafwijking s is en de relevante logwinst h, vraagt een eenzijdige normale benadering met 5% foutkans en 80% onderscheidingsvermogen ongeveer (2,487s/h)² paren. Deze planningsregel veronderstelt onafhankelijke paren en een stabiele variantie.
Bij zeldzame fouten kan die benadering misleiden. Zelfs nul afwijzingen in acht onafhankelijke runs geeft een eenzijdige 95%-bovengrens van 1 − 0,05^(1/8), circa 31,2%. Rapporteer afwijzingen afzonderlijk en trek geen winstconclusie uit uitsluitend geslaagde runs. Voor meerdere bevestigende vergelijkingen leggen we het aantal vooraf vast en corrigeren we de toetsgrens.
! Dagelijkse openbare scores zijn adaptieve feedback. Gebruik maximaal drie afzonderlijke varianten, één combinatie en één reserve binnen het actuele teamquotum. Een vrije plaats verplicht niet tot inzenden.
---
# 8   Modelselectie onder rekenbudget
## Voorstel voor een lerende zoekprocedure
Registreer ook mislukte proeven. Een classificatiemodel schat de kans op geldig resultaat. Een tweede model voorspelt de verdeling van de logwinst bij geldigheid. Een derde schat de rekentijd, inclusief de tijd van afgebroken proeven. Voor een variant x en minimale relevante logwinst h gebruiken we als eerste rangschikking
> A(x) = P(geldig | x) × E[max(Δ − h, 0) | geldig, x] / E[tijd | x].
Dit is een beslisregel voor de volgende proef. Bij gedeelde rekenmiddelen, sterke afhankelijkheid tussen varianten of onzekere wachttijden kan de optimale batch afwijken. Vergelijk met willekeurige selectie en rangschikking op mechanistisch voorspelde kosten bij identiek rekenbudget. Meet de beste bevestigde score na elk rekenuur. [5]
Splits de gegevens chronologisch én per familie van oudercircuits. Varianten met bijna dezelfde bestanden kunnen anders zowel in training als validatie vallen. Alleen kenmerken die vóór de voorspelling bekend zijn mogen als invoer dienen. Zeven publieke beoordelingen zijn onvoldoende om de voorgestelde procedure empirisch te valideren.
## Vier scenario’s bij vaste overige factoren
FIG
! Figuur 1. De horizontale schaal begint bij 33,0. De verticale lijn markeert 36,81243. Alleen de bovenste balk is een gemeten score. Overige waarden komen uit budget.py.
||Scenario|Q bij DQI|R × T relatief|C_I relatief|CCX per pass
|Referentie|900|1,00|1,00|3.224
|Eerste stap|893|1,00|1,00|3.130
|Combinatie|880|0,98|0,97|3.000
|Ambitie|870|0,93|0,93|2.700

! Het ambitieuze scenario vereist tegelijk 30 posities minder, tweemaal 7% kostendaling en 524 CCX minder per doorgang. De cijfers drukken geen waarschijnlijkheid uit. Verandering van de chemische normalisatie, breedte of vaste kosten vraagt een nieuwe projectie.
---
# 9   Wat past er in vijf terabyte?
## Dichte toestandsvector tegenover verificatie
Een algemene zuivere toestand op q qubits bevat 2^q complexe amplitudes. Bij b bytes per amplitude is M = b × 2^q. Een dichte simulatie met dubbele precisie gebruikt 16 bytes per amplitude. Voor 900 qubits komt dit neer op circa 1,35 × 10^272 bytes. De afzonderlijke wedstrijdcircuits worden apart uitgevoerd. Hun breedtes worden niet opgeteld.
||Qubits|Complex 64 bits|Complex 128 bits
|36|0,50 TiB|1 TiB
|37|1 TiB|2 TiB
|38|2 TiB|4 TiB
|39|4 TiB|8 TiB
|40|8 TiB|16 TiB

! Tabel 6. Alleen de amplitudes. Eén TiB is 2^40 bytes. Vijf decimale TB is 4,547 TiB. Een vector van 38 qubits in dubbele precisie laat dan in totaal ongeveer 602 GB over voor het besturingssysteem, buffers en andere processen.
## Drie DDR4-systemen met elk 100 Gbit/s
Bij een gelijke verdeling van 4 TiB draagt elk systeem 1,466 TB. Verzendt elk systeem gelijktijdig de helft van zijn partitie, dan is de ondergrens per uitwisseling 0,733 TB gedeeld door 12,5 GB/s, dus 58,64 seconden. Voor de volledige partitie is het 117,28 seconden. Dit veronderstelt onafhankelijke links, gelijktijdig ontvangen en geen protocolverlies. Lokale poorten kunnen zonder deze uitwisseling werken.
Een gelijkmatige verdeling over drie machines is een rekenvoorbeeld. NVIDIA’s gedocumenteerde routine voor gedistribueerde indexwissels verdeelt over een macht van twee GPU’s. Vier kaarten van 20 GB leveren samen nominaal 80 GB videogeheugen. Zelfs bij perfecte verdeling past daarin hoogstens een dichte vector van 32 qubits met dubbele precisie, vóór werkruimte. Hostgeheugen blijft een afzonderlijke laag. [6–9]
De wedstrijdverifier volgt basiswaarden en fasen voor een beperkte familie van poorten. Hij hoeft geen algemene toestandsvector te bewaren. Verdeel daarom eerst onafhankelijke experimenten over de machines. De winst van deze aanpak hangt af van gemeten doorvoer, lokale geheugencapaciteit en de beschikbaarheid van de invoerbestanden.
---
# 10   Van drie machines naar één proef
## Capaciteitsvoorwaarde per machine
Laat M_j de beschikbare capaciteit op machine j zijn vóór het reserveren van werkruimte. Laat f_j het deel zijn dat gereserveerd blijft. Voor een gelijke verdeling over p machines moet elk bruikbaar geheugen minstens één partitie kunnen dragen. De volgende grens negeert de granulariteit van partities en de beperkingen van de simulator.
> q_max = floor(log2[p × min_j((1 − f_j) M_j) / b])
De som van de capaciteiten geeft een zwakkere noodzakelijke voorwaarde als de simulator ongelijke blokken toelaat. Voor 5 decimale TB in totaal is de maximale theoretische reserve bij 38 qubits met dubbele precisie 12,04%. Verdelen over drie even grote machines met een reserve van 10% laat nog maar circa 34 GB per machine vrij boven de gereserveerde ruimte.
||Voorbeeld in TB|Reserve|Somgrens|Gelijke partities
|5/3 + 5/3 + 5/3|10%|38|38
|5/3 + 5/3 + 5/3|15%|37|37
|2 + 2 + 1|10%|38|37

! Tabel 7. Theoretische aantallen qubits bij 16 bytes per amplitude. Dit zijn rekenvoorbeelden voor het eerdere plan van 5 TB. De gekozen opzet staat op pagina 12. Het programma cluster.py rekent andere verdelingen door.
## Platform en toewijzing
Het systeem met twee Xeon Platinum 8276L-processors heeft volgens opgave een Supermicro X11DPH-i. De CPU-specificatie noemt 4,5 TB per socket. De fabrikant van het bord vermeldt maximaal 2 TB Optane PMem 100 of 4 TB 3DS DDR4. Die maxima mogen niet worden opgeteld. De afzonderlijke meetmachine node2 meldt twee Xeon Platinum 8259CL-processors en één RTX A5000. De DDR5-machine is nog niet gemeten. [6–9]
## Een toetsbaar netwerkexperiment
Meet eerst gelijktijdige overdracht tussen de drie hosts met buffers groter dan de caches. Leg per host verzonden bytes en verstreken tijd vast. Meet daarna een lokale en een gedistribueerde stap met gelijke rekenlast. Rapporteer per proef de traagste host. Een enkele 100 Gbit/s-link bepaalt geen totale doorvoer wanneer de switch of meerdere processen bandbreedte delen.
Voor het wedstrijdportfolio kunnen de machines onafhankelijk een referentie, een kandidaat en een herhaling uitvoeren. Synchroniseer invoerbestanden op hash en verzamel alleen logboeken en meetwaarden. Meet de doorvoer in volledig gecontroleerde kandidaten per uur.
---
# 11   Voorgestelde taakverdeling
De uiteindelijke opzet bestaat uit twee DDR4-machines met elk circa 2 TB Optane en één DDR5-machine voor GPU-werk. De circa twaalf DDR4-modules van 64 GB interpreteren we hier als totaal voor beide machines. De werkelijke verdeling, firmware-instellingen en de 100 Gbit/s-verbinding moeten vóór ingebruikname worden gecontroleerd. [6–12]
||Machine|Configuratie|Eerste taak
|Supermicro X11DPH-i|2 × Xeon 8276L|Referentie en herhaling
|Gigabyte MD71-HB1|2 × Xeon 8259CL|Officiële verificatie
|EPYC 9254|2 × 16 GB DDR5|GPU-experimenten

! Tabel 8. Het plan voorziet in vier RTX 4000 Ada-kaarten van elk 20 GB bij de EPYC. De vier GPU’s zijn niet gemeten. Bij de Xeon 8259CL werd één A5000 aangetroffen. De EPYC heeft twaalf geheugenkanalen, waarvan twee modules er maximaal twee benutten.
## Waarom het besturingssysteem minder ziet
De EDAC-inventaris van node2 registreerde vier niet-vluchtige modules van elk 514.624 MiB en zeven DDR4-modules van 65.536 MiB. Drie DDR4-modules hoorden bij de eerste socket en vier bij de tweede. De machine meldde circa 1.428 GiB online geheugen. Een verschil met de geïnstalleerde capaciteit is op zichzelf geen bewijs voor een defect. Controleer namespaces, NUMA-toewijzing en firmware vóór wijzigingen.
In Memory Mode werkt DRAM als cache. Twee machines met elk 2 TiB zichtbaar geheugen houden bij 10% reserve samen 3,6 TiB over. Dat begrenst een dichte vector met dubbele precisie tot 37 qubits. In App Direct is de persistente opslag niet automatisch beschikbaar als gewoon werkgeheugen. Alleen als de software en configuratie dit toelaten, kan een extra geheugengebied bijdragen.
## Netwerk en videogeheugen
Bij twee gelijke machines kost een gelijktijdige uitwisseling van de helft van ieders 38-qubitpartitie minimaal 87,96 seconden per richting bij full duplex 100 Gbit/s. Dit is een verkeersberekening voor het geval de partities passen. Op node2 rapporteerde de actieve fysieke interface tijdens de inventarisatie 1 Gbit/s.
Begin op de EPYC met één kleine batch per GPU en meet de gezamenlijke hostpiek. Vier lokale geheugens van 20 GB maken van 32 GB DDR5 geen 112 GB gedeeld geheugen. Meet wachttijd en doorvoer alvorens een uitbreiding te dimensioneren.
---
# 12   Replicatie op node2
Op 18 december 2026 controleerden we opnieuw het VQCC-06-archief met SHA-256-prefix 1134325a64367d2f. We vergeleken de hashes van de Linux-uitbreiding kickmix en de verifiercode met de lokale exemplaren. De twee referentiebestanden voor FeMoCo kwamen overeen met de gepubliceerde hashes. Alle drie processen gebruikten de standaardinstellingen voor steekproefomvang en salt.
||Taak|Uitvoeringen|Tijd in seconden|Resultaat
|Invsqrt|200.540.928|132,57|PASS
|DQI|102.400|1199,12|PASS
|Chemie|78.016|132,75|PASS

! Tabel 9. Verstreken tijd per proces volgens GNU time. De processen overlapten deels op een gedeeld systeem. De som van 24,41 minuten is een rekenkundige som van procesduren. De tijd voor netwerkoverdracht, installatie en uitpakken is uitgesloten.
## Meetomgeving en geheugen
Twee Xeon Platinum 8259CL-processors, 48 fysieke kernen samen, Linux, Python 3.13.18, NumPy 2.5.5 en SciPy 1.18.1. Invsqrt gebruikte maximaal zestien werkprocessen en DQI vier. Voor chemie stond de limiet voor OpenBLAS op vier threads. Er is geen GPU-versnelling gemeten.
Voor DQI verzamelden we 367 momentopnamen van de proportionele geheugengrootte (PSS) van het actieve proces en zijn werkprocessen. Het grootste waargenomen totaal was 8,99 GiB. PSS verdeelt gedeelde pagina’s over processen. De intervallen varieerden, zodat kortdurende pieken gemist kunnen zijn. Deze steekproef is geen minimumvereiste voor een nieuwe machine.
## Uitkomst en interpretatie
Invsqrt bereikte bij x = 484 een maximale fout van 99,8823% van de tolerantie. DQI telde 1 waardefout en 0 fasefouten. De gemeten herhalingsfactor was 1,196731. De chemiekosten bedroegen 244258991,93.
Met de drie referentiekosten uit tools/score_calc.py geeft deze lokale combinatie 33,57387. De historische publieke score is 33,62516. Het verschil van circa −0,05129 ligt dicht bij de gevoeligheid voor één extra DQI-fout uit tabel 2. Die overeenkomst maakt deze verklaring plausibel. De publieke foutentelling is onbekend en de oorzaak is dus niet vastgesteld. We hebben geen nieuwe wedstrijdinzending gedaan.
---
# 13   Bronnen en reproduceerbaarheid
## Primaire bronnen
[1   Khattar, Rubin, Gidney, Broughton, Low en Babbush (2026) · arXiv 2610.23832](https://arxiv.org/abs/2610.23832)
! Leveraging verifiable structure in quantum circuits to find more efficient compilations with agentic AI. Geraadpleegde lokale versie van 22 oktober 2026 in official/competition_paper.txt.
[2   Google Quantum AI · Wedstrijddata en verifiercode](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/data)
! Lokale versies onder official/verifiers. I gebruikt invsqrt/verify_submission_invsqrt.py, regels 235–335. D gebruikt dqi/verify_submission_dqi.py, regels 130–169, 205–230 en 334–440. C gebruikt dfthcsos/verify.py, regels 316–380 en 473–555. De SHA-256-waarden staan in evidence.json.
[3   Kaggle · Publiek klassement, momentopname van 18 december 2026](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/leaderboard)
! Eigen beoordelingen staan in analysis/race18/observations.json. Zie SUBMISSIONS.md voor bijdragen van derden en de kandidaatgeschiedenis. De oorspronkelijke projectmap bevat de archieven. De bewijslijst deelt alleen hashes en afgeleide cijfers.
## Statistische methoden
[4   NIST/SEMATECH · Confidence intervals for a proportion, § 7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
! De specifieke eenzijdige grens en het betrouwbaarheidsniveau volgen uit de DQI-code. check.py toetst deze implementatie aan de inverse bovenstaart van de bètaverdeling.
[5   Shahriari e.a. (2016) · Taking the Human Out of the Loop, Proceedings of the IEEE](https://doi.org/10.1109/JPROC.2015.2494218)
! De voorgestelde selectie per rekenuur is een ontwerpkeuze voor dit project. Er is nog geen empirisch aangetoonde meerwaarde ten opzichte van willekeurige selectie.
## Hardware en simulatie
[6   Intel · Xeon Platinum 8276L, geheugenspecificaties](https://www.intel.com/content/www/us/en/products/sku/192475/intel-xeon-platinum-8276l-processor-38-5m-cache-2-20-ghz/specifications.html)
[7   Supermicro · X11DPH-i, Memory Capacity](https://www.supermicro.com/en/products/motherboard/X11DPH-I)
[8   NVIDIA · RTX 4000 Ada Generation, datasheet](https://www.nvidia.com/content/dam/en-zz/Solutions/products/workstations/nvidia-rtx-4000-datasheet.pdf)
[9   NVIDIA · cuStateVec Distributed Index Bit Swap API](https://docs.nvidia.com/cuda/cuquantum/26.09.0/custatevec/overview/distributed-index-bit-swap.html)
[10   AMD · EPYC 9254, geheugenkanalen en PCIe](https://www.amd.com/en/products/processors/server/epyc/4th-generation-9004-and-8004-series/amd-epyc-9254.html)
[11   Gigabyte · MD71-HB1, twaalf DIMM-posities](https://download.gigabyte.com/FileList/EBrochure/MD71-HB1_datasheet_v1.0.pdf)
[12   Lenovo Press · Optane PMem 100, Memory Mode en App Direct](https://lenovopress.lenovo.com/lp1066-intel-optane-persistent-memory-100-series)
## Bestanden bij deze versie
De bewerkbare hoofdtekst staat in paper/v06/paper.md; build.py bouwt de PDF. De eerdere versie blijft een bronsnapshot. De nieuwe analyse, controles en hashrapporten staan onder analysis/circuit_reuse_20261218. cluster.py berekent capaciteitsgrenzen zonder wedstrijddata. De oorspronkelijke dossiercontrole vraagt de apart verkregen ouderarchieven. Geen van deze controles reproduceert de verborgen scoreomgeving van Kaggle.
---
# Bijlage A   Detectie van kleine effecten
## Twee onderzoeksvragen, twee toetsen
Een hogere gemiddelde logscore en vaker winnen op een onafhankelijke invoer zijn verschillende doelen. Een kandidaat die vaak een klein voordeel heeft en soms veel verliest, kan positief scoren op de tweede maat en negatief op de eerste. We gebruiken de gemiddelde logwinst voor de primaire vergelijking. Een tekentoets beschrijft als aanvulling hoe consequent het voordeel optreedt.
Veronderstel onafhankelijke paren en voor elke niet-gelijke uitkomst onder de nulhypothese een succeskans van maximaal 1/2. Bij n niet-gelijke paren en w positieve uitkomsten is de eenzijdige p-waarde de som van de binomiale kansen voor w tot en met n successen bij kans 1/2. Rapporteer het aantal gelijke waarden afzonderlijk. Afwijzingen mogen niet achteraf als gelijke waarden verdwijnen.
||Positieve paren|Eenzijdige p|Na 5 toetsen|Onder 0,05?
|8 van 8|0,003906|0,019531|Ja
|7 van 8|0,035156|0,175781|Nee
|6 van 8|0,144531|0,722656|Nee

! Tabel A1. Voorbeeld met vijf vooraf vastgelegde vergelijkingen en Bonferroni-correctie. De vijf dagelijkse inzendplaatsen vormen niet vanzelf vijf vooraf geregistreerde hypothesen.
## Plannen op basis van gewenste precisie
Stel dat de standaardafwijking van het gepaarde logverschil tweemaal het minimaal relevante verschil bedraagt. De normale benadering op pagina 8 vraagt 25 onafhankelijke paren voor één vergelijking. Bij vijf vergelijkingen en een gedeelde foutkans van 5% stijgt dit tot 41 paren per vergelijking. De aannames over spreiding moeten uit een aparte pilot komen.
Voor de veiligheid van een release is de bovengrens bij nul afwijzingen een andere vraag. Wie bij 95% eenzijdige betrouwbaarheid een afwijzingskans vanaf 1% wil uitsluiten, heeft bij nul afwijzingen ten minste 299 onafhankelijke uitvoeringen nodig. Dat volgt uit 0,99^n ≤ 0,05. Dit is een illustratie van de bewijslast, geen wedstrijdvereiste.
## Bescherming tegen adaptieve selectie
Sluit de ontwikkelset vóór bevestiging af. Registreer alle bekeken configuraties, ook varianten zonder publieke inzending. Als een negatieve bevestiging aanleiding is om opnieuw te ontwerpen, krijgt het vervolg een nieuwe onafhankelijke evaluatieset. Een hergebruikte set blijft waardevol als regressietest, maar verliest haar functie als onafhankelijke bevestiging.
---
# Bijlage B   Waarde voor de eindoplossing
## Van drie machines naar kortere beslissingen
Onze primaire maat is de tijd tussen een vastgelegd ontwerp en een reproduceerbaar besluit om dit ontwerp te behouden of af te wijzen. Meet daarnaast het aantal volledig gecontroleerde kandidaten per uur en de beste bevestigde logwinst per kWh. Voor de laatste maat ontbreken nog vermogensmetingen. Een hogere bezettingsgraad alleen rechtvaardigt geen investering.
Noem de tijd voor de referentie a en die voor de kandidaat b. Op één machine na elkaar is de tijd a + b. Op twee onafhankelijke machines is het ideale resultaat max(a,b) plus de tijd h voor synchronisatie en overdracht. Parallel uitvoeren loont als h kleiner is dan min(a,b). Bij gelijke looptijden en verwaarloosbare overhead is de versnelling maximaal twee voor dit paar. De derde machine kan intussen een volgend ontwerp voorbereiden.
## Gecontroleerd hergebruik van meetresultaten
Voor VQCC-05 en VQCC-06 levert een vergelijking op bestandsinhoud alleen de chemietaak als gewijzigd op. De nieuwe planner reuse.py berekent dit per taak uit de uitgepakte leden. Voor hergebruik moet ook de context overeenkomen. Daaronder vallen verifier, simulator, referentiegegevens, seeds, steekproefomvang en numerieke omgeving. De planner kan die gelijkheid niet zelf bewijzen en kiest bij onzekerheid alle taken.
> Verkennende tijdwinst bij uitsluitend chemie     90,9% van de som van de drie tijden
Deze projectie gebruikt de tijden van pagina 13. De chemische deelproef duurde 132,75 seconden. Bij een bevestiging van een nieuwe versie draaien alle drie de controles, ook wanneer de invoer van twee taken ongewijzigd bleef. De projectie is geen gemeten versnelling door extra hardware.
## Beslisproef voor verdere investering
Vergelijk dezelfde vooraf gekozen ontwerpen op één Xeon en op twee Xeons met onafhankelijke wachtrijen. Wissel de rollen van referentie en kandidaat om machine-effecten te meten. Voeg vervolgens de GPU-machine toe voor uitsluitend aantoonbaar versnelde onderdelen. Houd gegevens, seeds en tijdsbudget gelijk. Rapporteer per opstelling de mediaan en de langzaamste tien procent van de looptijden, afwijzingen en doorgerekende varianten.
Het besliscriterium is een aantoonbare verkorting van de tijd tot een geldige verbetering. Als de wachtrij vóór de CPU-verifier groeit, gaat prioriteit naar de CPU-controles. Als de rekenstappen op de GPU wachten op hostgegevens, onderzoeken we eerst geheugenbezetting, bandbreedte en batchgrootte.

---
# Bijlage C   Een gedeeld patroon is nog geen gedeelde berekening
## Architectuur en uitvoeringscontext
De vijftien chemieladers delen elf adresqubits en vijf woordregisters van zeven qubits. Alleen de eerste ontvangt nulwoorden. Elke volgende ontvangt de vorige batch. De gebruikelijke XOR-constructie laadt daarom het verschil tussen twee batches. De officiële controle voert de keten voorwaarts en achterwaarts uit. Elke lader afzonderlijk op nulwoorden testen volstaat niet. [2, C]
## Drie soorten hergebruik
Een gedeeld programmafragment bespaart ontwikkelwerk. De poorttelling daalt pas als een reeds beschikbare quantumwaarde een nieuwe berekening vervangt. Geheugen kan worden hergebruikt nadat zijn toestand aantoonbaar is opgeruimd, ook wanneer het register buiten de huidige subroutine tijdelijk ongebruikt lijkt.
Bevat een draad al ab, dan levert een CNOT dat product elders. Voor het complement 1 XOR ab is ook een X nodig. Een XOR-combinatie van bestaande waarden kan eveneens volstaan. Andere operanden rechtvaardigen die gelijkheid niet vanzelf.
## De geldige deelruimte hoort bij het bewijs
Hier zijn 76 + 9 × 127 = 1.219 adressen geldig; daarnaast bestaan 829 opvuladressen. Onze eerste implementatie eiste ten onrechte overal faseherstel. Vijf ouderladers laten buiten het geldige domein voor sommige meetuitkomsten een fase achter. De analyse volgt alle adressen, maar certificeert de geldige deelruimte en de werkelijk doorgegeven woorden. Protocolcorrecties zijn bewaard. Dit bewijst geen identiteit voor willekeurige invoer op alle 128 draden.
## Consequentie voor parallelisme
De vijf woordregisters kunnen niet tegelijk twee verschillende volgende batches bevatten. Extra registers, coherente adreskopieën en hun opruiming horen in de rekening van een alternatief ontwerp. Parallel plannen kan de diepte verlagen. De wedstrijd telt CCX-poorten; minder lagen alleen geeft geen scorewinst.
! Deze bijlagen voegen een eigen controle en een begrensd nulresultaat toe. De algebraïsche principes van hergebruik, tijdelijke AND en veilige uncomputation komen uit bestaande literatuur. Er wordt geen eerste ontdekking of bewezen optimale lader geclaimd.
---
# Bijlage D   Controle van alle adressen en meetuitkomsten
## Symbolische fase bij meten en opruimen
Alle datawaarden blijven in deze poortfamilie functies van het adres. Er zijn geen door meetuitkomsten bestuurde X-poorten. Meetuitkomsten verschijnen alleen in fasecorrecties. Voor een tijdelijke bitwaarde f(a) geeft meten in de X-basis en resetten een fase m f(a), met m de uitkomst. Door deze bijdrage per meting te bewaren, krijgt de totale fase de vorm
> P(a, m) = m_1 f_1(a) XOR ... XOR m_h f_h(a).
Na alle correcties is P voor iedere meetuitkomst nul als iedere coëfficiëntfunctie nul is op elk geldig adres. We evalueren de functies exact als bitvectoren. Dit voorkomt het expliciet enumereren van 2^h meetrecords. Het argument geldt voor de ondersteunde gatefamilie en invoertoestanden. Algemenere conditionele dataoperaties vragen een ander model.
## Methode en controles
Een onafhankelijke KMB-lezer valideert registerindeling, operandkolommen en aantallen. De adressen worden tegelijk gevolgd, met doorgegeven woorden tussen de laders. Voor elke HMR blijft een afzonderlijke symbolische uitkomst bestaan, ook als het klassieke bitnummer later wordt hergebruikt. Na elke lader worden selectie, tijdelijke draden en fase gecontroleerd. De optionele opgeslagen woordentabel wordt alleen als metadata vergeleken.
Tien gerichte controles omvatten ontbrekende fasecorrectie, vuile hulpdraden, hergebruik van een klassiek meetbit, verkeerde poortfamilie en detectie van een bekend dubbel product. Een afzonderlijke dichte vier-qubitsimulatie controleert beide meettakken op een coherente invoer met complexe amplitudes.
## Grenzen van de conclusie
De uitkomst is conditioneel op de semantiek van de ondersteunde KMB-poorten. Het uitvoeren van eigen code levert geen formeel geverifieerde parser op. Daarom vergelijken we zowel de geladen woorden als de circuitidentiteit met een tweede implementatie: de ongewijzigde officiële routine. De twee implementaties delen de bronbestanden en de registerbetekenis, maar niet de decoder of de uitvoeringscode. Het betreft een controle van implementatieconsistentie.
---
# Bijlage D2   Resultaten en onafhankelijke vergelijking
## Uitkomst van de voorwaartse analyse
||Maat|Resultaat|Betekenis
|Laders|15|Vastgelegde ouderbytes
|Instructies|591.395|Alle ondersteunde poorten
|CCX per doorgang|3.224|Onveranderde telling
|HMR in de keten|1.543|Elk symbolisch gevolgd
|Geldige adres-laderparen|18.285|15 × 1.219
|Gevonden vervangingen|0|Huidige volgorde

## Onafhankelijke kruiscontrole
De ongewijzigde officiële woordteruglezing slaagt op node2 voor alle 1.219 adressen, met 64 meetuitvoeringen per adres en zowel de voorwaartse als omgekeerde keten. Alle vijftien woordhashes zijn exact gelijk aan die van onze onafhankelijke lezer. De gemeten telling is 6.448 CCX voor beide doorgangen samen. De proef duurde 110,98 seconden. De chemische residuen en normalisatie zijn hierbij niet opnieuw berekend. Het volledige rapport staat in official_crosscheck.json.
! De eigen analyse certificeert de voorwaartse fase op alle meettakken. De officiële omgekeerde doorgang blijft een steekproef van meetuitkomsten. Voor een formele machinecontrole van het gehele bewijs ontbreken nog een geverifieerde parser en een bewijsassistent.
---
# Bijlage E   Welke herberekeningen vallen weg?
## De exacte onderzochte familie
Laat v_i(a) de huidige waarde op draad i zijn. Een CCX met controles u en v en doel t voegt het product v_u(a)v_v(a) aan t toe. Wij zoeken op het geldige domein naar een constante c en een verzameling I zonder t waarvoor
> v_u(a)v_v(a) = c XOR [XOR over i in I van v_i(a)].
Als die gelijkheid geldt, vervangen X en CNOT de CCX. Andere draden veranderen niet. Daardoor blijven alle latere datawaarden en fasebijdragen hetzelfde voor de bereikbare invoertoestanden. Dit volgt inductief over de resterende instructies. De zoekstap gebruikt Gauss-eliminatie over GF(2) op de exacte waarheidstabellen.
Dit omvat kopieën, complementen en meerdere reeds beschikbare tussenresultaten. De scan vond op geen van de 3.224 posities een vervanging. Het resultaat sluit deze familie in deze volgorde af. Het sluit geen gezamenlijke hersynthese van meerdere CCX-poorten uit, geen ander registerschema en geen verbeterde tabelrepresentatie.
## Telling, diepte en hardwaretijd
Een conservatief schema met disjuncte draden bereikt over de vijftien laders samen 3.101 CCX-lagen als Cliffordpoorten en feedforward nul tijd kosten. Het schema respecteert quantumafhankelijkheden en lezen vóór overschrijven van klassieke meetbits. Dit is een bereikbaar schema binnen dat ideale model, geen minimale diepte en geen gemeten hardwaretijd. De CCX-telling blijft 3.224.
Voor een hardwarevergelijking moeten naast logische breedte ten minste laagdiepte, meetvertraging, correctiecycli en de aanvoer van magische toestanden bekend zijn. Een bruikbare ondergrens voor de looptijd is het maximum van het uitvoeringspad en de tijd die de benodigde magische toestanden vergen. De omzetting van één CCX naar toestanden hangt af van de gekozen gadget. Hetzelfde aantal logische qubits past niet automatisch op evenveel fysieke IBM-qubits.
## Optionele metadata is geen circuitspecificatie
De werkelijk geladen woorden wijken op 1.246 van 91.425 posities af van de extra NPZ-tabel angle_words. De officiële verifier negeert die tabel en reconstrueert de woorden uit de circuits. Dit verschil bewijst op zichzelf geen fout in de chemische factorisatie. Een nieuwe compiler moet daarom de teruggelezen woorden van de ouder als referentie nemen. Alleen dezelfde NPZ-metadata bewaren garandeert geen gelijkblijvende berekening.
! Bewijsstukken: audit.py, test_audit.py, results.json en PROTOCOL_DEVIATION.md. Tijdmetingen van de eigen Python-controle zijn implementatiemetingen; zij zijn geen quantumlooptijd of onafhankelijke Kaggle-score.
---
# Bijlage F   Academische methoden en een concrete kostenproef
## QROM en ruimte-tijdruil
Low, Kliuchnikov en Schaeffer beschrijven het inzetten van tijdelijk geleende qubits bij toestandspreparatie. Berry en coauteurs werken QROAM en het opruimen met metingen uit voor quantumchemie. De bibliotheek Qualtran bevat hiervan concrete implementaties. Deze methoden leveren vergelijkingspunten, geen overdraagbare scoregarantie. [13–15]
Voor de generieke QROAMClean-bronformule, N/K + b(K − 1), nemen we N = 1.219 en b = 35. De dataregisters vragen reeds minstens 11 + 35K qubits. Dit negeert extra besturing en het passend maken van de complete geketende oracle. De gunstige aanname is dus bewust ruimer dan een uitvoerbaar vervangingscircuit.
||K|Dataqubits minstens|Kostenformule|Binnen 128?
|1|46|1.219,00|Ja, vóór extra hulp
|2|81|644,50|Ja, vóór extra hulp
|4|151|409,75|Nee
|8|291|397,38|Nee

Bij continue K heeft deze formule minimum 2 sqrt(Nb) − b = 378,11. Dat minimum volgt uit de rekenkundig-meetkundige ongelijkheid. Het is een minimum van de gerelaxeerde formule voor deze generieke constructie, geen ondergrens voor willekeurige tabelspecifieke circuits. De huidige laders tellen 199 tot 245 CCX. De generieke vervanging biedt op deze onverkorte gegevens daarom geen overtuigend voordeel, zelfs vóór aanvullende integratiekosten.
## Opruimen en multiplicatieve complexiteit
Gidneys tijdelijke AND maakt expliciet waarom een X-meting plus juiste fasecorrectie minder niet-Cliffordwerk kan vragen dan een volledige omgekeerde berekening. Meuli en coauteurs koppelen T-kosten aan het aantal AND-knopen van een Boolean netwerk. Dit motiveert zoeken naar minder onafhankelijke producten in plaats van alleen minder CNOT-poorten. Hun T-gatentelling is geen CCX-telling van deze wedstrijd. [16–17]
## Nieuwe hypothese voor de architectuur
Een gezamenlijk netwerk voor opeenvolgende deltawoorden kan andere producten delen dan apart geoptimaliseerde netwerken. De verifier verlangt na elke lader schoon werkgeheugen. Producten mogen dus niet als scratch over die grens. De vijf doorlopende woordregisters vormen de toegestane grensstaat. Een gedeeld product moet daarin omkeerbaar worden gecodeerd of binnen één lader winst geven. Dit voorstel is niet uitgevoerd.
---
# Bijlage G   Programmacode, bronnen en volgende proef
## Gerichte GitHub-vergelijking
Qualtran levert QROAMClean en SelectSwapQROM met expliciete kosten en registers. Caterpillar biedt gewogen pebbling: bewaren en herberekenen onder een geheugenlimiet. Unqomp controleert afhankelijkheden voordat hulpdraden worden opgeruimd. Qrisp herschikt een afhankelijkhedengraaf om diepte te verkleinen. De laatste drie ideeën helpen een toekomstige compiler ontwerpen; zij zijn in deze studie niet geïntegreerd of als snellere inzending gemeten.
||Project|Vastgelegde commit|Licentie
|Qualtran|f559b12af459|Apache-2.0
|Caterpillar|4c6f766cd0ff|MIT
|Unqomp|9d7e885af1eb|MIT
|Qrisp|7298cfdb508c|EPL-2.0

## Vervolg met een toetsbaar eindpunt
De eerstvolgende proef behandelt een klein blok van meerdere CCX-poorten gezamenlijk. Registreer vooraf blokgrenzen, invoervoorwaarden, ouderhash en tijdslimiet. Een kandidaat telt alleen mee wanneer de geladen woorden gelijk blijven, de fase voor alle ondersteunde meetuitkomsten herstelt, de lokale breedte maximaal 128 blijft en de totale officiële kosten dalen. Daarna volgen nieuwe invoer voor bevestiging en alle drie officiële verificaties. Er is nog geen nieuwe kandidaat of wedstrijdinzending.
## Aanvullende bronnen
[13   Low, Kliuchnikov en Schaeffer · Trading T gates for dirty qubits](https://arxiv.org/abs/1812.00954)
[14   Berry e.a. · Qubitization leveraging sparsity and low rank](https://arxiv.org/abs/1902.02134)
[15   Qualtran · QROAMClean, vastgelegde broncode](https://github.com/quantumlib/Qualtran/blob/f559b12af459e7e97e6c6c382434431c03b903c9/qualtran/bloqs/data_loading/qroam_clean.py)
[16   Gidney · Halving the cost of quantum addition](https://arxiv.org/abs/1709.06648)
[17   Meuli e.a. · Multiplicative complexity and low T-count oracles](https://arxiv.org/abs/1908.01609)
[18   Caterpillar · Gewogen pebbling](https://github.com/gmeuli/caterpillar/blob/4c6f766cd0ffc62d37ab45edfe80c9f1eae44764/include/caterpillar/synthesis/strategies/pebbling_mapping_strategy.hpp)
[19   Unqomp · Afhankelijkheden bij uncomputation](https://github.com/eth-sri/Unqomp/blob/9d7e885af1ebfdeab7e8059d13149aadeed8a6d6/unqomp/uncomputation.py)
[20   Qrisp · Parallel plannen](https://github.com/eclipse-qrisp/Qrisp/blob/7298cfdb508ccffac3379ad041e6c32d1438426c/src/qrisp/permeability/qc_transformations/qc_parallelization.py)
! Volledige commits, blobhashes en raadpleegdatum staan in sources.json. De bronnen zijn gelezen. Er is geen externe broncode gekopieerd of uitgevoerd. De paper blijft een onderzoekstekst zonder peerreview.

---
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
