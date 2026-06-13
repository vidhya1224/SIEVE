/**
 * Zustand store for the active session.
 *
 * Holds: session id, parsed JD, deck cards, current index, swipes, notes.
 */

import { create } from "zustand";
import type { Card, Decision } from "../api/types";

interface SessionStore {
  sessionId: string | null;
  cards: Card[];
  currentIndex: number;
  swipes: Map<string, Decision>;

  setSession: (id: string, cards: Card[]) => void;
  recordSwipe: (candidateId: string, decision: Decision) => void;
  advance: () => void;
}

export const useSessionStore = create<SessionStore>((set) => ({
  sessionId: null,
  cards: [],
  currentIndex: 0,
  swipes: new Map(),

  setSession: (id, cards) => set({ sessionId: id, cards, currentIndex: 0 }),
  recordSwipe: (candidateId, decision) =>
    set((s) => {
      const next = new Map(s.swipes);
      next.set(candidateId, decision);
      return { swipes: next };
    }),
  advance: () => set((s) => ({ currentIndex: s.currentIndex + 1 })),
}));
