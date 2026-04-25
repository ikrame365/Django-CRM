import mysql.connector

database=mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='123'
)

# préparation de du curceur objet

cursorObject=database.cursor()

#Creation de notre base de donnée

cursorObject.execute("CREATE DATABASE db_crm")

print("Toutes est bien!")
