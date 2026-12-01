import { createJsonLoader } from '#lib/data/json-loader.ts';
import type { PadzMonster, PadzSkill } from '#lib/utils/puzzle-and-dragons-z.utils.ts';

import monstersUrl from './monsters.json?url';
import skillsUrl from './skills.json?url';

export const loadPadzMonsters = createJsonLoader<PadzMonster[]>(monstersUrl);
export const loadPadzSkills = createJsonLoader<PadzSkill[]>(skillsUrl);
