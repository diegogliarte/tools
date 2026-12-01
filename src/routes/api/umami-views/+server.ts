import { UMAMI_TOKEN } from '$app/env/private';
import { PUBLIC_UMAMI_BASE_URL, PUBLIC_UMAMI_WEBSITE_ID } from '$app/env/public';
import type { RequestHandler } from './$types';

export const prerender = false;

type UmamiStats = {
	pageviews: number;
	visitors: number;
	visits: number;
	bounces: number;
	totaltime: number;
};

export const GET: RequestHandler = async ({ fetch }) => {
	const baseUrl = PUBLIC_UMAMI_BASE_URL;
	const websiteId = PUBLIC_UMAMI_WEBSITE_ID;
	const token = UMAMI_TOKEN;

	if (!baseUrl || !websiteId || !token) {
		return new Response(null, { status: 204 });
	}

	const startAt = 0;
	const endAt = Date.now();

	const url = new URL(`/api/websites/${websiteId}/stats`, baseUrl);
	url.searchParams.set('startAt', String(startAt));
	url.searchParams.set('endAt', String(endAt));

	const response = await fetch(url, {
		headers: {
			Accept: 'application/json',
			Authorization: `Bearer ${token}`
		}
	});

	if (!response.ok) {
		return Response.json({ error: 'Failed to fetch Umami stats.' }, { status: response.status });
	}

	const stats = (await response.json()) as UmamiStats;

	return Response.json(
		{
			visits: stats.visits,
			pageviews: stats.pageviews,
			visitors: stats.visitors,
			updatedAt: new Date().toISOString()
		},
		{
			headers: {
				'cache-control': 'public, max-age=120, s-maxage=600, stale-while-revalidate=1200'
			}
		}
	);
};
