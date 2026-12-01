import type { Digimon, Skill } from '#lib/utils/digimon-story-ts.utils.ts';
import { createJsonLoader } from '#lib/data/json-loader.ts';
import digimonUrl from './digimon.json?url';
import skillsUrl from './skills.json?url';

export const loadDigimon = createJsonLoader<Digimon[]>(digimonUrl);
export const loadSkills = createJsonLoader<Skill[]>(skillsUrl);
