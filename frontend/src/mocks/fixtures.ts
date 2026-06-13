/**
 * Mock data for frontend development.
 * Make these representative — sparse fixtures hide real UI bugs.
 */

export const fixtures = {
  parsedJD: {
    role: "AI Engineer",
    seniority: "mid_to_senior",
    archetype: "yc_seed_founding_eng",
    domain: "developer_tools",
    must_have_skills: [
      { skill: "Python", years_min: 3, specificity: "exact" },
      { skill: "LangChain / DSPy", specificity: "broad" },
      { skill: "RAG in production" },
      { skill: "Vector DB" },
    ],
    nice_to_have_skills: [{ skill: "vLLM" }, { skill: "agent evals" }, { skill: "prior YC" }],
    summary: "Founding-eng AI role at YC seed, agentic workflows focus",
  },

  cards: [
    {
      candidate_id: "gh_sk_builds",
      rank: 13,
      fit_score: 0.91,
      tech_depth_score: 0.88,
      role_level_score: 0.82,
      trajectory_score: 0.94,
      shipping_score: 0.91,
      stage_fit_score: 0.79,
      retention_risk_score: 0.64,
      why_this_fits:
        "Shipped a public DSPy agent (840★) and has 2 prior YC-stage roles. Strong shipping signal.",
      skills_matched: ["Python", "LangChain", "DSPy", "Qdrant", "RAG", "vLLM"],
      skills_other: ["TypeScript", "Rust"],
      must_haves_summary: "covers must-haves · 1 partial",
      signature_project_id: "dspy-router",
    },
    // TODO: add 10+ more representative cards
  ],
};
