totaal= int(input('geef het aantal seconden: '))

seconden = totaal%60
minuten=(round(totaal/60))
totaal=(minuten-totaal/60)
uuren =(round(totaal/3600))
totaal = uuren-totaal/3600
dagen =(round(totaal/86400))
# minuten=minuten%60

print(seconden)
print(minuten)
print(uuren)
print(dagen)