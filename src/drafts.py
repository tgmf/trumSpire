"""Session 2 drafts: discussed in chat, not yet in the campaign doc."""
def li(*a): return '<ul>' + ''.join(f'<li>{x}</li>' for x in a) + '</ul>'
NOTE = '<p><em>Draft, not final. High difficulty for three level 12 PCs is about 14,100 XP.</em></p>'
def page(i, title, body): return f'<h3 id="{i}">{title}</h3>{NOTE}{body}'

MAINS = ''.join([
 page('s2-checkpoint','Security checkpoint (8,200 XP)',
  '<p><strong>Enemies:</strong> 3 Revenants and 4 Wights. Cut from 4 Revenants, because four regenerating bodies would be a slog. Metal detector arch at the posts.</p>' + li(
  '<strong>Revenant</strong> (1,800 XP): AC 13, HP 127; regains 10 HP a turn unless hit by fire or radiant damage. Two Slams at +7, 11 necrotic each, plus a DC 15 Wisdom glare that frightens.',
  '<strong>Wight</strong> (700 XP): AC 14, HP 82, two attacks at +4. Reskin its bow as a pistol.',
  '<strong>Breaching charge</strong> (homebrew): once per fight, 10-ft radius, DC 15 Dexterity save, 6d6.')),
 page('s2-command-centre','Command centre (10,000 XP)',
  '<p><strong>Enemies:</strong> a captain (Death Knight Aspirant) and 4 Wights. Shutters drop on initiative count 20.</p>' + li(
  '<strong>Captain: Death Knight Aspirant</strong> (7,200 XP): AC 20, HP 178, advantage on saves against magic. Three attacks at +9: 14 slashing + 10 necrotic.',
  '<strong>Hellfire Orb</strong> (recharge 5–6): DC 15 Dexterity, 20-ft radius, 21 fire + 21 necrotic.',
  '<strong>Parry:</strong> +4 AC against a melee hit.',
  '<strong>Command:</strong> his wights attack and save with advantage within 60 ft.')),
 page('s2-gravesend-office','Gravesend’s office (15,800 XP)',
  '<p><strong>Enemies:</strong> Gravesend (Mummy Lord) and 4 Mummies. Above High, which suits a Seal boss. Fire and paper burn.</p>' + li(
  '<strong>Gravesend: Mummy Lord</strong> (13,000 XP): AC 17, HP 187, vulnerable to fire; 3 Legendary Resistances.',
  '<strong>Fist:</strong> +9, 15 bludgeoning + 10 necrotic, and a curse that stops healing.',
  '<strong>Glare:</strong> DC 17 Wisdom, 25 psychic and Paralyzed.',
  '<strong>Once a day each:</strong> Harm and Insect Plague.',
  '<strong>Reaction:</strong> +2 AC and teleport 60 ft.',
  '<strong>3 legendary actions:</strong> Command, Glare or an attack.',
  '<strong>Mummy</strong> (700 XP): AC 11, HP 58, two fists at +5 (8 + 10 necrotic), DC 11 glare.')),
])

FILLERS = ''.join([
 page('s2-hr-exit','HR exit interviews (session 2, 5,200 XP)',
  '<p><strong>Enemies:</strong> Kell (Wraith), 2 Banshees and 6 Specters.</p>' + li(
  '<strong>Kell, a Wraith:</strong> AC 13, HP 67, fly 60; +6, 21 necrotic, lowers max HP.',
  '<strong>Banshee:</strong> AC 12, HP 54; two touches at +5 for 7; once a day a DC 13 wail that drops anyone at 25 HP or fewer.',
  '<strong>Specter:</strong> AC 12, HP 22; Life Drain +4, 7 damage.')),
 page('s2-trading-floor','Trading floor (session 2, 11,500 XP)',
  '<p><strong>Enemy:</strong> the Eye (Death Tyrant). <strong>This is not a filler.</strong> It is close to a boss, so run it only if they are fresh and fast. Pillars block its rays.</p>' + li(
  '<strong>Death Tyrant:</strong> AC 19, HP 195; three random rays a turn, DC 17, with a Death ray for 55 necrotic.',
  '<strong>Cone:</strong> 150 ft, blocks healing. 3 legendary actions.')),
 page('s2-snipers','Atrium snipers (session 2, 3,600 XP)',
  '<p><strong>Enemies:</strong> 2 Revenants with muskets on a gantry 20 ft up. Use their Slam numbers, range 40/120. Stat block under <a href="#s2-checkpoint">Security checkpoint</a>. Two catwalks cross the open drop.</p>'),
 page('s2-stairwell','Stairwell (session 2, 1,200 XP)',
  '<p><strong>Enemies:</strong> 6 Specters (AC 12, HP 22; Life Drain +4, 7 damage). Each flight collapses after use: DC 15 Dexterity save or fall 20 ft.</p>'),
])
