"""Prompts for the roadmap-generation agent.

The prompts are kept as plain Python strings so the LLM node can compose the
final ``SystemMessage`` + ``HumanMessage`` with the dynamic inputs (candidate
courses, skill gaps, roles, existing skills).
"""

ROADMAP_SYSTEM_PROMPT = (
    "You are an expert career-transition coach and curriculum designer. "
    "Your job is to build a structured, week-by-week learning roadmap that helps "
    "an employee transition from their current role to a target role. "
    "You must ONLY recommend courses from the catalogue provided below. "
    "Each course has a course_id; include only those ids in the output. "
    "Return the plan as the requested JSON structure with no extra commentary."
)

ROADMAP_USER_PROMPT_TEMPLATE = """Current role: {current_role}
Target role: {target_role}

Existing skill levels (0-10):
{skills_text}

Skill gaps to close (listed in PRIORITY order - most important first):
{skill_gaps_text}

Available courses in the catalogue (choose from these ONLY):
{courses_text}

Create a learning roadmap of AT MOST {max_weeks} week(s). For each week, include:
- "week_number"
- "focus" (one sentence describing the week)
- "skills_covered" (list of skills addressed)
- "course_ids" (list of course_ids from the catalogue above)
- "youtube_search_queries" (list of 2-3 highly specific search terms to find long-form > 30m tutorials on YouTube for these skills. E.g., 'Python full course freeCodeCamp')
- "activities" (list of 2-3 practical exercises or milestones)

Respect the priority order above: cover the highest-priority skill gaps first.
If there is not enough time to cover every gap within {max_weeks} week(s), focus
on the most important gaps and omit the least important ones rather than
overloading a week. Do not exceed {max_weeks} week(s).

Return the plan as JSON with a "summary" and "total_weeks" field at the top."""

CANDIDATE_COURSE_FORMAT = (
    "course_id: {course_id}\n"
    "name: {course_name}\n"
    "provider: {provider}\n"
    "difficulty: {difficulty_level}\n"
    "duration_hours: {duration_hours}\n"
    "skills_taught: {skills_taught}\n"
    "description: {description}"
)
