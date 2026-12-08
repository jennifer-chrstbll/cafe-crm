import { timingSafeEqual } from "node:crypto";
import { db, fetchAll } from "@/lib/db";
import { requestGalleryReload } from "@/lib/server/devices";

/**
 * Storage limitation (UU PDP No. 27/2022, Pasal 43 ayat 1 huruf a): face embeddings of
 * customers who have not visited for `retention_days` are deleted. Their profile and
 * purchase history stay. Used by the owner's manual button and by the daily cron.
 */

export const RETENTION_MIN_DAYS = 7;
export const RETENTION_MAX_DAYS = 730;

export const cutoffOf = (days: number, now = Date.now()) => new Date(now - days * 86_400_000).toISOString();

/**
 * Customers whose newest face embedding is older than `cutoff` and who have no visit
 * since `cutoff`. Pure, so it can be tested without a database.
 */
export function staleCustomers(
  embs: { customer_id: string; created_at: string }[],
  recentVisitors: Iterable<string>,
  cutoff: string,
): string[] {
  const active = new Set(recentVisitors);
  const newest = new Map<string, string>();
  for (const e of embs) {
    const cur = newest.get(e.customer_id);
    if (!cur || e.created_at > cur) newest.set(e.customer_id, e.created_at);
  }
  return [...newest].filter(([id, t]) => t < cutoff && !active.has(id)).map(([id]) => id);
}

export async function retentionCandidates(days: number) {
  const sb = db();
  const cutoff = cutoffOf(days);
  const [embs, recent] = await Promise.all([
    fetchAll<{ customer_id: string; created_at: string }>((a, b) =>
      sb.from("embeddings").select("customer_id, created_at").not("customer_id", "is", null).range(a, b) as never),
    fetchAll<{ customer_id: string }>((a, b) =>
      sb.from("visits").select("customer_id").gte("entry_time", cutoff).range(a, b) as never),
  ]);
  const stale = staleCustomers(embs, recent.map((v) => v.customer_id), cutoff);
  return { embs, stale, oldest: embs.map((e) => e.created_at).sort()[0] ?? null };
}

/** Deletes the stale embeddings, withdraws consent and asks the UNO Q to reload its gallery. */
export async function purgeStaleFaces(days: number): Promise<number> {
  const { stale } = await retentionCandidates(days);
  if (!stale.length) return 0;
  const { error } = await db().from("embeddings").delete().in("customer_id", stale);
  if (error) throw new Error(error.message);
  await db().from("customers").update({ consent_given: false }).in("customer_id", stale);
  await requestGalleryReload();
  return stale.length;
}

/** True when the request carries `Authorization: Bearer <CRON_SECRET>` (sent by Vercel Cron). */
export function isCronCall(auth: string | null, secret = process.env.CRON_SECRET): boolean {
  if (!secret || !auth) return false;
  const a = Buffer.from(auth);
  const b = Buffer.from(`Bearer ${secret}`);
  return a.length === b.length && timingSafeEqual(a, b);
}
