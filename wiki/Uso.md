# Uso

[↑ nxsut](README.md) | [Metodo](Metodo.md) | [Sviluppo](Sviluppo.md)

## Usare una tavola esistente

Prendi nota della versione della distribuzione, dell’anno scelto e dello scenario. Prima di confrontare due anni verifica quali settori sono stati aggiornati e se le due tavole hanno la stessa classificazione. Conserva l’attribuzione e le condizioni di licenza riportate nella radice del progetto.

## Rigenerare la versione 3.0

1. Usa Python 3.11 o successivo. Installa le dipendenze descritte in `pyproject.toml` e aggiungi al kernel una versione di MARIO con `pool_trade`, `update_supply_mix` e `update_trade_mix`.
2. Prepara i flussi EXIOBASE Hybrid e configura il profilo in `paths.yml`. Verifica `raw`, `export` e `nxbase_api`.
3. Per il servizio ospitato configura il token personale tramite la variabile d’ambiente `NXBASE_API_TOKEN`. Tienilo fuori dai file e dagli output del notebook.
4. Imposta `user` e `year` nella prima cella di configurazione di `gen_v3.ipynb`. Controlla che il profilo corrisponda alla chiave in `paths.yml`.
5. Esegui le celle in ordine. Il risultato dello scenario `entsoe_trades` viene esportato nella sottocartella `v3.0/<anno>` della destinazione scelta.

Se l’accesso fallisce verifica l’ambiente del kernel e l’abilitazione dell’account. Per ricostruire la provenienza conserva l’output informativo sulle fonti, senza credenziali.
