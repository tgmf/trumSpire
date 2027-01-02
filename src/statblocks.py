"""Stat blocks for the encounter pages.

SRD creatures are converted from srd-monsters.md (CC BY 4.0). The rest are short
run sheets in our own words; each links to a reference page.
"""
import re, pathlib
HERE = pathlib.Path(__file__).parent

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def inline(t):
    t = re.sub(r'\*\*_(.+?)_\*\*', r'<strong><em>\1</em></strong>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])_(.+?)_(?![\w])', r'<em>\1</em>', t)
    return t.replace('<br>', '').strip()

def srd_block(lines):
    head, out, table = {}, [], None
    for line in lines:
        s = line.strip()
        if s.startswith('<table'): table = []; continue
        if table is not None:
            if s.startswith('</table'):
                cells = [c for c in table if c != '']
                rows = [cells[i:i+4] for i in range(cells.index('STR'), len(cells), 4)]
                out.append('<p class="ab">' + ' · '.join(f'<strong>{a}</strong> {b} ({c}, save {d})' for a, b, c, d in rows) + '</p>')
                table = None
            else:
                m = re.match(r'<t[dh]>(.*?)</t[dh]>', s)
                if m: table.append(re.sub(r'<.*?>', '', m[1]))
            continue
        if not s or s == '<hr>': continue
        if s.startswith('#### '): out.append(f'<h5>{s[5:]}</h5>'); continue
        for k, pat in (('ac', r'\*\*AC\*\* (\d+)'), ('hp', r'\*\*HP\*\* (\d+)'), ('xp', r'\(XP (\d[\d]*(?:,\d{3})*)')):
            m = re.search(pat, s)
            if m: head[k] = m[1]
        # spell lists are separate lines in the source
        for part in re.split(r'<br>\s*(?=&emsp;)', s):
            if part.strip(): out.append(f'<p>{inline(part)}</p>')
    return head, ''.join(out)

def aidedd(path):
    return f'<a href="https://www.aidedd.org/{path}" target="_blank" rel="noopener">aidedd.org</a>'

def load_srd():
    blocks, name, buf = {}, None, []
    for line in (HERE/'srd-monsters.md').read_text().split('\n') + ['### end']:
        if line.startswith('### '):
            if name: blocks[name] = (*srd_block(buf), 'SRD 5.2.1 · ' + aidedd('monster/' + slug(name)))
            name, buf = line[4:], []
        else: buf.append(line)
    return blocks

def sheet(name, ac, hp, xp, core, *sections):
    body = ''.join(f'<p>{c}</p>' for c in core)
    for title, items in sections:
        body += f'<h5>{title}</h5>' + ''.join(f'<p><strong><em>{k}.</em></strong> {v}</p>' for k, v in items)
    return ({'ac': ac, 'hp': hp, 'xp': xp}, body, 'Full entry: ' + aidedd(name))

def abil(*rows):
    return ' · '.join(f'<strong>{n}</strong> {v}' for n, v in zip(('STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA'), rows))

