#procedurale
print("\n\nMail numero 1: \n")
def invia_mail(to, subject, body):
    return f"To: {to}\nSubject: {subject} \n\n ----------------- \n\n {body}\n\n"

print(invia_mail("Fabio","Urgente!","Leggi la mail!"))


# currying
print("\n\nMail numero 2: \n")
def email_currying(to):
    return lambda subject: lambda body: f"To: {to}\nSubject: {subject} \n\n ----------------- \n\n {body}\n\n"

print(email_currying("utente@azienda.it")("Ciao!")("Corpo del messaggio"))

# partial
from functools import partial # import necessario
print("\n\nMail numero 3: \n")
email_inviata = partial(invia_mail,"utente@prova.it","Registrazione")
print(email_inviata("Grazie per esserti registrato!"))