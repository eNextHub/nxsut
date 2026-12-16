# Sviluppo

[↑ nxsut](README.md) | [Uso](Uso.md) | [Metodo](Metodo.md)

## Sequenza del generatore

| Passaggio | Verifica |
| --- | --- |
| Importazione dei flussi | La tavola è di tipo SUT. I settori elettrici vengono aggregati con `support/aggregate_ee.xlsx`. |
| Nuove tecnologie | La ricetta nxbase e il modello `support/add_sectors/Master_steel_h2.xlsx` producono `_steel_master.xlsx`. |
| Gas di forno | Il secondo inserimento usa `support/add_sectors/blastfurnacegas.xlsx`. |
| Produzione | Controlla anno, regioni e mappa delle variabili EMBER prima di aggiornare le quote. |
| Scambi | Distingui `baseline` dallo scenario `entsoe_trades`. Controlla la fonte ENTSO-E selezionata per l’anno. |
| Esportazione | Verifica cartella di destinazione, scenario e completezza dei file prodotti. |

## Dove intervenire

`support/nxbase_client.py` traduce le risposte di nxbase nei formati attesi da MARIO. `support/nxbase_http.py` gestisce le richieste. I test associati si trovano in `tests/test_nxbase_client.py` e `tests/test_nxbase_http.py`.

Per confrontare una modifica con l’esecuzione precedente mantieni fissi anno e input. Controlla la somma delle quote per destinazione, le regioni prive di dati e i totali di offerta prima e dopo l’aggiornamento.