OTHER = {
'Revenant': sheet('monster/revenant', '13', '127', '1,800',
  ['Init +2 · Speed 30 · Darkvision 60 · CR 5 (PB +3)',
   abil('+4 (save +7)', '+2 (+2)', '+4 (+7)', '+1 (+1)', '+3 (+6)', '+4 (+7)'),
   'Resists necrotic, psychic. Immune to poison; charmed, exhaustion, frightened, paralyzed, poisoned, stunned.'],
  ('Traits', [('Regeneration', '10 HP at the start of its turn. Fire or radiant damage stops it for the next turn. It dies for good only if it starts its turn at 0 HP and can’t regenerate.'),
    ('Undead Restoration', 'Back in a new body after 24 hours unless Dispel Evil and Good is cast on the corpse.')]),
  ('Actions', [('Multiattack', 'Vengeful Glare and two Slams.'), ('Slam', '+7, reach 5 ft, 11 (2d6+4) necrotic.'),
    ('Vengeful Glare', 'One creature within 30 ft, DC 15 Wisdom or Frightened; save again at the end of each of its turns, ends after 1 minute. Also Paralyzed if it is under the Vow.')]),
  ('Bonus action', [('Vow of Revenge (1/day)', 'Curses one creature within 30 ft. The Revenant knows where it is, even across planes.')])),
'Haunting Revenant': sheet('monster/haunting-revenant', '20', '203', '5,900',
  ['Init +5 · Speed 30 · Truesight 60 · CR 10 (PB +4)',
   abil('+5 (save +5)', '+1 (+1)', '+4 (+8)', '+3 (+3)', '+4 (+8)', '+5 (+5)'),
   'Resists necrotic, psychic. Immune to poison; charmed, exhaustion, frightened, grappled, paralyzed, petrified, poisoned, prone, restrained, unconscious.'],
  ('Traits', [('Haunted Zone', 'Casting a spell inside its space needs a DC 17 Constitution save, or the spell is wasted.'),
    ('Undead Restoration', 'Returns at full HP after 24 hours unless Dispel Evil and Good is cast on the remains.')]),
  ('Actions', [('Multiattack', 'Two Object Slams and one Invitation.'),
    ('Object Slam', '+9 melee (reach 10 ft) or ranged (30/90), advantage against targets inside its space, 27 (5d8+5) bludgeoning.'),
    ('Invitation', '60-ft cone, DC 17 Charisma or teleported inside and swallowed.')])),
'Banshee': sheet('monster/banshee', '12', '54', '1,100',
  ['Init +2 · Speed 5, fly 40 (hover) · Darkvision 60 · CR 4 (PB +2)',
   abil('−5 (save −5)', '+2 (+2)', '+0 (+0)', '+1 (+1)', '+0 (+2)', '+3 (+3)'),
   'Resists acid, bludgeoning, fire, lightning, piercing, slashing, thunder. Immune to cold, necrotic, poison; charmed, exhaustion, frightened, grappled, paralyzed, petrified, poisoned, prone, restrained.'],
  ('Traits', [('Detect Life', 'Senses the living up to 1 mile away.'), ('Incorporeal', 'Moves through creatures and objects as difficult terrain; 5 (1d10) force if it ends its turn inside an object.')]),
  ('Actions', [('Multiattack', 'Two Corrupting Touches and one Horrify.'), ('Corrupting Touch', '+5, reach 5 ft, 7 (1d8+3) necrotic.'),
    ('Horrify', 'One creature within 60 ft that sees it, DC 13 Wisdom or Frightened until the banshee’s next turn. Success: immune for 24 hours.'),
    ('Deathly Wail (1/day, not in sunlight)', 'Living creatures within 30 ft that hear it, DC 13 Constitution. On a failure, 25 HP or fewer drops to 0; otherwise 10 (3d6) psychic.')])),
'Death Knight Aspirant': sheet('monster/death-knight-aspirant', '20', '178', '7,200',
  ['Init +4 · Speed 30 · Darkvision 120 · CR 11 (PB +4)',
   abil('+5 (save +5)', '+0 (+4)', '+4 (+4)', '+0 (+0)', '+1 (+5)', '+3 (+3)'),
   'Immune to necrotic, poison; exhaustion, frightened, poisoned.'],
  ('Traits', [('Magic Resistance', 'Advantage on saves against spells and magic.'), ('Marshal Undead', 'Undead allies he picks within 60 ft have advantage on attacks and saves.')]),
  ('Actions', [('Multiattack', 'Three Dread Blades.'), ('Dread Blade', '+9, reach 5 ft, 14 (2d8+5) slashing + 10 (3d6) necrotic.'),
    ('Hellfire Orb (recharge 5–6)', '20-ft radius within 120 ft, DC 15 Dexterity: 21 (6d6) fire + 21 (6d6) necrotic, half on a success.'),
    ('Spells (DC 15)', 'At will: Phantom Steed. 1/day each: Destructive Wave (necrotic), Dispel Magic.')]),
  ('Reaction', [('Parry', '+4 AC against one melee hit.')])),
'Death Knight': sheet('monster/death-knight', '20', '199', '18,000',
  ['Init +12 · Speed 30 · Darkvision 120 · CR 17 (PB +6)',
   abil('+5 (save +5)', '+0 (+6)', '+5 (+5)', '+1 (+1)', '+3 (+9)', '+4 (+4)'),
   'Immune to necrotic, poison; exhaustion, frightened, poisoned.'],
  ('Traits', [('Legendary Resistance (3/day)', 'Turns a failed save into a success.'), ('Magic Resistance', 'Advantage on saves against spells and magic.'),
    ('Marshal Undead', 'Chosen undead allies within 60 ft have advantage on attacks and saves.'), ('Undead Restoration', 'Returns in 1d10 days unless it atoned.')]),
  ('Actions', [('Multiattack', 'Three Dread Blades.'), ('Dread Blade', '+11, reach 5 ft, 12 (2d6+5) slashing + 13 (3d8) necrotic.'),
    ('Hellfire Orb (recharge 5–6)', '20-ft radius within 120 ft, DC 18 Dexterity: 35 (10d6) fire + 35 (10d6) necrotic, half on a success.'),
    ('Spells (DC 18)', 'At will: Command, Phantom Steed. 2/day each: Destructive Wave (necrotic), Dispel Magic.')]),
  ('Reaction', [('Parry', '+6 AC against one melee hit.')]),
  ('Legendary actions (3)', [('Dread Authority', 'Casts Command; once per round.'), ('Fell Word', 'One creature within 120 ft, DC 18 Constitution: 17 (5d6) necrotic and max HP drops by the same; once per round.'),
    ('Lunge', 'Half speed, then one Dread Blade.')])),
'Death Tyrant': sheet('monster/death-tyrant', '19', '195', '11,500',
  ['Init +12 · Speed 5, fly 40 (hover) · Darkvision 120 · passive Perception 22 · CR 14 (PB +5)',
   abil('+4 (save +4)', '+2 (+2)', '+2 (+7)', '+4 (+4)', '+2 (+7)', '+4 (+4)'),
   'Immune to poison; charmed, exhaustion, paralyzed, petrified, poisoned, prone.'],
  ('Traits', [('Legendary Resistance (3/day)', 'Turns a failed save into a success.')]),
  ('Actions', [('Multiattack', 'Three Eye Rays.'), ('Bite', '+9, reach 5 ft, 13 (2d8+4) piercing.'),
    ('Eye Rays', 'Roll d10 for each, reroll repeats. Range 120 ft, all saves DC 17. Damaging rays deal half on a success unless noted.')]),
  ('Rays (d10)', [('1 Charm (Wis)', '13 (3d8) psychic and Charmed for 1 hour or until damaged.'), ('2 Paralyze (Con)', 'Paralyzed; repeats each turn, ends after 1 minute.'),
    ('3 Fear (Wis)', '10 (3d6) psychic and Frightened until the end of its next turn.'), ('4 Slow (Con)', '18 (4d8) necrotic; no reactions, half speed, action or bonus action only.'),
    ('5 Enervate (Con)', '16 (3d10) poison, Poisoned, can’t regain HP until the end of its next turn.'), ('6 Telekinetic (Str)', 'Moved up to 30 ft and Restrained until the tyrant’s next turn.'),
    ('7 Sleep (Wis)', 'Unconscious for 1 minute; damage or a neighbour’s action wakes. Undead and constructs immune.'),
    ('8 Petrify (Con)', 'Restrained; fail again at the end of its next turn and it is Petrified.'), ('9 Disintegrate (Dex)', '36 (8d8) force; dust at 0 HP.'),
    ('10 Death (Dex)', '55 (10d10) necrotic; dies at 0 HP.')]),
  ('Bonus action', [('Negative Energy Cone', '150 ft: no healing until the tyrant’s next turn. Humanoid corpses there rise as Zombies.')]),
  ('Legendary actions (3)', [('Chomp', 'Two Bites.'), ('Glare', 'One Eye Ray.')])),
'Flameskull': sheet('monster/flameskull', '13', '40', '1,100',
  ['Init +3 · Speed 5, fly 40 (hover) · Darkvision 60 · CR 4 (PB +2)',
   abil('−5 (save −5)', '+3 (+3)', '+2 (+2)', '+3 (+3)', '+0 (+0)', '+0 (+0)'),
   'Immune to fire, necrotic, poison; charmed, exhaustion, frightened, paralyzed, poisoned, prone.'],
  ('Traits', [('Magic Resistance', 'Advantage on saves against spells and magic.'), ('Undead Restoration', 'Reforms in 1 hour unless its remains get Holy Water or Dispel Evil and Good.')]),
  ('Actions', [('Multiattack', 'Two Fire Rays.'), ('Fire Ray', '+5 melee or ranged (60 ft), 13 (3d6+3) fire.'),
    ('Spells (DC 13)', 'At will: Mage Hand. 2/day: Magic Missile at level 2 (4 darts, 1d4+1 each). 1/day: Fireball (8d6, DC 13 Dexterity half).')])),
'Demilich': sheet('monster/demilich', '20', '180', '18,000',
  ['Init +17 · Speed 5, fly 30 (hover) · Truesight 120 · CR 18 (PB +6)',
   abil('−5 (save −5)', '+5 (+5)', '+0 (+6)', '+5 (+11)', '+3 (+9)', '+5 (+5)'),
   'Resists bludgeoning, piercing, slashing. Immune to necrotic, poison, psychic; charmed, deafened, exhaustion, frightened, paralyzed, petrified, poisoned, prone, stunned.'],
  ('Traits', [('Legendary Resistance (3/day)', 'Turns a failed save into a success.'), ('Undead Restoration', 'Reforms in 1d10 days unless Wish is used on the remains.')]),
  ('Actions', [('Multiattack', 'Three Necrotic Bursts.'), ('Necrotic Burst', '+11 melee or ranged (120 ft), 24 (7d6) necrotic.'),
    ('Howl (recharge 5–6)', 'Everyone within 30 ft, DC 19 Constitution: 70 (20d6) psychic on a failure. Pass or fail, Frightened until the demilich’s next turn.')]),
  ('Legendary actions (3)', [('Energy Drain', 'One creature within 120 ft, DC 19 Constitution or max HP drops by 14 (4d6); once per round.'),
    ('Grave-Dust Flight', 'Flies its speed; creatures within 5 ft of the path, DC 19 Constitution or Blinded for a turn; once per round.'), ('Necrosis', 'One Necrotic Burst.')])),
'Skull Lord': sheet('dnd/monstres.php?vo=skull-lord', '18', '112', '13,000',
  ['Speed 30 · Darkvision 60 · passive Perception 22 · CR 15 (PB +5)',
   abil('+2 (save +2)', '+3 (+3)', '+3 (+3)', '+3 (+3)', '+2 (+2)', '+5 (+5)'),
   'Resists cold, necrotic, nonmagical weapons. Immune to poison; blinded, charmed, deafened, exhaustion, frightened, poisoned, stunned, unconscious.'],
  ('Traits', [('Evasion', 'Dexterity save for half: none on a success, half on a failure.'), ('Legendary Resistance (3/day)', 'Turns a failed save into a success.'),
    ('Master of the Grave', 'Undead allies within 30 ft have advantage on saves and regain 1d6 HP at the start of their turns.')]),
  ('Actions', [('Multiattack', 'Three Bone Staff or Deathly Ray attacks.'), ('Bone Staff', '+8, reach 5 ft, 7 (1d8+3) bludgeoning + 21 (6d6) necrotic.'),
    ('Deathly Ray', '+10, range 60 ft, 27 (5d8+5) necrotic.'), ('Spells (DC 18)', 'At will: Mage Hand, Message. 2/day each: Dimension Door, Fear. 1/day each: Cloudkill, Cone of Cold.')]),
  ('Legendary actions (3)', [('Attack', 'One Bone Staff or Deathly Ray.'), ('Move', 'Moves its speed without opportunity attacks.'),
    ('Summon Undead (costs 2)', 'Up to five Skeletons or Zombies within 30 ft, five at most at a time.')])),
}

