<script lang="ts">
	import type { Snippet } from 'svelte';
	import MdiClose from '~icons/mdi/close';
	import { closeModal } from '#lib/states/modal.svelte.ts';

	interface Props {
		title?: string;
		closable?: boolean;
		onClose?: () => void;
		children: Snippet;
	}

	let { title = '', closable = true, onClose, children }: Props = $props();

	let dialog = $state<HTMLDialogElement | null>(null);

	$effect(() => {
		if (!dialog) return;

		if (!dialog.open) {
			dialog.showModal();

			document.body.style.overflow = 'hidden';
		}
	});

	function finalizeClose() {
		document.body.style.overflow = '';
		closeModal();
		onClose?.();
	}

	function close() {
		if (dialog?.open) {
			dialog.close();
			return;
		}

		finalizeClose();
	}
</script>

<dialog
	bind:this={dialog}
	onclose={finalizeClose}
	oncancel={(e) => {
		e.preventDefault();
		close();
	}}
	onclick={(e) => {
		if (e.target === dialog) close();
	}}
	class="
		mx-auto my-auto
		flex min-h-[100dvh]
		w-full items-center
		justify-center
		border-none
		bg-transparent p-0 text-text
		backdrop:bg-bg/30 backdrop:backdrop-blur-xs
	"
>
	<div
		class="
			relative max-h-[calc(100dvh-4rem)] w-[min(85vw,800px)]
			overflow-y-auto overscroll-contain
			border
			border-text
			bg-bg
			p-4
		"
	>
		{#if title || closable}
			<div class="mb-3 flex items-center justify-between">
				{#if title}
					<h2 class="text-large">{title}</h2>
				{/if}

				{#if closable}
					<button
						type="button"
						class="absolute top-2 right-2 cursor-pointer text-large opacity-50 hover:text-accent hover:opacity-100"
						onclick={close}
					>
						<MdiClose class="h-6 w-6" />
					</button>
				{/if}
			</div>
		{/if}

		{@render children()}
	</div>
</dialog>

<style>
	dialog:not([open]) {
		display: none;
	}
</style>
