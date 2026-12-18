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
