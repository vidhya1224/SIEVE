/**
 * Horizontal axis score bar with label and value.
 *
 * Used on the swipe card (compact, 4 in a 2x2 grid) and the deep dive
 * (full 6 with evidence text below).
 */

interface AxisBarProps {
  label: string;
  score: number;       // 0.0 to 1.0
  variant?: "compact" | "full";
  evidence?: string;   // only for "full"
}

export function AxisBar({ label, score, variant = "compact", evidence }: AxisBarProps) {
  // TODO: implement
  const color = score < 0.7 ? "#BA7517" : "#0F6E56";
  return (
    <div className="flex items-center gap-2">
      <span className="text-xs text-gray-600">{label}</span>
      <span className="text-xs">{score.toFixed(2)}</span>
      {variant === "full" && evidence && (
        <p className="text-xs text-gray-500">{evidence}</p>
      )}
    </div>
  );
}
