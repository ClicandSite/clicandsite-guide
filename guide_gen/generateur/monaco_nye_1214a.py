# Réveillon Monaco 31/12/2026 : programme officiel (mairie.mc, « Visite et ouverture du Village de Noël 2026 – La Forêt enchantée », relevé le 14/12/2026) :
# soirée DJ sur deux scènes 21 h-2 h, feu d'artifice dès minuit, port Hercule. Village de Noël 4/12/2026-3/01/2027, dim.-jeu. 11 h-22 h 30, ven.-sam. 11 h-23 h.
import re
N=' '
def rep(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        pat=re.escape(a).replace('\\ ','[ \u00a0]')
        s,n=re.subn(pat,lambda m:b,s); assert n>=1,(f,a[:60])
    open(f,'w').write(s)
FR='/home/claude/clicandsite-guide/idees/reveillon-cote-d-azur/index.html'
EN='/home/claude/clicandsite-guide-en/ideas/new-years-eve-french-riviera/index.html'
rep(FR,[('En 2025, deux scènes avec DJ animaient la soirée de 21 h à 2 h ; le programme 2026 sera publié par la mairie de Monaco.',
 f'Pour le 31{N}décembre 2026, la mairie de Monaco annonce une grande soirée avec DJ sur deux scènes, de 21{N}h à 2{N}h du matin, et le feu d’artifice dès minuit.'),
 ('Sur le port Hercule, où le Village de Noël organise un réveillon gratuit qui se termine par le traditionnel feu d’artifice à minuit.',
  'Sur le port Hercule, autour du Village de Noël : le 31 décembre 2026, soirée avec DJ sur deux scènes de 21 h à 2 h, et feu d’artifice dès minuit (programme de la mairie de Monaco).'),
 ('de Monte-Carlo SBM et de la Côte d’Azur ; les horaires',f'de Monte-Carlo SBM et de la Côte d’Azur, et le 14{N}décembre 2026 sur le site de la mairie de Monaco{N}; les horaires')])
rep(EN,[('In 2025, two DJ stages ran from 9 pm to 2 am; the 2026 programme will be published by Monaco town hall.',
 'For 31 December 2026, Monaco town hall announces a big party with DJs on two stages from 9 pm to 2 am, and the fireworks from midnight.'),
 ('On Port Hercule, where the Christmas Village holds a free New Year’s Eve party ending with the traditional fireworks at midnight.',
  'On Port Hercule, around the Christmas Village: on 31 December 2026, a party with DJs on two stages from 9 pm to 2 am, and fireworks from midnight (Monaco town hall programme).'),
 ('Monte-Carlo SBM and Côte d’Azur France; times','Monte-Carlo SBM and Côte d’Azur France, and on 14 December 2026 on the Monaco town hall website; times')])
print('ok')
