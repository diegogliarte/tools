import { createJsonLoader } from '#lib/data/json-loader.ts';
import charactersUrl from './characters.json?url';

export const statKeys = ['hp', 'power', 'skill', 'defense', 'speed', 'magic', 'luck'] as const;
export type SuikodenStatKey = (typeof statKeys)[number];
export type SuikodenAbilityKey = Exclude<SuikodenStatKey, 'hp'>;

export type StatRange = {
	min: number;
	max: number;
};

export type StatValue = StatRange & {
	average: number;
};

export type GainOutcome = {
	value: number;
	count: number;
};

export type GrowthBand = {
	levels: StatRange;
	gain: StatValue & { outcomes: GainOutcome[] };
};

export type GrowthProfile = {
	type: number;
	bands: GrowthBand[];
};

export type SuikodenRune = {
	id: number;
	name: string;
	description: string;
	removable: boolean;
};

export type SuikodenWeapon = {
	id: number;
	range: 'S' | 'M' | 'L';
	names: [string, string, string];
	nameLevels: [number, number];
	attack: number[];
};

export type SuikodenCharacter = {
	id: string;
	gameId: number;
	faceId: number;
	name: string;
	nameStringId: number;
	portrait: string;
	rune: SuikodenRune | null;
	weapon: SuikodenWeapon;
	baseLevel: number;
	base: Record<SuikodenStatKey, number>;
	growthTypes: Record<SuikodenAbilityKey, number>;
	hpGrowthType: number;
	rawGrowthTypes: number[];
};

export type SuikodenStatsData = {
	game: string;
	source: {
		kind: 'installed-game';
		platform: string;
		unityVersion: string;
		catalogSha256: string;
		metadataSha256: string;
		note: string;
	};
	mechanics: {
		statOrder: SuikodenAbilityKey[];
		hpUsesPowerGrowthType: boolean;
		note: string;
	};
	profiles: {
		hp: GrowthProfile[];
		stats: GrowthProfile[];
	};
	characters: SuikodenCharacter[];
};

export const loadSuikoden1Stats = createJsonLoader<SuikodenStatsData>(charactersUrl);
