import { describe, expect, it } from "vitest";
import { cutoffOf, isCronCall, staleCustomers } from "@/lib/server/retention";

const DAY = 86_400_000;
const now = Date.parse("2026-12-08T00:00:00Z");
const ago = (d: number) => new Date(now - d * DAY).toISOString();

describe("retensi data wajah", () => {
  const cutoff = cutoffOf(90, now);

  it("cutoff = sekarang dikurangi masa retensi", () => {
    expect(cutoff).toBe(ago(90));
  });

  it("menghapus pelanggan yang wajahnya lama dan tidak berkunjung sejak cutoff", () => {
    const embs = [
      { customer_id: "lama", created_at: ago(120) },
      { customer_id: "lama", created_at: ago(100) },
      { customer_id: "baru-daftar", created_at: ago(10) },
      { customer_id: "lama-tapi-datang", created_at: ago(200) },
    ];
    expect(staleCustomers(embs, ["lama-tapi-datang"], cutoff)).toEqual(["lama"]);
  });

  it("tidak menghapus bila ada embedding baru (wajah diperbarui) walau embedding lain lama", () => {
    const embs = [
      { customer_id: "diperbarui", created_at: ago(300) },
      { customer_id: "diperbarui", created_at: ago(5) },
    ];
    expect(staleCustomers(embs, [], cutoff)).toEqual([]);
  });

  it("tepat di batas cutoff belum dihapus", () => {
    expect(staleCustomers([{ customer_id: "x", created_at: cutoff }], [], cutoff)).toEqual([]);
  });

  it("cron hanya menerima Bearer CRON_SECRET yang benar", () => {
    expect(isCronCall("Bearer rahasia-123", "rahasia-123")).toBe(true);
    expect(isCronCall("Bearer salah", "rahasia-123")).toBe(false);
    expect(isCronCall(null, "rahasia-123")).toBe(false);
    expect(isCronCall("Bearer ", "")).toBe(false);
    expect(isCronCall("Bearer x", undefined)).toBe(false);
  });
});
