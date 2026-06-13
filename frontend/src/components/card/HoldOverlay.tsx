/**
 * The four-direction hold-overlay interaction.
 *
 * Press & hold -> faint edge icons at 32% opacity
 * Drift toward edge -> gradient strengthens proportional to distance
 * Past commit threshold + release -> action commits
 *
 * Spec ref: technical-spec.pdf Section 12. Key formulas:
 *   intensity = min(1.0, drift_distance / commit_threshold)
 *   commit threshold ~80px
 *
 * Implementation note: use transform-only animations for GPU acceleration.
 * Do NOT trigger React re-renders during the drag loop — mutate styles via refs.
 */

export function HoldOverlay() {
  // TODO: implement
  return null;
}
