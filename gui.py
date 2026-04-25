import tkinter as tk
from tkinter import ttk, Label
from model import *
from archivio import *

#creo root
crea_db()
root= tk.Tk()
#creo root
root.geometry("700x350")
root.configure(background="blue")
root.columnconfigure(0,weight=1)
root.rowconfigure(0,weight=0)
root.rowconfigure(1,weight=1)


root.resizable(False, False)






#creo frame
frame=ttk.Frame(root, padding=20)

frame.grid(row=1, column=0, padx=40, pady=10,sticky="nsew")
#creo una label per il titolo
titolo=ttk.Label(root, text="Ticket's Dashboard", border=2, relief="groove",padding=8,
         font=("Segoe Ui",14, "bold italic"))
titolo.grid(row=0, column=0, pady=(0, 15))
#creo una Entry per l'oggetto e il suo titolo
tit_oggetto=ttk.Label(frame, text="Oggetto", font=("Segoe Ui", 10, "bold"))
tit_oggetto.grid(row=0, column=0, padx=5,pady=8,sticky="W")
input_oggetto=ttk.Entry(frame, width=45)
input_oggetto.grid(row=0, column=1, padx=5, pady=8,sticky="ew")
tit_descrizione=ttk.Label(frame, text="Descrizione", font=("Segoe Ui", 10, "bold"))
tit_descrizione.grid(row=1, column=0, padx=5, pady=8, sticky="nsew")
input_descrizione=tk.Text(frame, height=6, width=45,wrap="word" )
input_descrizione.grid(row=1, column=1, padx=5, pady=8, sticky="ew")

#creo label per il risultato
risultato = ttk.Label(frame, text="", font=("Segoe Ui", 10, "bold"), width=40)
risultato.grid(row=2, column=1, padx=5, pady=12, sticky="e")

def invia():
    ogg_ticket = input_oggetto.get()
    descr_ticket = input_descrizione.get("1.0", tk.END).strip()
    ticket = ogg_ticket + " " + descr_ticket

    c = predict_category_lr(ticket)
    p = predict_priority_lr(ticket)

    salva_ticket(ogg_ticket, descr_ticket, c, p)
    print("Sto salvando:", ogg_ticket, descr_ticket, c, p)
    risultato.config(text=f"categoria: {c}\npriorità: {p}\nTicket salvato!")


#creo bottone
b = tk.Button(frame, text="invia", command= invia)
b.grid(row=2, column=1, padx=5, pady=12,sticky="e")
root.mainloop()