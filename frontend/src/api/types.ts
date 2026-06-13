/**
 * TypeScript types matching docs/api-contract.md.
 *
 * Keep this file in lockstep with the backend Pydantic models in
 * backend/src/sieve_backend/api/schemas.py.
 */

export interface ParsedJD {
  role: string;
  seniority: string;
  archetype: string;
  domain: string;
  must_have_skills: Array<{ skill: string; years_min?: number; specificity?: string }>;
  nice_to_have_skills: Array<{ skill: string }>;
  summary: string;
}

export interface Card {
  candidate_id: string;
  rank: number;
  fit_score: number;
  tech_depth_score: number;
  role_level_score: number;
  trajectory_score: number;
  shipping_score: number;
  stage_fit_score: number;
  retention_risk_score: number;
  why_this_fits: string;
  skills_matched: string[];
  skills_other: string[];
  must_haves_summary: string;
  signature_project_id: string | null;
}

export type Decision = "pass" | "maybe" | "shortlist";
