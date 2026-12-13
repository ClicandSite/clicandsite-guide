# Enrichissement Ajaccio / Bastia : accès depuis l'aéroport (13/12/2026 13 h 47)
import sys; sys.path.insert(0,'/tmp/g'); import retitle as R
FR='/home/claude/clicandsite-guide'; EN='/home/claude/clicandsite-guide-en'
def rep(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
# Ajaccio
rep(f'{FR}/corse/ajaccio/index.html','<p>L’aéroport d’Ajaccio est à quelques kilomètres du centre, relié par bus.</p>',
 '<p>L’aéroport Napoléon-Bonaparte est à quelques kilomètres du centre. La ligne de bus 11 du réseau Muvitarra le relie à la place Charles-de-Gaulle (14 arrêts), avec un bus toutes les 15 minutes environ. Depuis janvier 2026, les non-résidents paient un titre « Aéroport » : 8 € l’aller simple, 15 € l’aller-retour, à acheter de préférence sur l’application ou par SMS. Comptez 20 à 30 minutes selon la circulation. <span class="maj">Relevé en décembre 2026 (Corse Net Infos, janvier 2026 ; corsicabus.org) ; vérifiez les premiers et derniers bus avant votre vol.</span></p>')
R.add_faq(FR,'corse/ajaccio','Comment aller de l’aéroport d’Ajaccio au centre-ville ?',
 'Avec la ligne de bus 11 (Muvitarra) jusqu’à la place Charles-de-Gaulle : un bus toutes les 15 minutes environ, 20 à 30 minutes de trajet. Pour les non-résidents, le titre « Aéroport » coûte 8 € l’aller simple et 15 € l’aller-retour (tarif en vigueur depuis janvier 2026).','fr')
rep(f'{EN}/corsica/ajaccio/index.html','<p>Ajaccio airport is a few kilometres from the centre, linked by bus.</p>',
 '<p>Napoléon-Bonaparte airport is a few kilometres from the centre. Muvitarra bus line 11 links it to place Charles-de-Gaulle (14 stops), with a bus roughly every 15 minutes. Since January 2026, non-residents need an “Airport” ticket: €8 one way, €15 return, best bought on the app or by text message. Allow 20 to 30 minutes depending on traffic. <span class="maj">Checked in December 2026 (Corse Net Infos, January 2026; corsicabus.org); check first and last buses before your flight.</span></p>')
R.add_faq(EN,'corsica/ajaccio','How do you get from Ajaccio airport to the city centre?',
 'Take bus line 11 (Muvitarra) to place Charles-de-Gaulle: a bus roughly every 15 minutes, 20 to 30 minutes’ ride. For non-residents the “Airport” ticket costs €8 one way and €15 return (fare in force since January 2026).','en')
# Bastia
rep(f'{FR}/corse/bastia/index.html','<p>L’aéroport de Bastia-Poretta est à une vingtaine de kilomètres au sud.</p>',
 '<p>L’aéroport de Bastia-Poretta est à une vingtaine de kilomètres au sud. Une navette le relie à la gare de Bastia, en centre-ville, en 25 minutes environ ; l’aéroport indique un tarif de 10 € (indicatif). Horaires : STIB, 04 95 31 06 65. <span class="maj">Relevé en décembre 2026 sur le site de l’aéroport de Bastia.</span></p>')
R.add_faq(FR,'corse/bastia','Comment aller de l’aéroport de Bastia au centre-ville ?',
 'En navette, de l’aérogare à la gare de Bastia : environ 25 minutes, tarif indicatif de 10 € selon l’aéroport. Les horaires sont donnés par la STIB (04 95 31 06 65).','fr')
rep(f'{EN}/corsica/bastia/index.html','<p>Bastia-Poretta airport is about twenty kilometres south.</p>',
 '<p>Bastia-Poretta airport is about twenty kilometres south. A shuttle bus links it to Bastia railway station, in the town centre, in about 25 minutes; the airport gives an indicative fare of €10. Timetables: STIB, +33 4 95 31 06 65. <span class="maj">Checked in December 2026 on the Bastia airport website.</span></p>')
R.add_faq(EN,'corsica/bastia','How do you get from Bastia airport to the town centre?',
 'By shuttle bus from the terminal to Bastia railway station: about 25 minutes, indicative fare €10 according to the airport. Timetables are available from STIB (+33 4 95 31 06 65).','en')
print('ok')
