<script lang="ts">
	import type { SuikodenCharacter } from '#lib/data/suikoden/suikoden-1/data.ts';

	let { members, label }: { members: SuikodenCharacter[]; label: string } = $props();
</script>

<div class="flex min-w-72 items-center gap-2 py-1">
	<div class="flex shrink-0 -space-x-2">
		{#each members as member (member.gameId)}
			<img
				src={member.portrait}
				alt={member.name}
				loading="lazy"
				class="bg-background h-12 w-auto border object-contain"
			/>
		{/each}
	</div>
	<span>{label}</span>
</div>
