"""Session 2 drafts: discussed in chat, not yet in the campaign doc."""
NOTE = '<p><em>Draft, not final. High difficulty for three level 12 PCs is about 14,100 XP.</em></p>'
def page(i, title, body): return f'<h3 id="{i}">{title}</h3>{NOTE}{body}'

def enemies(t): return f'<p><strong>Enemies:</strong> {t}</p>'
MAINS = ''.join([
 page('s2-checkpoint','Security checkpoint (8,200 XP)', enemies('3 Revenants and 4 Wights. Cut from 4 Revenants, because four regenerating bodies would be a slog. Metal detector arch at the posts.')
  + '<ul><li><strong>Reskin:</strong> the Wights’ bows are pistols.</li><li><strong>Breaching charge</strong> (homebrew): once per fight, 10-ft radius, DC 15 Dexterity save, 6d6.</li></ul>'),
 page('s2-command-centre','Command centre (10,000 XP)', enemies('a captain (Death Knight Aspirant) and 4 Wights. Shutters drop on initiative count 20.')),
 page('s2-gravesend-office','Gravesend’s office (15,800 XP)', enemies('Gravesend (Mummy Lord) and 4 Mummies. Above High, which suits a Seal boss. Fire and paper burn.')),
])

FILLERS = ''.join([
 page('s2-hr-exit','HR exit interviews (session 2, 5,200 XP)', enemies('Kell (use the Wraith block), 2 Banshees and 6 Specters.')),
 page('s2-trading-floor','Trading floor (session 2, 11,500 XP)', enemies('the Eye (Death Tyrant). <strong>This is not a filler.</strong> It is close to a boss, so run it only if they are fresh and fast. Pillars block its rays.')),
 page('s2-snipers','Atrium snipers (session 2, 3,600 XP)', enemies('2 Revenants with muskets on a gantry 20 ft up. Use their Slam numbers, range 40/120. Two catwalks cross the open drop.')),
 page('s2-stairwell','Stairwell (session 2, 1,200 XP)', enemies('6 Specters. Each flight collapses after use: DC 15 Dexterity save or fall 20 ft.')),
])
