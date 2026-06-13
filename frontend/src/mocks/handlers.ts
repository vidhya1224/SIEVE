/**
 * MSW mock handlers — implements docs/api-contract.md for frontend dev.
 *
 * Critical Week 1 deliverable: frontend develops against this until backend
 * is ready in Week 2.
 */

import { setupWorker } from "msw/browser";
import { http, HttpResponse } from "msw";
import { fixtures } from "./fixtures";

const handlers = [
  http.get("/api/health", () => HttpResponse.json({ status: "ok" })),

  http.post("/api/jd", async () => {
    await new Promise((r) => setTimeout(r, 1200)); // simulate parse latency
    return HttpResponse.json({
      session_id: "ses_mock_001",
      jd_parsed: fixtures.parsedJD,
      pool_size: 1847,
      deck_size: 30,
      memory_insight: "For AI eng roles, you tend to shortlist shipping signal over credentials.",
    });
  }),

  http.get("/api/sessions/:id/deck", () => {
    return HttpResponse.json({ cards: fixtures.cards, remaining: 17 });
  }),

  http.post("/api/sessions/:id/swipe", async () => {
    return HttpResponse.json({
      swipe_id: Math.floor(Math.random() * 1000),
      preferences_updated: ["has_founding_eng_history", "oss_maintainer"],
    });
  }),

  // TODO: add /rerank, /finish, /export, /candidates/:id/*
];

export const worker = setupWorker(...handlers);
