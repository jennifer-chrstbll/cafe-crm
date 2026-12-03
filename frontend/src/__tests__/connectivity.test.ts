import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import {
  __reset, __setFetcher, isNetworkFailure, isOnline, markReachable, PROBE_EVERY_MS, subscribeConnectivity,
} from "@/lib/connectivity";

// Black-box case BB-38: the offline banner must not depend on navigator.onLine alone
// (it stays true on a laptop with an always-on virtual network adapter).
describe("connectivity", () => {
  beforeEach(() => { vi.useFakeTimers(); __reset(); });
  afterEach(() => { vi.useRealTimers(); __reset(); });

  it("treats a request without any HTTP answer as offline", () => {
    expect(isNetworkFailure({ code: "ERR_NETWORK", message: "Network Error" })).toBe(true);
    expect(isNetworkFailure({ code: "ECONNABORTED" })).toBe(true);
    expect(isNetworkFailure({ response: { status: 500 } })).toBe(false); // server reached
    expect(isNetworkFailure({ code: "ERR_CANCELED" })).toBe(false);
  });

  it("goes offline on a failed request and notifies listeners", () => {
    const cb = vi.fn();
    subscribeConnectivity(cb);
    __setFetcher(() => Promise.reject(new TypeError("Failed to fetch")));
    markReachable(false);
    expect(isOnline()).toBe(false);
    expect(cb).toHaveBeenCalledTimes(1);
  });

  it("keeps probing while offline and comes back when the server answers", async () => {
    let up = false;
    const calls: string[] = [];
    __setFetcher((url) => { calls.push(url); return up ? Promise.resolve(new Response("{}")) : Promise.reject(new TypeError("x")); });
    markReachable(false);

    await vi.advanceTimersByTimeAsync(PROBE_EVERY_MS);
    expect(calls.length).toBe(1);
    expect(isOnline()).toBe(false);

    up = true;
    await vi.advanceTimersByTimeAsync(PROBE_EVERY_MS);
    expect(calls.length).toBe(2);
    expect(isOnline()).toBe(true);

    await vi.advanceTimersByTimeAsync(PROBE_EVERY_MS * 3);
    expect(calls.length).toBe(2); // no probing once online
  });

  it("any successful request ends the offline state immediately", () => {
    __setFetcher(() => Promise.reject(new TypeError("x")));
    markReachable(false);
    markReachable(true);
    expect(isOnline()).toBe(true);
  });
});
