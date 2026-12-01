<script lang="ts">
	import { onMount } from 'svelte';
	import { PUBLIC_UMAMI_BASE_URL, PUBLIC_UMAMI_WEBSITE_ID } from '$app/env/public';

	type AnalyticsResponse = {
		visits: number;
		pageviews: number;
		visitors: number;
		updatedAt: string;
	};

	let stats: AnalyticsResponse | null = null;
	let failed = false;
	const baseUrl = PUBLIC_UMAMI_BASE_URL;
	const websiteId = PUBLIC_UMAMI_WEBSITE_ID;
	const enabled = baseUrl && websiteId;

	onMount(async () => {
		if (!enabled) return;

		try {
			const response = await fetch('/api/umami-views');
			if (response.status === 204) return;

			if (!response.ok) {
				throw new Error('Failed to load analytics');
			}

			stats = await response.json();
		} catch {
			failed = true;
		}
	});
</script>

<svelte:head>
	{#if enabled}
		<script defer src={`${baseUrl}/script.js`} data-website-id={websiteId}></script>
	{/if}
</svelte:head>

{#if enabled}
	{#if stats}
		<span>{stats.visits.toLocaleString()} total visits</span>
	{:else if !failed}
		<span>Loading visits...</span>
	{/if}
{/if}
