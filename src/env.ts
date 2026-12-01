import { defineEnvVars } from '@sveltejs/kit/env';

// Values remain optional because each endpoint disables its feature when configuration is absent.
export const variables = defineEnvVars({
	UMAMI_TOKEN: { schema: (input) => input },
	PUBLIC_UMAMI_BASE_URL: { public: true, schema: (input) => input },
	PUBLIC_UMAMI_WEBSITE_ID: { public: true, schema: (input) => input },
	NTFY_BASE_URL: { schema: (input) => input },
	NTFY_TOPIC: { schema: (input) => input },
	NTFY_TOKEN: { schema: (input) => input }
});
