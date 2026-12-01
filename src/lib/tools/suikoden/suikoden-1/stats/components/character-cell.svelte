<script lang="ts">
	import type { SuikodenCharacter } from '#lib/data/suikoden/suikoden-1/data.ts';

	let { character }: { character: SuikodenCharacter } = $props();
</script>

<div class="flex items-center gap-2">
	<img
		src={character.portrait}
		alt={character.name}
		loading="lazy"
		class="h-16 w-auto shrink-0 border object-contain"
	/>
	<div>{character.name}</div>
</div>
