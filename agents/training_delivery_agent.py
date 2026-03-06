"""
Agent 6 — Training Delivery Design Agent

Designs the full training delivery structure including duration, format,
trainer flow, slide outline, and interactive activities.
"""


class TrainingDeliveryAgent:
    """Designs the training delivery plan and structure."""

    name = "Training Delivery Design Agent"

    def run(self) -> dict:
        """Return the complete training delivery plan."""
        return {
            "program_overview": self._program_overview(),
            "recommended_format": self._recommended_format(),
            "day_wise_schedule": self._day_wise_schedule(),
            "slide_outline": self._slide_outline(),
            "interactive_activities": self._interactive_activities(),
            "trainer_guidelines": self._trainer_guidelines(),
        }

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _program_overview(self) -> dict:
        return {
            "total_duration": "2 days (16 hours including breaks)",
            "class_size": "15–25 participants per batch",
            "delivery_mode": "In-person workshop with live AI tool demonstrations",
            "equipment_needed": [
                "Projector or large screen",
                "Participants' laptops or company computers",
                "Stable internet connection",
                "Training workbooks (printed)",
                "Exercise data files (Excel, PDF) distributed via USB or shared drive",
            ],
            "prerequisite": "Participants must have access to MS Office and internet browser",
        }

    def _recommended_format(self) -> dict:
        return {
            "format": "2-Day Intensive Workshop",
            "rationale": (
                "A 2-day immersive format is recommended over a webinar series because:\n"
                "1. Non-tech employees need hands-on practice with immediate trainer support\n"
                "2. Group energy and peer learning accelerate adoption\n"
                "3. Concentrated learning avoids information loss between sessions\n"
                "4. Exercises build on each other across the 2 days\n"
                "5. Day 2 consolidates Day 1 learning and builds confidence"
            ),
            "alternative_formats": [
                {
                    "format": "4 × Half-Day Workshops (2 hours each)",
                    "when_to_use": "When employees cannot be away from work for 2 full days",
                },
                {
                    "format": "Weekly 2-hour Sessions (5 weeks)",
                    "when_to_use": "For gradual adoption with time to practice between sessions",
                },
            ],
        }

    def _day_wise_schedule(self) -> list:
        return [
            {
                "day": "Day 1 — Foundations and Core Tools",
                "total_hours": "8 hours",
                "schedule": [
                    {
                        "time": "09:00 – 09:30",
                        "activity": "Welcome, Introductions & Programme Overview",
                        "type": "Opening",
                        "notes": "Ice-breaker: 'What is one task you do every day that you wish was easier?'",
                    },
                    {
                        "time": "09:30 – 11:30",
                        "activity": "Module 1: Introduction to AI for Business",
                        "type": "Teaching + Demo",
                        "notes": "Live ChatGPT demo. First prompt challenge activity.",
                    },
                    {
                        "time": "11:30 – 11:45",
                        "activity": "Tea Break",
                        "type": "Break",
                        "notes": "",
                    },
                    {
                        "time": "11:45 – 14:15",
                        "activity": "Module 2: AI for Email and Communication",
                        "type": "Teaching + Exercise",
                        "notes": "Exercise 2: Generate vendor email. Group debrief.",
                    },
                    {
                        "time": "14:15 – 15:00",
                        "activity": "Lunch Break",
                        "type": "Break",
                        "notes": "",
                    },
                    {
                        "time": "15:00 – 17:30",
                        "activity": "Module 3: AI for Excel and Spreadsheets",
                        "type": "Teaching + Exercise",
                        "notes": "Exercise 1 (Clean messy spreadsheet) + Exercise 4 (Generate formulas).",
                    },
                    {
                        "time": "17:30 – 17:45",
                        "activity": "Day 1 Recap and Q&A",
                        "type": "Closing",
                        "notes": "Quick recap quiz: 5 questions on Day 1 content.",
                    },
                ],
            },
            {
                "day": "Day 2 — Advanced Applications and Safety",
                "total_hours": "8 hours",
                "schedule": [
                    {
                        "time": "09:00 – 09:15",
                        "activity": "Day 1 Recap and Warm-Up",
                        "type": "Opening",
                        "notes": "Quick review of 3 key learnings from Day 1.",
                    },
                    {
                        "time": "09:15 – 11:15",
                        "activity": "Module 4 + 5: AI for Documentation, Reports, and Data Analysis",
                        "type": "Teaching + Exercise",
                        "notes": "Exercise 3 (Summarise LC document) + Exercise 5 (Draft management report).",
                    },
                    {
                        "time": "11:15 – 11:30",
                        "activity": "Tea Break",
                        "type": "Break",
                        "notes": "",
                    },
                    {
                        "time": "11:30 – 13:00",
                        "activity": "Module 6 + 7: AI for Accounts and Export Documentation",
                        "type": "Teaching + Exercise",
                        "notes": "Role-specific breakout groups: Accounts / Operations / Admin.",
                    },
                    {
                        "time": "13:00 – 13:45",
                        "activity": "Lunch Break",
                        "type": "Break",
                        "notes": "",
                    },
                    {
                        "time": "13:45 – 15:15",
                        "activity": "Module 8 + 9: AI Tools Toolkit and Prompting Skills",
                        "type": "Teaching + Exercise",
                        "notes": "Exercise 6: Build personal prompt library. Tool comparison activity.",
                    },
                    {
                        "time": "15:15 – 15:30",
                        "activity": "Tea Break",
                        "type": "Break",
                        "notes": "",
                    },
                    {
                        "time": "15:30 – 16:30",
                        "activity": "Module 10: AI Safety and Responsible Use",
                        "type": "Teaching + Exercise",
                        "notes": "Exercise 7: Data security role-play. Group scenarios.",
                    },
                    {
                        "time": "16:30 – 17:15",
                        "activity": "Capstone Group Activity: AI Productivity Challenge",
                        "type": "Group Activity",
                        "notes": (
                            "Teams compete to complete 3 real work tasks using AI in the "
                            "shortest time. Winning team gets recognition."
                        ),
                    },
                    {
                        "time": "17:15 – 17:45",
                        "activity": "Programme Closing, Certificates, and Feedback",
                        "type": "Closing",
                        "notes": "Distribute completion certificates. Post-training action plan.",
                    },
                ],
            },
        ]

    def _slide_outline(self) -> list:
        return [
            {
                "section": "Opening Slides (Slides 1–5)",
                "slides": [
                    "Slide 1: Programme Title and Welcome",
                    "Slide 2: Agenda Overview — 2 Days at a Glance",
                    "Slide 3: Ground Rules and Housekeeping",
                    "Slide 4: Ice-Breaker Activity",
                    "Slide 5: Why AI? (The 3-hour daily savings opportunity)",
                ],
            },
            {
                "section": "Module 1 Slides (Slides 6–15)",
                "slides": [
                    "Slide 6: What is AI? (Analogy: AI as a very smart assistant)",
                    "Slide 7: AI you already use without knowing",
                    "Slide 8: How AI understands your instructions",
                    "Slide 9: What AI can do for our company",
                    "Slide 10: What AI cannot do (managing expectations)",
                    "Slide 11–15: Live demo screenshots and participant activity",
                ],
            },
            {
                "section": "Module 2 Slides (Slides 16–25)",
                "slides": [
                    "Slide 16: The email problem — how much time do we spend?",
                    "Slide 17: Before AI vs After AI — email example comparison",
                    "Slide 18: Copilot in Outlook — live demo",
                    "Slide 19: The RICE Prompt Framework",
                    "Slide 20: Exercise 2 instructions",
                    "Slides 21–25: Sample email outputs and discussion",
                ],
            },
            {
                "section": "Module 3 Slides (Slides 26–40)",
                "slides": [
                    "Slide 26: Excel — the daily struggle",
                    "Slide 27: Generating formulas with AI",
                    "Slide 28: Data cleaning walkthrough",
                    "Slide 29: Excel Ideas feature — live demo",
                    "Slide 30: Exercise 1 and 4 instructions",
                    "Slides 31–40: Formula examples and data cleaning steps",
                ],
            },
            {
                "section": "Day 2 Module Slides (Slides 41–80)",
                "slides": [
                    "Slides 41–50: Documentation and Reports modules",
                    "Slides 51–60: Accounts and Export Documentation modules",
                    "Slides 61–70: AI Tools Toolkit and Prompting Skills",
                    "Slides 71–80: AI Safety module and closing activity",
                ],
            },
        ]

    def _interactive_activities(self) -> list:
        return [
            {
                "activity": "Ice-Breaker: My Biggest Time Waster",
                "when": "Day 1 Opening",
                "duration": "10 minutes",
                "description": (
                    "Participants write on a sticky note the one task they wish was faster. "
                    "Notes posted on a whiteboard. Trainer maps each to an AI solution."
                ),
            },
            {
                "activity": "First Prompt Challenge",
                "when": "Day 1 — Module 1",
                "duration": "15 minutes",
                "description": (
                    "Every participant types their first AI prompt. No guidance given. "
                    "Compare results. Discuss why some prompts worked better than others."
                ),
            },
            {
                "activity": "Best Email Competition",
                "when": "Day 1 — Module 2",
                "duration": "20 minutes",
                "description": (
                    "Teams compete to write the best vendor email using AI. "
                    "Group votes on the most professional output. Winner announced."
                ),
            },
            {
                "activity": "Role-Specific Breakouts",
                "when": "Day 2 — Modules 6 and 7",
                "duration": "45 minutes",
                "description": (
                    "Accounts, Operations, and Admin teams split into groups. "
                    "Each group works on tasks specific to their role. "
                    "Groups present their AI outputs to the full class."
                ),
            },
            {
                "activity": "Capstone AI Productivity Challenge",
                "when": "Day 2 — Final session",
                "duration": "45 minutes",
                "description": (
                    "Teams of 4 compete to complete 3 real business tasks using AI "
                    "as fast as possible. Tasks: write an email + generate a formula "
                    "+ summarise a document. Fastest team with best quality wins."
                ),
            },
            {
                "activity": "Post-Training Action Pledge",
                "when": "Day 2 — Closing",
                "duration": "10 minutes",
                "description": (
                    "Each participant writes 3 AI tasks they will use in their real "
                    "job starting next week. Cards collected by manager for follow-up."
                ),
            },
        ]

    def _trainer_guidelines(self) -> list:
        return [
            "Speak in plain language throughout — avoid AI jargon at all times",
            "Always demonstrate live on screen before asking participants to try",
            "Expect hesitation from older staff — acknowledge it and normalise it",
            "Use the 'Try it yourself first, then I will show you' approach for each exercise",
            "Have a backup exercise file ready in case of internet issues",
            "Walk around the room during exercises to help individuals",
            "Use real company examples wherever possible — avoid abstract scenarios",
            "Encourage peer help: faster learners assist slower learners",
            "Keep energy high with short stretch breaks after each 90-minute block",
            "Collect live feedback on sticky notes at end of Day 1 to adjust Day 2",
            "Do not shame anyone for slow typing or unfamiliarity — celebrate progress",
            "End each module with a 'So what does this mean for YOUR daily work?' question",
        ]
