import sys; sys.path.insert(0,'/tmp/reel'); from reel import render
N=' '
S=[
 dict(photo='cannes',credit='Jannis Lucas / Unsplash',kicker='31 DÉCEMBRE 2026',title='Réveillon sur\nla Côte d’Azur',sub='Les feux d’artifice gratuits pour passer à 2027 au bord de la mer.'),
 dict(photo='saint-tropez',credit='Marian Baciu / Unsplash',kicker=f'19{N}H{N}30',title='Saint-Tropez',sub='Feu d’artifice gratuit sur le port, en début de soirée. Idéal en famille.'),
 dict(photo='la-croisette',credit='Milind Shah / Unsplash',kicker='MINUIT',title='Cannes',sub=f'Show de drones puis 15{N}minutes de feu d’artifice dans la baie. Gratuit.',out=1),
 dict(photo='port-hercule',credit='Pedro Bariak / Unsplash',kicker='MINUIT',title='Monaco',sub='Réveillon gratuit au Village de Noël du port Hercule, feu d’artifice au-dessus du port.'),
 dict(photo='isola-2000',credit='Elena Prokofyeva / Unsplash',kicker=f'18{N}H',title='Isola 2000',sub='Bal, descente aux flambeaux et feu d’artifice sur la neige. Où se placer et comment rentrer : lien en bio.',end=1,out=1),
]
render(S,'/tmp/ig/out/14-reveillon-cote-d-azur-reel.mp4')
