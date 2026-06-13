# Frontend

React 18 + Vite app for the four Sieve screens: new session, swipe deck, deep dive, session summary.

**Owner:** Frontend lead (with Newbie #1 helping in Week 3)
**Critical path:** Week 3

## What's where

```
src/
├── main.tsx                 # entry point
├── App.tsx                  # router shell
├── router.tsx               # route definitions
├── pages/                   # one component per screen
│   ├── NewSessionPage.tsx
│   ├── SwipeDeckPage.tsx
│   ├── DeepDivePage.tsx
│   └── SessionSummaryPage.tsx
├── components/
│   ├── card/                # swipe card + hold-overlay (the novel piece)
│   │   ├── ActiveCard.tsx
│   │   └── HoldOverlay.tsx
│   ├── deck/                # passed/maybe/shortlist piles, card stack
│   └── shared/              # axis bar, skill chip, fit pill, sparkline
├── api/
│   ├── client.ts            # fetch wrapper
│   └── types.ts             # API types (matches docs/api-contract.md)
├── state/
│   └── sessionStore.ts      # Zustand store
├── styles/
│   └── tokens.css           # CSS variables
└── mocks/                   # MSW handlers + fixtures (Week 1 deliverable)
    ├── handlers.ts
    └── fixtures.ts
```

## Running

```bash
make frontend
# or:
cd frontend && npm run dev
```

The app runs at <http://localhost:5173>. It reads `VITE_USE_MOCKS` from the environment to switch between mock data and real backend.

## The hold-overlay interaction

The most novel piece. See technical spec Section 12 for the full behavior.

Press & hold on a card → four faint icons appear at the edges. Drift toward any edge → that direction's gradient strengthens proportional to drift distance. Pass commit threshold + release → action commits. Drift back to center → cancels.

Implementation lives in [`components/card/HoldOverlay.tsx`](src/components/card/HoldOverlay.tsx) and uses Framer Motion's `useDrag` hook.

**Critical:** the card must stay readable at full fidelity during the hold. Gradients only intensify on directional drift.

## Mock-first development

For Weeks 1-2, this app develops entirely against MSW mocks in `src/mocks/`. The handlers implement [`docs/api-contract.md`](../docs/api-contract.md) returning realistic fake data.

End of Week 2: flip the `VITE_USE_MOCKS` flag (or remove `worker.start()` from main.tsx) to switch to the real backend.

## Tests

```bash
cd frontend && npm test
```
