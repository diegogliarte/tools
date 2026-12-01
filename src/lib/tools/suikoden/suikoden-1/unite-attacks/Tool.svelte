<script lang="ts">
	import { onMount } from 'svelte';
	import DataTable, { type Column } from '#lib/components/ui/data-table.svelte';
	import { loadSuikoden1Stats, type SuikodenCharacter } from '#lib/data/suikoden/suikoden-1/data.ts';
	import { suikoden1UniteAttacks, type SuikodenUniteAttack } from '#lib/data/suikoden/suikoden-1/unite-attacks.ts';
	import MembersCell from './components/members-cell.svelte';

	type UniteRow = SuikodenUniteAttack & { memberCharacters: SuikodenCharacter[] };

	let characters = $state<SuikodenCharacter[]>([]);

	onMount(async () => {
		characters = (await loadSuikoden1Stats()).characters;
	});

	const rows = $derived.by<UniteRow[]>(() => {
		const byId = new Map(characters.map((character) => [character.gameId, character]));
		return suikoden1UniteAttacks.map((attack) => ({
			...attack,
			memberCharacters: attack.memberIds
				.map((id) => byId.get(id))
				.filter((character): character is SuikodenCharacter => character !== undefined)
		}));
	});

	const columns: Column<UniteRow>[] = [
		{ key: 'name', label: 'Unite Attack', width: '220px' },
		{
			key: 'members',
			label: 'Characters',
			width: '440px',
			searchValue: (row) => row.members,
			renderComponent: (row) => ({
				component: MembersCell,
				props: { members: row.memberCharacters, label: row.members }
			})
		},
		{ key: 'target', label: 'Target' },
		{ key: 'damage', label: 'Damage' },
		{ key: 'effect', label: 'Effect', width: '220px' }
	];
</script>

{#if characters.length}
	<DataTable {columns} {rows} rowKey={(row) => row.id} />
{:else}
	<p class="text-center opacity-60">Loading Unite Attacks…</p>
{/if}
