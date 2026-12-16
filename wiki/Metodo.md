# Metodo

[↑ nxsut](README.md) | [Uso](Uso.md) | [Sviluppo](Sviluppo.md)

## Da produzione a disponibilità elettrica

EMBER fornisce quantità di produzione per tecnologia. Il client interroga il parametro `Total output` e dispone i valori per Paese, anno e variabile. Il notebook aggiorna il mix di produzione alla risoluzione disponibile.

Il modello introduce un’attività di fornitura e una voce di fabbisogno elettrico per regione. Gli utilizzatori acquistano un unico bene elettrico. La matrice di offerta descrive come le origini contribuiscono alla fornitura del territorio.

## Leggere la matrice degli scambi

Il parametro `Import mix` dà una matrice con origini sulle righe e destinazioni sulle colonne. Per seguire gli acquisti di un territorio leggi la sua colonna. Il notebook aggiorna gli scambi con le quote disponibili e ridimensiona i flussi per mantenere i totali di destinazione.

Se la colonna manca o ha somma non positiva, il notebook assegna tutto alla destinazione stessa. Annota questi casi separatamente. Una quota domestica del 100% può dipendere dalla copertura dei dati.

## Acciaio e idrogeno

Le ricette delle 22 tecnologie vengono lette da nxbase. Il modello Excel definisce come inserirle nella tavola di partenza. Un secondo passaggio rialloca le emissioni dei gas di forno. Per interpretare le differenze nell’impronta dell’elettricità o dell’acciaio, controlla entrambi i passaggi.
