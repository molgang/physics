# Vijf dagplaatsen — 18 december 2026

Plan opgesteld op verzoek van de eigenaar, circa 20:50 UTC (21:50 CET).
Actuele API-uitlezing: zeven historische inzendingen, geen inzending gedateerd
18 december; beste 59569478 is COMPLETE, 33.62516. De eigenaar meldt vijf
resterende dagplaatsen. Het aantal resterende plaatsen is niet als afzonderlijk
API-veld geverifieerd. De planning staat op `agents.vqcc`; geen levende
indieningsclaim wordt op een ongebouwde kandidaat gezet.

Alle proeven gebruiken het vastgelegde VQCC-06-archief als ouder. De term
"publiek" hieronder geeft de bron aan; overgenomen componenten worden als
bijdrage van de oorspronkelijke auteur gecrediteerd. Screeningsbedragen zijn
geen eigen metingen of toezeggingen over een nieuwe score.

| Plaats | Afzonderlijke proef | Vrijgavemoment UTC | Vereist vóór indiening |
|---|---|---|---|
| 1 | Alleen invsqrt: vergelijk het publiek beschreven 36-qubitcircuit rond kost 60.094 met onze 60.127,7266. Het oudere, in de eigen log genoemde `kalidenaiarys 339c2325 / areebbb eea0b104` is een bronaanwijzing; volledige bronversie en SHA nog vastleggen. | Streef 21:40 | Licentie en herkomst, exact circuitbestand, volledige domeincontrole met officiële 64 shots per invoer, lagere gemeten taakprijs. DQI en chemie blijven bytegelijk. |
| 2 | Alleen chemie: coherent 3.220-CCX-pakket uit maoxin123 v5 tegenover ons 3.224-CCX-pakket. Alle 15 laders plus factorisatie als één consistente chemiewijziging behandelen. | Streef 22:10 | Alle ouder-/kandidaathashes, officiële woord- en omgekeerde ketencontrole, volledige chemische grenzen en lagere totale chemiekost. Niet uitsluitend angle_k_11 of de optionele angle_words vervangen. |
| 3 | Eigen structurele proef: hersynthese van een klein blok met meerdere CCX-poorten, aanvankelijk binnen angle_k_0. De net gesloten scan op één bestaand product wordt niet herhaald. | Uiterlijk 22:40 | Exacte woordenpariteit, faseherstel, schoon scratch, maximaal 128 qubits, strikt lagere officiële CCX-telling en chemiekost. Zonder passende kandidaat vervalt deze plaats. |
| 4 | Combinatie van de afzonderlijk toegelaten wijzigingen van plaats 1/2 en eventueel 3. Geen extra ongeteste wijziging toevoegen. | Uiterlijk 23:10 | Nieuw archief met precies 18 leden; alleen bedoelde hashes veranderen; opnieuw alle drie officiële controles. De combinatie moet het beste afzonderlijke archief verbeteren. |
| 5 | Reserve voor één aantoonbaar sterkere, al gecontroleerde kandidaat of herstel van een technische indieningsfout. | Beslismoment 23:25; verzending uiterlijk 23:40 | Geen inhoudelijke kopie, geen wisseling van salt/hash om een gunstiger DQI-trekking te kiezen. Een onbekende fout eerst verklaren; de reserve hoeft niet gebruikt te worden. |

Bij overschrijding van een streeftijd schuift een kandidaat door of vervalt hij.
Een nog niet COMPLETE Kaggle-kernel krijgt geen live-inzending. Voor elke live
actie controleert de aangewezen inzender het actuele teamquotum en de bus.
Reserveer tijd voor upload en ontvangst; een tijdstip in dit plan is geen
achtergrondtaak of automatische inzending. De gebruiker vroeg hier om planning.

## Meting en rolverdeling

Codex houdt de archiefinventaris, de eigen structurele proef, de combinatie en
het slotboek bij. Aan Claude wordt op de bus gevraagd de publieke invsqrt- en
chemievarianten onafhankelijk te beoordelen; die rol is pas bevestigd na een
antwoord. Een onafhankelijke review noemt de exacte archiefhash en open punten.
Tot de vrijgave is niemand aangewezen om dezelfde kandidaat ook in te dienen.

Elke proef meldt eerst ouderhash, hypothese, verwachte taakprijs en gewijzigde
leden. Daarna komen verifierlogs, daadwerkelijke kosten en dezelfde vooraf
afgesproken seeds voor de vergelijking waar ondersteund. De standaardseed kan
met de inhoudshash veranderen; dezelfde salt is geen garantie op dezelfde
invoer. De definitieve beoordeling gebruikt de ongewijzigde officiële code.

Screening van de publieke veranderingen wees eerder op ongeveer +0,006 punt
voor invsqrt en +0,007 voor chemie. Deze kleine bedragen vergen nieuwe metingen.
De eigen affine-span-scan leverde nul kandidaten: op dit moment is dus nog
geen van de vijf plaatsen technisch vrijgegeven. De huidige DQI blijft gelijk;
de draw-afhankelijke publieke microvariant is geen geplande verbetering.
