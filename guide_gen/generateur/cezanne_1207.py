# Atelier de Cézanne fermé pour restauration, réouverture prévue au printemps 2027 (cezanne-en-provence.com, relevé le 6/12/2026) → provence/aix-en-provence FR+EN.
N=' '
for f,a,b in (('/home/claude/clicandsite-guide/provence/aix-en-provence/index.html',
  'L’atelier des Lauves, où le peintre a travaillé à la fin de sa vie, et la vue sur la Sainte-Victoire.</p>',
  'L’atelier des Lauves, où le peintre a travaillé à la fin de sa vie, et la vue sur la Sainte-Victoire. Attention'+N+': l’atelier est fermé pour restauration, avec une réouverture prévue au printemps 2027 (relevé en décembre 2026){N}; ses tableaux se voient au musée Granet.</p>'.replace('{N}',N)),
 ('/home/claude/clicandsite-guide-en/provence/aix-en-provence/index.html',
  'The Lauves studio, where the painter worked late in life, and the view of Sainte-Victoire.</p>',
  'The Lauves studio, where the painter worked late in life, and the view of Sainte-Victoire. Note: the studio is closed for restoration, with reopening planned for spring 2027 (checked in December 2026); his paintings can be seen at the Musée Granet.</p>')):
    s=open(f).read(); assert s.count(a)==1; s=s.replace(a,b)
    s=s.replace('Une journée suffit pour la vieille ville, les marchés et l’atelier de Cézanne.','Une journée suffit pour la vieille ville, les marchés et le musée Granet (l’atelier de Cézanne est fermé jusqu’au printemps 2027).')
    s=s.replace('One day is enough for the old town, the markets and Cézanne’s studio.','One day is enough for the old town, the markets and the Musée Granet (Cézanne’s studio is closed until spring 2027).')
    open(f,'w').write(s); print('ok',f)
