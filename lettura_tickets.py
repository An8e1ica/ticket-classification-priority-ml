from archivio import *

def leggi_tutti_ticket():
  conn = sqlite3.connect(DB_PATH)
  df = pd.read_sql_query("SELECT * FROM tickets", conn)
  conn.close()
  return df
conn = sqlite3.connect(DB_PATH)

scelta = input("visionare i ticket salvati?? (s/n): \n")
if scelta.lower() == "s":
   df_tickets=leggi_tutti_ticket()
   print(df_tickets.to_string(index=False))
conn.close()