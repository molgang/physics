# Controle van hergebruik in VQCC-06

De 15 laders zijn voorwaarts op alle 1.219 geldige adressen gevolgd. De lezer
evalueert 2.048 adressen, maar certificeert geen gedrag op de 829 opvuladressen.
De vijf woordregisters worden tussen laders doorgegeven. Elke HMR-uitkomst
krijgt een eigen symbolische fasecoëfficiënt.

Uitkomst: 3.224 CCX per doorgang, 1.543 HMR, nul rechtstreekse vervangingen
van een CCX-product door een affine combinatie van andere beschikbare draden
op dat moment. Dit sluit geen hersynthese van meerdere poorten uit.

De ongewijzigde officiële routine voor woordteruglezing is op node2 gedraaid:
78.016 shots, de hele keten voorwaarts en achterwaarts, PASS. Alle vijftien
woordhashes komen overeen met de onafhankelijke lezer; de telling voor beide
doorgangen samen is 6.448. De chemische residuen zijn in die kruiscontrole niet
opnieuw berekend. De paper onderscheidt dit van de eerdere volledige controle.

De optionele NPZ-tabel `angle_words` wijkt op 1.246 waarden af. De officiële
verifier negeert deze metadata. Gebruik voor nieuwe compilatie de werkelijk
geladen woorden. Het oorspronkelijke protocol en de scopewijzigingen zijn
behouden in PROTOCOL.md en PROTOCOL_DEVIATION.md.

Kleine controles zonder circuitdata:

```
python3 -m unittest discover -s analysis/circuit_reuse_20261218 -p 'test_*.py' -v
python3 analysis/circuit_reuse_20261218/qroam_screen.py
```

De volledige analyse vraagt een rechtmatig verkregen ouderarchief en de
bijbehorende inventaris. Gebruik `audit.py --help` voor expliciete bestandspaden.
De bron- en meetbestanden bevatten hashes; de archieven worden niet verspreid.
