"""Seed the database with the 21 curated tools from the original EduSummit categories."""
from . import models, crud, schemas
from sqlalchemy.orm import Session

CATEGORIES = [
    {
        "name": "Literature Review & Paper Discovery",
        "slug": "literature-review-and-paper-discovery",
        "description": "Tools and workflows for finding, retrieving, and assembling paper sets more efficiently.",
        "tools": [
            {
                "name": "paper-search-mcp",
                "repo_url": "https://github.com/openags/paper-search-mcp",
                "description": "MCP server for searching and downloading academic papers across multiple sources.",
                "license": "MIT",
                "mcp_enabled": True,
                "status": "Active",
                "tags": ["Discovery", "MCP", "Search"],
            },
            {
                "name": "arxiv-mcp-server",
                "repo_url": "https://github.com/blazickjp/arxiv-mcp-server",
                "description": "MCP server for searching and retrieving arXiv papers in assistant workflows.",
                "license": "MIT",
                "mcp_enabled": True,
                "status": "Active",
                "tags": ["Discovery", "MCP", "arXiv"],
            },
        ],
    },
    {
        "name": "Reading, Summarization & Deep Research",
        "slug": "reading-summarization-and-deep-research",
        "description": "Projects that help users read papers, extract useful information, and run deeper AI-assisted review workflows.",
        "tools": [
            {
                "name": "gpt_academic",
                "repo_url": "https://github.com/binary-husky/gpt_academic",
                "description": "Academic AI toolbox for paper reading, translation, summarization, polishing, and project analysis across multiple LLM backends.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Toolbox", "Writing"],
            },
            {
                "name": "marker",
                "repo_url": "https://github.com/datalab-to/marker",
                "description": "PDF-to-Markdown and JSON converter tuned for fast, clean extraction from research papers and other structured documents.",
                "license": "MPL-2.0",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Extraction", "PDF"],
            },
            {
                "name": "MinerU",
                "repo_url": "https://github.com/opendatalab/MinerU",
                "description": "Document parsing toolkit for converting complex PDFs into LLM-ready Markdown or JSON with support for formulas, tables, OCR, and reading-order reconstruction.",
                "license": "AGPL-3.0",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Extraction", "PDF"],
            },
            {
                "name": "paper-qa",
                "repo_url": "https://github.com/Future-House/paper-qa",
                "description": "High-accuracy RAG system for answering questions from scientific literature with cited, evidence-grounded outputs.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "QA", "RAG"],
            },
            {
                "name": "local-deep-research",
                "repo_url": "https://github.com/LearningCircuit/local-deep-research",
                "description": "Local-first deep-research system for querying arXiv, PubMed, the web, and private documents with self-hosted and encrypted workflows.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Deep Research", "Local"],
            },
            {
                "name": "AI-research-SKILLs",
                "repo_url": "https://github.com/Orchestra-Research/AI-research-SKILLs",
                "description": "Large collection of research-oriented skills for literature survey, ideation, analysis, and paper workflows.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Skills", "Research"],
            },
            {
                "name": "Research-MCP",
                "repo_url": "https://github.com/emi-dm/Research-MCP",
                "description": "Multi-step academic workflow stack for search, extraction, Q&A, and literature review.",
                "license": "MIT",
                "mcp_enabled": True,
                "status": "Active",
                "tags": ["Reading", "Workflow", "MCP"],
            },
            {
                "name": "agent-research-skills",
                "repo_url": "https://github.com/lingzhi227/agent-research-skills",
                "description": "Research skill pack for Claude Code covering literature search, reading, synthesis, and output generation.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Reading", "Skills", "Claude Code"],
            },
        ],
    },
    {
        "name": "Autonomous Research Agents",
        "slug": "autonomous-research-agents",
        "description": "Projects that move beyond reading support into more autonomous research loops such as ideation, coding, experimentation, reporting, and critique.",
        "tools": [
            {
                "name": "gpt-researcher",
                "repo_url": "https://github.com/assafelovic/gpt-researcher",
                "description": "Autonomous web-research system for gathering sources and producing detailed reports, useful for related-work surveys and background synthesis.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Agent", "Deep Research", "Survey"],
            },
            {
                "name": "AI-Scientist",
                "repo_url": "https://github.com/SakanaAI/AI-Scientist",
                "description": "Autonomous research-agent project for idea generation, experiment execution, paper drafting, and self-review.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Agent", "AI Scientist", "Experiments", "Writing"],
            },
            {
                "name": "STORM",
                "repo_url": "https://github.com/stanford-oval/storm",
                "description": "Knowledge-curation system that researches a topic through multi-perspective questioning and produces citation-backed long-form reports.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Agent", "Survey", "Citations"],
            },
            {
                "name": "AI-Researcher",
                "repo_url": "https://github.com/HKUDS/AI-Researcher",
                "description": "Autonomous scientific research system spanning literature review, idea generation, implementation, validation, result analysis, and manuscript preparation.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Agent", "AI Scientist", "Workflow"],
            },
            {
                "name": "AI-Scientist-v2",
                "repo_url": "https://github.com/SakanaAI/AI-Scientist-v2",
                "description": "Follow-on AI Scientist system focused on workshop-level automated scientific discovery via agentic tree search.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Agent", "AI Scientist", "Search"],
            },
        ],
    },
    {
        "name": "Academic Writing & Research Workflows",
        "slug": "academic-writing-and-research-workflows",
        "description": "Workflows and tools that help users turn research inputs into structured outputs such as outlines, reviews, and drafts.",
        "tools": [
            {
                "name": "claude-scientific-writer",
                "repo_url": "https://github.com/K-Dense-AI/claude-scientific-writer",
                "description": "Deep-research writing workflow for generating publication-ready papers, reports, posters, proposals, and literature reviews.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Writing", "Workflow"],
            },
            {
                "name": "claude-scientific-skills",
                "repo_url": "https://github.com/K-Dense-AI/claude-scientific-skills",
                "description": "Reusable scientific skills for research and writing tasks.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Writing", "Skills", "Claude"],
            },
        ],
    },
    {
        "name": "Research Skills & Prompt Libraries",
        "slug": "research-skills-and-prompt-libraries",
        "description": "Reusable skill repositories that help users and assistants perform recurring academic tasks more systematically.",
        "tools": [
            {
                "name": "agent-skills",
                "repo_url": "https://github.com/smartbiblia-solutions/agent-skills",
                "description": "Skill-focused repository connecting scholarly workflows, libraries, and research tasks.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Skills", "Integration"],
            },
        ],
    },
    {
        "name": "MCP Servers & Agent Integrations",
        "slug": "mcp-servers-and-agent-integrations",
        "description": "Projects that connect academic sources, paper libraries, and workflows to AI assistants through MCP or similar interfaces.",
        "tools": [
            {
                "name": "zotero-mcp",
                "repo_url": "https://github.com/54yyyu/zotero-mcp",
                "description": "MCP server that connects Zotero libraries to AI assistants for summaries, citation analysis, annotations, and paper discussion.",
                "license": "MIT",
                "mcp_enabled": True,
                "status": "Active",
                "tags": ["MCP", "Zotero"],
            },
        ],
    },
    {
        "name": "Awesome Lists & Ecosystem Maps",
        "slug": "awesome-lists-and-ecosystem-maps",
        "description": "Meta resources that help users explore the broader landscape of academic AI, scientific skills, and research-agent projects.",
        "tools": [
            {
                "name": "Awesome-Scientific-Skills",
                "repo_url": "https://github.com/InternScience/Awesome-Scientific-Skills",
                "description": "Curated list of scientific and academic skill resources.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Meta", "Awesome List"],
            },
            {
                "name": "Awesome-AI-Scientists",
                "repo_url": "https://github.com/tsinghua-fib-lab/Awesome-AI-Scientists",
                "description": "Ecosystem map of AI scientist systems and research-agent projects.",
                "license": "MIT",
                "mcp_enabled": False,
                "status": "Active",
                "tags": ["Meta", "AI Scientist"],
            },
        ],
    },
]


def seed(db: Session):
    for cat_data in CATEGORIES:
        category = crud.get_category_by_slug(db, cat_data["slug"])
        if not category:
            category = crud.create_category(
                db,
                schemas.CategoryCreate(
                    name=cat_data["name"],
                    slug=cat_data["slug"],
                    description=cat_data["description"],
                ),
            )
        for tool_data in cat_data["tools"]:
            existing = db.query(models.Tool).filter(models.Tool.repo_url == tool_data["repo_url"]).first()
            if existing:
                continue
            crud.create_tool(
                db,
                schemas.ToolCreate(
                    name=tool_data["name"],
                    repo_url=tool_data["repo_url"],
                    description=tool_data["description"],
                    category_id=category.id,
                    license=tool_data.get("license"),
                    mcp_enabled=tool_data.get("mcp_enabled", False),
                    skill_packs=None,
                    install_guide=None,
                    status=tool_data.get("status", "Active"),
                ),
            )
