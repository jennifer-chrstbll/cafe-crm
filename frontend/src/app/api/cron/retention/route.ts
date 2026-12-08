import { NextRequest } from "next/server";
import { ApiError, json, route } from "@/lib/server/http";
import { getSettings } from "@/lib/server/settings";
import { RETENTION_MAX_DAYS, RETENTION_MIN_DAYS, isCronCall, purgeStaleFaces } from "@/lib/server/retention";

export const dynamic = "force-dynamic";

/**
 * Daily retention job (vercel.json "crons", 19:00 UTC = 02:00 WIB). Uses the retention
 * period the owner set in Pengaturan (default 90 days).
 */
export const GET = route(async (req: NextRequest) => {
  if (!isCronCall(req.headers.get("authorization"))) throw new ApiError(401, "Tidak diizinkan.");
  const raw = (await getSettings()).privacy.retention_days;
  const days = Math.min(RETENTION_MAX_DAYS, Math.max(RETENTION_MIN_DAYS, Math.round(raw)));
  const deleted = await purgeStaleFaces(days);
  console.log(`[cron/retention] ${days} hari: data wajah ${deleted} pelanggan dihapus`);
  return json({ retention_days: days, deleted_customers: deleted });
});
