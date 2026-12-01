<script lang="ts">
	import type { SuikodenRune } from '#lib/data/suikoden/suikoden-1/data.ts';

	let { rune }: { rune: SuikodenRune | null } = $props();
</script>

{#if rune}
	<div class="max-w-72 py-1">
		<div class="flex flex-wrap items-center gap-x-2">
			<span>{rune.name}</span>
			<span class="text-xs opacity-60">{rune.removable ? 'Removable' : 'Fixed'}</span>
		</div>
		<div class="text-xs opacity-60">{rune.description}</div>
	</div>
{:else}
	<span class="opacity-50">—</span>
{/if}
