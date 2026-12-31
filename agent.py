# agent.py
#
# Your design studio's agent. Each lab adds to this file: look for the TODOs.
from managed_deepagents import define_deep_agent
from tools.brand import get_brand
from tools.slack_tools import publish_design
from middleware.brand_lint import brand_lint

# TODO (Lab 1): import get_brand from tools/brand.py (once you've written it),
#               brand_lint from middleware/brand_lint.py,
#               and publish_design from tools/slack_tools.py.
# TODO (Lab 2): import get_weekly_metrics from tools/data.py.
# TODO (Lab 3): import choose_concept from tools/slack_tools.py.

agent = define_deep_agent(
    name="design-studio",
    model="google_genai:gemini-3.5-flash-lite",  # free tier Gemini; reads GOOGLE_API_KEY
    tools=[get_brand,publish_design],
    interrupt_on={"publish_design" : True},
    middleware=[brand_lint],
    subagents=[
        {
            "name": "critic",
            "description": "Reviews are finished designs against the brand guidelines and returns."
            "a short list of conrete fies. Give it the design's filepath and what it is for.",
            "system_prompt": (
                "You are a senior brand designer reviewing one design. Read it with "
                "read_file: the PNG in /workspace/out/ if there is one, otherwise the SVG. "
                "Return only a numbered list of at most five concrete fixes, most "
                "important first, or 'No changes needed.' Don't redesign it or praise it."
            ),
            "tools": [get_brand],
            "skills": ["/skills/brand-guidelines"],
            }
    ]
)
