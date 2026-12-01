export type SuikodenUniteAttack = {
	id: string;
	name: string;
	memberIds: number[];
	members: string;
	target: 'One enemy' | 'All enemies';
	damage: string;
	effect: string;
};

export const suikoden1UniteAttacks: SuikodenUniteAttack[] = [
	{
		id: 'bandit',
		name: 'Bandit Attack',
		memberIds: [12, 31],
		members: 'Varkas + Sydonia',
		target: 'One enemy',
		damage: '2.5×',
		effect: '—'
	},
	{
		id: 'beat-em-up',
		name: "Beat 'Em Up Attack",
		memberIds: [6, 13],
		members: 'Pahn + Ronnie Bell',
		target: 'One enemy',
		damage: '3×',
		effect: 'Pahn Unbalanced'
	},
	{
		id: 'beauty',
		name: 'Beauty Attack',
		memberIds: [1, 0, 36, 10],
		members: 'Cleo + Eileen + Valeria or Sonya',
		target: 'All enemies',
		damage: '0.4×',
		effect: '35% Sleep'
	},
	{
		id: 'blacksmith',
		name: 'Blacksmith Attack',
		memberIds: [70, 72, 69, 71, 5],
		members: 'Any four: Maas, Moose, Meese, Mose, Mace',
		target: 'One enemy',
		damage: '3.5×',
		effect: '—'
	},
	{
		id: 'carpenter',
		name: 'Carpenter Attack',
		memberIds: [20, 95],
		members: 'Gen + Sansuke',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'couple',
		name: 'Couple Attack',
		memberIds: [0, 30],
		members: 'Eileen + Lepant',
		target: 'One enemy',
		damage: '2×',
		effect: 'Fire elemental'
	},
	{
		id: 'dragon-knight',
		name: 'Dragon Knight Attack',
		memberIds: [19, 29],
		members: 'Futch + Milia',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'elf',
		name: 'Elf Attack',
		memberIds: [4, 75, 9],
		members: 'Kirkis + Stallion + Sylvina',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'fancy-lad',
		name: 'Fancy Lad Attack',
		memberIds: [17, 48, 49],
		members: 'Flik + Alen + Glenshiel',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'fisherman',
		name: 'Fisherman Attack',
		memberIds: [32, 38],
		members: 'Tai Ho + Yam Koo',
		target: 'One enemy',
		damage: '3×',
		effect: 'All participants Unbalanced'
	},
	{
		id: 'flash',
		name: 'Flash Attack',
		memberIds: [7, 18, 91],
		members: 'Liukan + Fukien + Kai',
		target: 'One enemy',
		damage: '2×',
		effect: 'All participants Unbalanced'
	},
	{
		id: 'guardian',
		name: 'Guardian Attack',
		memberIds: [6, 2],
		members: 'Pahn + Gremio',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'kobold',
		name: 'Kobold Attack',
		memberIds: [14, 80],
		members: 'Kuromimi + Gon',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'kobolds-pal',
		name: 'Kobolds & Pal Attack',
		memberIds: [14, 65, 80],
		members: 'Kuromimi + Fu Su Lu + Gon',
		target: 'One enemy',
		damage: '3×',
		effect: '—'
	},
	{
		id: 'lepant-family',
		name: 'Lepant Family Attack',
		memberIds: [30, 0, 62],
		members: 'Lepant + Eileen + Sheena',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'martial-arts',
		name: 'Martial Arts Attack',
		memberIds: [66, 6, 52],
		members: 'Eikei + Pahn + Morgan',
		target: 'All enemies',
		damage: '0.5×',
		effect: '—'
	},
	{
		id: 'master-pupil',
		name: 'Master & Pupil Attack',
		memberIds: [8, 91],
		members: 'Hero + Kai',
		target: 'All enemies',
		damage: '1×',
		effect: '—'
	},
	{
		id: 'ninja',
		name: 'Ninja Attack',
		memberIds: [23, 55, 22],
		members: 'Kasumi + Fuma + Kage',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'opposites-attract',
		name: 'Opposites Attrack',
		memberIds: [15, 21],
		members: 'Krin + Humphrey',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'pirate',
		name: 'Pirate Attack',
		memberIds: [11, 43, 41],
		members: 'Anji + Kanak + Leonardo',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'pretty-girl',
		name: 'Pretty Girl Attack',
		memberIds: [3, 33, 23],
		members: 'Camille + Tengaar + Kasumi',
		target: 'One enemy',
		damage: '2.5×',
		effect: 'Kasumi Unbalanced'
	},
	{
		id: 'stuck-with-you',
		name: 'Stuck With You Attack',
		memberIds: [20, 67],
		members: 'Gen + Kamandol',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'trickster',
		name: 'Trickster Attack',
		memberIds: [76, 39],
		members: 'Meg + Juppo',
		target: 'All enemies',
		damage: '1×',
		effect: '—'
	},
	{
		id: 'warrior',
		name: 'Warrior Attack',
		memberIds: [33, 63],
		members: 'Tengaar + Hix',
		target: 'One enemy',
		damage: '2×',
		effect: '—'
	},
	{
		id: 'wild-arrow',
		name: 'Wild Arrow Attack',
		memberIds: [4, 9, 75, 51],
		members: 'Kirkis + Sylvina, Stallion, or Rubi',
		target: 'All enemies',
		damage: '1×',
		effect: 'All participants Unbalanced'
	}
];
