
# Ticket Classifier (project Work)


## Descrizione 

Questo progetto implementa un sistema di classificazione automatica  di ticket in tre categorie (ticket amministrativo, commerciale, tecnico) e con tre tipi di priorità (media, bassa, alta) grazie all'addestramento di un modello di machine learning.


## Struttura del progetto 

Il progetto consta di sette componenti:
- generatore_ticket.py -> generatore di ticket sintetici
- tickets_train.csv ->  file di dati csv per l'addestramento della macchina con 500 tickets 
- model.py -> definizione dei modelli, addestramento
- main.py -> valutazione del modello e test di prova
- gui.py -> interfaccia utente per inserimento tickets e visualizzazione delle predizioni
- archivio.py -> creazione del database con SQLite
- lettura_tickets.py -> script per leggere il database 
- tickets_organizer.db -> database SQLite già popolato a scopo dimostrativo, che può essere rigenerato tramite lo script archivio.py

## Come usare il progetto

 Il progetto va eseguito in locale. Il database SQLite è incluso a scopo dimostrativo e può essere consultato tramite lettura_tickets.py oppure con un visualizzatore SQLite.
 
1. Generare il dataset:
   python generatore_ticket.py

2. Addestrare il modello:
   python model.py 

3. valutare il modello, precisione, accurateza e tickets di prova
   python main.py

4. usare l'interfaccia:
   python gui.py
5. leggere in formato dataframe il databse costruito: lettura_tickets.

## Requisiti 
 
python 3 

librerie : numpy, scikit-learn e pandas, sqlite3

installare librerie: pip install numpy pandas scikit-learn 

## Per iniziare e classificare un ticket: 

### Uso della GUI (gui.py):
1- Inserire:
- oggetto
- descrizione

2- Premere "Invia" per ottenere:
- categoria
- priorità
- trascrizione del ticket nel database 

3- pervisionare il database così formato andare su lettura_tickets.py

## Note
Il dataset è sintetico e generato automaticamente.
