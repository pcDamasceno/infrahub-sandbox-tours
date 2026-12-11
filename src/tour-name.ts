/**
 * Returns the tour for a sandbox host name, or undefined when no tour matches.
 *
 * Sandbox host names are `<service>-<demo>.<zone>`, for example `infrahub-demo-sp.opsmill.app`, and both the
 * service and the demo name can contain hyphens, so the longest matching ending of the first label wins.
 */
export function tourNameFromHost(hostname: string, tourNames: string[]): string | undefined {
  const parts = hostname.toLowerCase().split(".")[0].split("-");
  for (let start = 0; start < parts.length; start++) {
    const candidate = parts.slice(start).join("-");
    if (tourNames.includes(candidate)) return candidate;
  }
  return undefined;
}
