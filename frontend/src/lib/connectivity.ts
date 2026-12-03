/**
 * Is the website reachable from this device?
 *
 * navigator.onLine only tells whether *some* network adapter is up. A laptop with an always-on
 * virtual adapter (VirtualBox, VPN) or a Wi-Fi router without internet still reports "online"
 * (MDN, Navigator.onLine). So a request that fails without any HTTP response also counts as
 * "offline", and while offline the server is probed every few seconds until it answers again.
 * Any HTTP answer (even 401/500) means the internet is back: the server was reached.
 */

type Listener = () => void;
type Fetcher = (url: string, init: RequestInit) => Promise<Response>;

export const PROBE_EVERY_MS = 4_000;
const PROBE_TIMEOUT_MS = 4_000;
/** Small, never cached by the service worker (sw.js only caches /_next/static and /icons). */
const PROBE_URL = "/manifest.webmanifest";

let reachable = true;
let probeTimer: ReturnType<typeof setTimeout> | null = null;
const listeners = new Set<Listener>();
let fetcher: Fetcher = (url, init) => fetch(url, init);

/** Event fired on window when the server is reachable again (pages reload their data). */
export const RECONNECTED_EVENT = "kafe:reconnected";

function emit() {
  listeners.forEach((l) => l());
}

export function isReachable() {
  return reachable;
}

/** true while the browser has a network AND the last request reached the server. */
export function isOnline() {
  const nav = typeof navigator === "undefined" || navigator.onLine === undefined ? true : navigator.onLine;
  return nav && reachable;
}

export function subscribeConnectivity(cb: Listener) {
  listeners.add(cb);
  return () => { listeners.delete(cb); };
}

function scheduleProbe(delay = PROBE_EVERY_MS) {
  if (probeTimer || reachable) return;
  probeTimer = setTimeout(probe, delay);
}

async function probe() {
  probeTimer = null;
  if (reachable) return;
  const ctrl = typeof AbortController === "undefined" ? null : new AbortController();
  const stop = ctrl ? setTimeout(() => ctrl.abort(), PROBE_TIMEOUT_MS) : null;
  try {
    await fetcher(`${PROBE_URL}?probe=${Date.now()}`, { cache: "no-store", signal: ctrl?.signal });
    markReachable(true);
  } catch {
    scheduleProbe();
  } finally {
    if (stop) clearTimeout(stop);
  }
}

export function markReachable(v: boolean) {
  if (reachable === v) {
    if (!v) scheduleProbe();
    return;
  }
  reachable = v;
  emit();
  if (v) {
    if (probeTimer) { clearTimeout(probeTimer); probeTimer = null; }
    if (typeof window !== "undefined") window.dispatchEvent(new Event(RECONNECTED_EVENT));
  } else {
    scheduleProbe();
  }
}

/** Axios-style error without an HTTP response = the server was not reached. */
export function isNetworkFailure(e: unknown): boolean {
  const err = e as { response?: unknown; code?: string; message?: string; __CANCEL__?: boolean } | null;
  if (!err || err.response || err.__CANCEL__ || err.code === "ERR_CANCELED") return false;
  return err.code === "ERR_NETWORK" || err.code === "ECONNABORTED" || err.code === "ETIMEDOUT"
    || err.message === "Network Error";
}

if (typeof window !== "undefined") {
  window.addEventListener("online", () => { emit(); if (!reachable) probe(); });
  window.addEventListener("offline", emit);
}

/** Test hooks. */
export function __setFetcher(f: Fetcher) { fetcher = f; }
export function __reset() {
  reachable = true;
  if (probeTimer) clearTimeout(probeTimer);
  probeTimer = null;
  listeners.clear();
}