# encounter page -> creatures
ON = {
 'getting-in-20-min': ['Lucienne', 'Wight', 'Zombie'],
 'late-shift-floor-40-15-min': ['Zombie', 'Ghoul', 'Wight'],
 'call-centre-floor-44-40-min': ['Zombie', 'Ghoul', 'Ghast', 'Wight'],
 'staff-canteen-floor-50-40-min': ['Ghoul', 'Ghast', 'Ogre Zombie', 'Wight'],
 'seal-boss-the-floor-floor-56-60-min': ['Haunting Revenant', 'Wight', 'Zombie'],
 'security-checkpoint-floor-68-lift-route': ['Revenant', 'Wight'],
 'command-centre-floor-68': ['Death Knight Aspirant', 'Wight'],
 'seal-boss-gravesend-floor-97': ['Mummy Lord', 'Mummy'],
 'session-3-management-level-12': ['Flameskull', 'Revenant', 'Demilich', 'Death Knight', 'Wight', 'Skull Lord'],
 'final-boss-donahew-trum': ['Lich'],
 'tower-actions': ['Specter', 'Zombie'],
 'minions': ['Mummy', 'Wight', 'Vampire Spawn'],
 'skipped-bosses': ['Death Knight', 'Mummy Lord', 'Haunting Revenant'],
 'hotel-nest-30-min': ['Vampire Spawn'],
 'loading-dock-30-min': ['Minotaur Skeleton', 'Skeleton'],
 'lift-shaft-25-min': ['Vampire Spawn'],
 'basement-levels-30-min': ['Shadow'],
 'hr-exit-interviews-session-2-45-min': ['Wraith', 'Banshee', 'Specter'],
 'trading-floor-the-eye-session-2-60-min': ['Death Tyrant'],
 'atrium-snipers-session-2-20-min': ['Revenant'],
}

def render(page, name, data):
    head, body, source = data
    line = f'AC {head["ac"]} · HP {head["hp"]} · {head["xp"]} XP'
    return (f'<details class="sb" id="{page}--sb-{slug(name)}"><summary><strong>{name}</strong> <span>{line}</span></summary>'
            f'{body}<p class="src">{source}</p></details>')

def for_page(page):
    blocks = {**load_srd(), **OTHER}
    blocks['Lucienne'] = blocks['Vampire Spawn']
    title = {'Lucienne': 'Lucienne (Vampire Spawn)'}
    return ''.join(render(page, title.get(n, n), blocks[n]) for n in ON.get(page, []))
