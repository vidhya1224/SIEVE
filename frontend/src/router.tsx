import { createBrowserRouter, Navigate } from "react-router-dom";

import { NewSessionPage } from "./pages/NewSessionPage";
import { SwipeDeckPage } from "./pages/SwipeDeckPage";
import { DeepDivePage } from "./pages/DeepDivePage";
import { SessionSummaryPage } from "./pages/SessionSummaryPage";

export const router = createBrowserRouter([
  { path: "/", element: <Navigate to="/new" replace /> },
  { path: "/new", element: <NewSessionPage /> },
  { path: "/session/:id/deck", element: <SwipeDeckPage /> },
  { path: "/session/:id/card/:cid", element: <DeepDivePage /> },
  { path: "/session/:id/summary", element: <SessionSummaryPage /> },
]);
