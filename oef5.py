dagen= int(input('geef het aantal dagen:'))
uuren= int(input('geef het aantal uuren: '))
minuuten= int(input('geef het aantal minuuten: '))
seconden= int(input('geef het aantal seconden: '))

dagsec = dagen * 86400
uursec = uuren * 3600
minuutsec = minuuten * 60

totaal_seconden = dagsec + uursec + minuutsec + seconden

print(totaal_seconden)
