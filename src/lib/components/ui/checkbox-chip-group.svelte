<script lang="ts">
	import { tooltipAction } from '#lib/actions/tooltip.ts';
	import { syncLocalStorageState } from '#lib/states/local-storage.svelte.ts';
	import { SvelteMap } from 'svelte/reactivity';

	type Option =
		| string
		| {
				value: string;
				label: string;
				disabled?: boolean;
				tooltip?: string;
				class?: string;
				group?: string;
		  };

	type NormalizedOption = {
		value: string;
		label: string;
		disabled: boolean;
		tooltip?: string;
		class?: string;
		group?: string;
	};

	interface Props {
		label?: string;
		options?: readonly Option[];
		checked?: Record<string, boolean>;
		showActions?: boolean;
		class?: string;
		storageKey?: string; // Optional storage scope. If omitted, the component uses the current path + label.
		fallbackKeys?: string[];
		persist?: boolean; // Set to false if you do not want this group to persist.
	}

	let {
		label = '',
		options = [],
		checked = $bindable({}),
		showActions = true,
		class: className = '',
		storageKey = '',
		fallbackKeys = [],
		persist = true
	}: Props = $props();

	const items = $derived(
		(options.length ? options : Object.keys(checked)).map((option): NormalizedOption => {
			if (typeof option === 'string') {
				return {
					value: option,
					label: option,
					disabled: false
				};
			}

			return {
				value: option.value,
				label: option.label,
				disabled: option.disabled ?? false,
				tooltip: option.tooltip,
				class: option.class,
				group: option.group
			};
		})
	);

	const itemGroups = $derived.by(() => {
		const groups = new SvelteMap<string, NormalizedOption[]>();

		for (const item of items) {
			const group = item.group ?? '';
			groups.set(group, [...(groups.get(group) ?? []), item]);
		}

		return [...groups].map(([label, groupItems]) => ({ label, items: groupItems }));
	});
	const enabledItems = $derived(items.filter((item) => !item.disabled));
	const selectedCount = $derived(items.filter((item) => checked[item.value]).length);

	function getPersistScope() {
		return `checkbox-chip-group:${storageKey || label || 'unnamed'}`;
	}

	function getPersistedChecked(): Record<string, boolean> {
		return Object.fromEntries(items.map((item) => [item.value, !!checked[item.value]])) as Record<string, boolean>;
	}

	function setPersistedChecked(next: Record<string, boolean>) {
		checked = {
			...checked,
			...next
		};
	}

	function normalizeCheckedState(value: unknown): Record<string, boolean> | null {
		if (!value || typeof value !== 'object' || Array.isArray(value)) return null;

		const saved = value as Record<string, unknown>;
		const normalized = Object.fromEntries(
			Object.entries(saved).filter((entry): entry is [string, boolean] => typeof entry[1] === 'boolean')
		) as Record<string, boolean>;

		for (const item of items) {
			const savedValue = saved[item.value];
			normalized[item.value] = typeof savedValue === 'boolean' ? savedValue : !!checked[item.value];
		}

		return normalized;
	}

	function setValue(value: string, next: boolean) {
		checked = {
			...checked,
			[value]: next
		};
	}

	function setAll(next: boolean) {
		checked = {
			...checked,
			...Object.fromEntries(enabledItems.map((item) => [item.value, next]))
		};
	}

	syncLocalStorageState(
		getPersistedChecked,
		setPersistedChecked,
		{},
		{
			name: getPersistScope,
			fallbackKeys: () => fallbackKeys,
			persist: () => persist,
			normalize: normalizeCheckedState
		}
	);
</script>

{#snippet chip(item: NormalizedOption)}
	{@const selected = !!checked[item.value]}

	<div class="relative" use:tooltipAction={{ text: item.tooltip ?? '', position: 'top', disabled: !item.tooltip }}>
		<button
			type="button"
			disabled={item.disabled}
			aria-pressed={selected}
			class="
				cursor-pointer border px-2 py-1 text-xs transition-all
				disabled:pointer-events-none disabled:opacity-40
				{selected
				? 'border-accent bg-accent-dark text-accent shadow-sm'
				: 'border-white/15 bg-transparent text-white/60 hover:border-white/35 hover:bg-white/5 hover:text-white/90'}
				{item.class ?? ''}
			"
			onclick={() => setValue(item.value, !selected)}
		>
			{item.label}
		</button>
	</div>
{/snippet}

<div class="flex flex-col gap-1.5 {className || 'w-full'}">
	<div class="flex items-center justify-start gap-3">
		{#if label}
			<div>{label}</div>
		{/if}

		{#if showActions}
			<div class="flex items-center gap-2 text-xs opacity-70">
				<span>{selectedCount}/{enabledItems.length}</span>

				<button type="button" class="cursor-pointer transition hover:text-accent" onclick={() => setAll(true)}>
					All
				</button>

				<button type="button" class="cursor-pointer transition hover:text-accent" onclick={() => setAll(false)}>
					None
				</button>
			</div>
		{/if}
	</div>

	<div class="flex flex-col gap-1.5">
		{#each itemGroups as group (group.label)}
			<div class={group.label ? 'grid grid-cols-[4rem_minmax(0,1fr)] items-start gap-2' : ''}>
				{#if group.label}
					<div class="pt-1 text-xs opacity-60">{group.label}</div>
				{/if}

				<div class="flex flex-wrap gap-1.5">
					{#each group.items as item (item.value)}
						{@render chip(item)}
					{/each}
				</div>
			</div>
		{/each}

		{#if items.length === 0}
			<div class="text-xs opacity-50">No options</div>
		{/if}
	</div>
</div>
