import sys; sys.path.insert(0,'/tmp/reel'); from reel import render
N=' '
S=[
 dict(photo='gaillard',focus=0.42,credit='ADT Touraine – J.-C. Coutand',kicker='AMBOISE · JUSQU’AU 3 JANVIER',title='Noël au\nChâteau Gaillard',sub='Le palais de Charles VIII, au pied du château royal, habillé pour les fêtes.'),
 dict(photo='gaillard-salon',credit='Château Gaillard',kicker=f'OUVERT LE 25 DÉCEMBRE',title='Les salons\ndécorés',sub=f'10{N}h-18{N}h tous les jours, même à Noël et le 1er janvier. Dernière entrée 17{N}h{N}15.',out=1),
 dict(photo='gaillard-chambre',credit='Château Gaillard',kicker='DÉCORS DE NOËL',title='Les chambres\nhistoriques',sub='Guirlandes, velours rouge et casse-noisettes dans les salles Renaissance.'),
 dict(photo='gaillard-cuisine',credit='Château Gaillard',kicker='POUR LES ENFANTS',title='Le goûter\ndes ours',sub='Dans la cuisine historique, et une chasse aux énigmes dans le parc.',out=1),
 dict(photo='gaillard-table',credit='Château Gaillard',kicker=f'ENTRÉE 17{N}€',title='Une idée cadeau',sub=f'L’Écrin des Orangers : 85{N}€ pour deux, visite privée et pause gourmande. Infos : lien en bio.',end=1),
]
render(S,'/tmp/ig/out/15-chateau-gaillard-noel-reel.mp4')
