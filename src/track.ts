// shortcut: logs to the browser console only; send the same events with posthog.capture() once PostHog is set up.
export function track(tour: string, event: string, properties: Record<string, unknown> = {}) {
  console.info("[sandbox-tours]", event, JSON.stringify({ tour, ...properties }));
}
