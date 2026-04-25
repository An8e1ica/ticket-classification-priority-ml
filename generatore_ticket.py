import random
import pandas as pd
import csv
from itertools import islice


random.seed(42)

#il ticket avrà un titolo , la descrizione del problama più altri elementi per differenziare. Creo tre dizionari da comporre casualmente
#la priorità va da 0 a 3 e la label può essere "t" per tecnico, "am" per amministrativo e "com" per commerciale
title = {
    1: ["problemi", 2, "t"],
    2: ["salve", 1, "com"],
    3: ["problema non ancora risolto", 2, "t"],
    4: ["fattura",1, "am"],
    5:["qualcosa non funziona",2,"t"],
    6:["Egregio direttore ",1,"com"],
    7:["Buongiorno, sarei interessato alla vostra proposta",1, "com"],
    8:["Buongiorno, devo segnalare alcune problematiche", 2, "t"],
    9:["Errore 500 durante il salvataggio fattura", 2, "t"],
    10:["Account bloccato ", 3, "t"],
    11:["omissione dati", 2, "am"],
    12:["ritardo pagamento", 2, "am"],
    13:["necessito copia fattura", 3, "am"],
    14:["manca la firma", 1, "am"],
    15:["richiesta di documentazione via mail", 1, "am"],
    16: ["voorei aggiornare l'abbonamento", 1, "com"],
    17:["scadenza", 3, "com"],
    18:["pagamento",2, "am"],
    19: ["buonasera", 1, "com"],
    20:["urgente", 3, "t"],
    21:["richiesta informazioni", 1, "com"]
       }

problem = {
    1: ["il server non va", 3, "t"],
    2: ["ho bisogno della fattura", 2, "am"],
    3: ["mi interessa la proposta sul sito", 1, "com"],
    4:["non so cosa sia successo ma si è bloccato tutto",3,"t"],
    5:["scansione troppo lenta",1, "t"],
    6:["mi dice:servizio disattivato automaticamente", 2, "t"],
    7:["mi da: licenza non riconosciuta", 2, "t"],
    8:["blocca programmi legittimi", 3, "t"],
    9:["non riesco a navigare", 2, "t"],
    10:["il sistema segnala un attacco", 3, "t"],
    11:["IVA sbagliata", 2, "am"],
    12:["la fattura non è corretta", 1, "am"],
    13:["l'importo non corrisponde, errore, è da rivedere", 1, "am"],
    14:["ho ricevuto due fatture uguali, è un problema serio", 3, "am"],
    15:["non trovo la fattura del mese scorso,è possibile richiedere una copia?",1, "am"],
    16:["i dati di fatturazione sono errati, richiedo copia dei dati", 1, "am"],
    17:["pagamento temporaneamente rifiutato", 1, "am"],
    18:["pagamento registrato ma servizio non attivo", 2, "am"],
    19:["metodo di pagamento non funziona", 2, "t"],
    20:["rinnovo abbonamento non effettuato", 1, "am"],
    21: ["vorrei un preventivo per il vostro antivirus", 1, "com"],
    22: ["mi interessano i vostri prodotti per la sicurezza", 1, "com"],
    23: ["vorrei sapere se ci sono sconti sul rinnovo", 1, "com"],
    24: ["potrei avere informazioni sui vostri abbonamenti?", 1, "com"],
    25: ["mi interessa passare al piano aziendale", 2, "com"],
    26: ["vorrei aggiungere più dispositivi al mio abbonamento", 1, "com"],
    27: ["potete farmi un'offerta per più licenze?", 1, "com"],
    28: ["avrei bisogno di un preventivo per la mia azienda entro oggi", 3, "com"],
    29: ["mi interesserebbe una consulenza sulla sicurezza informatica, perchè abbiamo avuto diversi problemi questo mese", 2, "com"],
    30: ["vorrei attivare la versione di prova del vostro software", 1, "com"],
    31:["mi interessa la proposta mandata via e-mail", 2, "com"],
    32: ["vorrei un preventivo per i vostri servizi", 1, "com"],
    33: ["cade continuamente la connessione", 2, "t"],
    34: ["è tutto rallentato, così non riesco a lavorare", 3, "t"],
    35: ["succede qualcosa di strano, potete mandare un tecnico? Preferirei parlarne a voce", 3, "t"],
    36:["fate anche servizi di consulenza? saremmo interessati", 1, "com"]
}
extras = {
    1: ["ne ho bisogno entro oggi", 3, "am"],
    2: ["mi servirebbe il prima possibile", 2, "com"],
    3: ["è abbastanza urgente", 2, "t"],
    4: ["da ieri non funziona", 2, "t"],
    5: ["da qualche giorno succede questo problema", 1, "t"],
    6: ["non è la prima volta che succede", 2, "t"],
    7: ["potete verificare quando possibile?", 1, "am"],
    8: ["non è urgente ma vorrei risolvere", 1, "am"],
    9: ["grazie e scusate per il disturbo", 1, "am"],
    10: ["non capisco cosa sia successo", 2, "com"],
    11: ["distinti saluti", 1, "com"],
    12: ["ne potete parlare con l'ufficio tecnico informatico? Buonasera", 1, "t"],
    13: ["per favore, fate presto", 3, "t"],
    14: ["scrivete, per favore, direttamente all'ufficio amministrtivo contabile", 2, "am"],
    15: ["Saluti", 1, "t"],
    16:["il problema è serio, sono bloccati tutti i pagamenti e ho delle scadenze, fate presto", 3, "am"],
    17:["dovrei concludere entro oggi il contratto, ho bisogno di parlare subito ocn un referente", 3, "com"],
    18:["Attendo vostra risposta, spero che il mio messaggio sia abbastanza esaustivo", 2, "t"]
}
dict_ticket = {}

n = 600
for i in range (1,n+1):
    tit = random.randint(1, 21)
    prob = random.randint(1, 36)
    exs=random.randint(1,18)
# creo il corpo del ticket e la priority come media
    biglietto = title[tit][0] + ", " + problem[prob][0]+" e "+ extras[exs][0]

    frase=biglietto.lower()
    priority = (title[tit][1] + problem[prob][1]+extras[exs][1])/3
#la label sarà innanzitutto determinata per maggioranza, in caso di eguaglianza prevarrà quella del corpo del ticket, più preciso
    label1 = title[tit][2]
    label2 = problem[prob][2]
    label3=extras[exs][2]


    t = 0
    am = 0
    com = 0

    for lab in [label1, label2, label3]:
            if lab == "t":
                t += 1
            elif lab == "am":
                am += 1
            elif lab == "com":
                com += 1

            if t > am and t > com:
                label = "t"
            elif am > t and am > com:
                label = "am"
            elif com > t and com > am:
                label = "com"
            else:
                label = problem[prob][2]
 #creo dizionario ed elimino ticket uguali
    dict_ticket[i] = [frase, priority, label]
    valori_unici_ticket={}
    for key, value in dict_ticket.items():
        if value not in valori_unici_ticket.values():
            valori_unici_ticket[key] = value
print(len(valori_unici_ticket))
n=5

# Prende solo i primi 3 elementi per verificarne la qualità
primi_n = islice(valori_unici_ticket.items(), n)

for chiave, valore in primi_n:
    print(f"{chiave}: {valore}")
#creo dataframe
df = pd.DataFrame.from_dict(
    valori_unici_ticket,
    orient="index",
    columns=["text", "priority", "label"]
)

df.to_csv("tickets_train.csv", index=False, encoding="utf-8")
print (df.head())