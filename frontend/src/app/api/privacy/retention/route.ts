import { NextRequest } from "next/server";
import { requireUser } from "@/lib/auth";
import { ApiError, body, json, route } from "@/lib/server/http";
import { getSettings } from "@/lib/server/settings";
import { RETENTION_MAX_DAYS, RETENTION_MIN_DAYS, purgeStaleFaces, retentionCandidates } from "@/lib/server/retention";

export const dynamic = "force-dynamic";

/** Owner view of the retention policy. The daily cron (/api/cron/retention) does the same delete. */
export const GET = route(async (req: NextRequest) => {
  await requireUser(req, ["OWNER"]);
  const days = Number(req.nextUrl.searchParams.get("days")) || (await getSettings()).privacy.retention_days;
  const c = await retentionCandidates(days);
  return json({
    retention_days: days,
    embeddings: c.embs.length,
    customers_with_face: new Set(c.embs.map((e) => e.customer_id)).size,
    to_delete_customers: c.stale.length,
    oldest_embedding: c.oldest,
  });
});

export const POST = route(async (req: NextRequest) => {
  await requireUser(req, ["OWNER"]);
  const { days } = await body<{ days?: number }>(req);
  if (!Number.isInteger(days) || days! < RETENTION_MIN_DAYS || days! > RETENTION_MAX_DAYS) {
    throw new ApiError(422, `Masa retensi ${RETENTION_MIN_DAYS}–${RETENTION_MAX_DAYS} hari.`);
  }
  return json({ deleted_customers: await purgeStaleFaces(days!) });
});
