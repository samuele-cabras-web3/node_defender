# Node Defender

## Idea del gioco
Controlli una navicella che si muove liberamente sullo schermo (destra, sinistra, su e giù, anche su tutto il perimetro/schermo) per difendere la base o il nodo centrale da ondate di navicelle e minacce nemiche sparando.

## Tipi di nemici
Esistono 3 tipi principali di nemici con caratteristiche distinte:
- **Veloce:** si muove più rapidamente ed è più difficile da colpire.
- **Corazzato:** ha più punti vita e richiede più colpi per essere abbattuto.
- **Pesante:** infligge più danno quando colpisce o raggiunge la base/il giocatore.

## Power-up e ricompense
- Distruggendo i nemici possono comparire o cadere ricompense/power-up raccoglibili passandoci sopra con la navicella.
- Ogni power-up dura un tot di secondi e trasferisce alla navicella l'abilità o il tratto del nemico sconfitto (es. maggiore velocità, resistenza/vita extra o colpi potenziati).
- Barra o indicatore visivo del timer per vedere quanto tempo resta attivo il power-up.

## Gameplay, punteggio e Game Over
- Punteggio in tempo reale durante la partita, punteggio finale e record personale salvato su file (High Score).
- Sistema di combo (moltiplicatore punti per abbattimenti consecutivi o rapidi).
- Ondate (Wave) progressive con eventuale mini-boss / "Nodo Madre" ogni tot ondate.
- Vite o integrità del nodo/base: quando si azzerano scatta il **Game Over** con riepilogo del punteggio finale e riavvio rapido senza chiudere la finestra.
- Pausa rapida (es. tasto `P`) e piccoli effetti di feedback visivo ("game feel", come lampo quando un nemico viene colpito, vibrazione leggera o scia visiva).

## Suoni, interfaccia e lingue
- Effetti sonori essenziali (sparo, colpo/esplosione nemico, raccolta power-up, Game Over).
- Schermata iniziale, schermata di Game Over e supporto multilingua (**Italiano** e **Inglese**).

## Fasi di sviluppo
- [ ] **Step 0 (Oggi):** Finestra 800x600 a 60 FPS, uscita pulita (`QUIT` / `ESC`) e movimento fluido della navicella.
- [ ] **Step 1:** Sparo con cooldown, primo tipo di nemico e collisioni.
- [ ] **Step 2:** Punteggio, vite/integrità, schermata di Game Over e riavvio rapido.
- [ ] **Step 3:** I 3 tipi di nemici (veloce, corazzato, pesante) e power-up temporanei che trasferiscono l'abilità del nemico sconfitto.
- [ ] **Step 4:** Timer power-up, combo, ondate/boss, record salvato su file, pausa e feedback visivi.
- [ ] **Step 5:** Effetti sonori, supporto multilingua (IT / EN), pulizia stile/tipi e commit su Git.

## Idee extra / Da aggiungere
- (Aggiungi qui qualsiasi altra idea ti venga in mente strada facendo!)
