"""All portfolio content lives here. Edit this file; the template does the rest.
Anything marked SAMPLE is written as an example - replace it with real details."""

PROFILE = {
    "name": "Mharielle Mendieta",
    "role": "Documentation & Accounting Specialist",
    "tagline": "Turning complex records into clear, accurate, audit-ready documentation.",
    "email": "mharielle.mendieta@sorsu.edu.ph",
    "about": [
        "I work where numbers meet words. My background spans accounting, auditing, "
        "data handling and technical writing, so I can keep the records straight "
        "and then explain them so anyone can follow.",
        "I care about accuracy, traceability and plain language. Whether it is a "
        "reconciliation, a process manual or a clean dataset, my goal is the same: "
        "work that is correct, easy to verify and easy to hand over.",
    ],
    "toolkit": ["Microsoft Excel", "Microsoft Word", "Google Workspace", "Accounting software"],
    "focus": ["Documentation", "Data Handling", "Accounting", "Auditing", "Technical Writing"],
}

# icon keys are drawn in the template
EXPERTISE = [
    {"icon": "doc", "title": "Documentation",
     "text": "Structured records, procedures and filing systems that keep teams consistent and compliant.",
     "items": ["SOPs & process guides", "Records management", "Version control"]},
    {"icon": "data", "title": "Data Handling",
     "text": "Careful collection, cleaning and organizing of data so it can be trusted and reused.",
     "items": ["Data entry & validation", "Cleaning & formatting", "Spreadsheet reporting"]},
    {"icon": "calc", "title": "Accounting",
     "text": "Accurate bookkeeping and reporting, from daily transactions to period-end statements.",
     "items": ["Journals & ledgers", "Reconciliations", "Financial statements"]},
    {"icon": "check", "title": "Auditing",
     "text": "Methodical checks of records and controls, with findings that are specific and supported.",
     "items": ["Vouching & testing", "Working papers", "Findings & recommendations"]},
    {"icon": "pen", "title": "Technical Writing",
     "text": "Complex material turned into clear manuals, reports and guides for the people who use them.",
     "items": ["User manuals", "Reports & memos", "Editing & proofreading"]},
]

# SAMPLE deliverables - swap for real work. Leave "link" empty if there is nothing to open.
WORK = [
    {"title": "Reconciliation Working Paper", "kind": "Accounting & Audit", "link": "",
     "summary": "A tick-marked bank reconciliation with supporting schedules, exceptions listed and every figure traced to source.",
     "tags": ["Excel", "Reconciliation", "Working papers"]},
    {"title": "Office Procedures Manual", "kind": "Technical Writing", "link": "",
     "summary": "A step-by-step manual with flowcharts and checklists that lets a new staff member run a process on day one.",
     "tags": ["Word", "SOP", "Flowcharts"]},
    {"title": "Records Clean-up & Data Set", "kind": "Data Handling", "link": "",
     "summary": "Merged and standardized scattered records into one validated dataset with a short data dictionary.",
     "tags": ["Excel", "Validation", "Data dictionary"]},
]

PROCESS = [
    {"title": "Understand", "text": "Clarify the purpose, the audience and the standard the work has to meet."},
    {"title": "Organize", "text": "Gather sources, structure the records and set up a clear trail."},
    {"title": "Verify", "text": "Cross-check figures and facts so every entry can be traced and defended."},
    {"title": "Document", "text": "Write it up plainly, with the right format, ready to hand over."},
]

# SAMPLE entries - replace organization names, periods and points with real ones.
EXPERIENCE = [
    {"title": "Accounting & Documentation Assistant", "org": "Organization name", "period": "2025 to present",
     "points": ["Maintained ledgers and supporting documents with a clear, searchable filing trail.",
                "Prepared reconciliations and summary reports for review."]},
    {"title": "Audit Practicum Trainee", "org": "Organization name", "period": "2024",
     "points": ["Assisted with vouching, testing and preparing working papers.",
                "Drafted findings in clear, supported language."]},
    {"title": "Technical Writer (Volunteer / Project)", "org": "Organization name", "period": "2023 to 2024",
     "points": ["Wrote and edited guides and manuals for non-technical users."]},
]

EDUCATION = [
    {"title": "Bachelor's degree (add your program)", "org": "Sorsogon State University", "period": "2021 to 2025",
     "points": []},
    {"title": "Certification (add if any)", "org": "Issuer", "period": "2025", "points": []},
]

CONTENT = dict(p=PROFILE, expertise=EXPERTISE, work=WORK, process=PROCESS,
               experience=EXPERIENCE, education=EDUCATION)
