"""Rules of the "Which AI tool?" quiz (/which-ai-tool.html).

How it works (keep it honest):
- Each job lists candidate tools in the SAME ORDER as the picks of the matching guide on this site
  (the guide is the source of truth; `guide` = its slug). The first candidate starts with the most points.
- Bonus rules below adjust the order from the visitor's answers (budget, languages, volume, team).
  They are written from the tools' cards on this site ("best_for" / "free" fields and pick bodies).
- Affiliate status is NEVER an input: the rules don't know which links pay a commission.
- Reasons shown to the visitor are the sentences in `why` (one per tool and job) plus the bonus reasons.
When a guide's picks change, update the matching job here.
"""

QUESTIONS = [
    ("job", "What do you need an AI tool for?", [
        ("voiceover", "A voiceover or narration from a script"),
        ("presenter", "A video with a presenter on screen, without filming"),
        ("faceless", "A faceless video generated from an idea or prompt"),
        ("edit", "Editing a podcast or video I recorded"),
        ("meetings", "Notes and summaries of my online meetings"),
        ("transcribe", "Transcribing interviews or recorded files"),
        ("translate", "Translating or dubbing videos into other languages"),
        ("writing", "Writing marketing copy, emails or posts"),
        ("listen", "Listening to articles, PDFs or documents"),
    ]),
    ("budget", "What's your budget?", [
        ("free", "Free only, for now"),
        ("small", "A small monthly plan is fine"),
        ("team", "We can pay for a team or business plan"),
    ]),
    ("lang", "Which languages do you work in?", [
        ("en", "Mostly English"),
        ("multi", "Several languages, or not English"),
    ]),
    ("volume", "How often will you use it?", [
        ("light", "Now and then"),
        ("regular", "Every week"),
        ("heavy", "Every day, or at scale"),
    ]),
    ("team", "Who will use it?", [
        ("solo", "Just me"),
        ("team", "A team that shares the work"),
    ]),
]

# job -> guide slug + candidates in the guide's order, with the base reason taken from our cards.
JOBS = {
    "voiceover": {"guide": "best-ai-voice-generators", "tools": [
        ("ElevenLabs", "Our top voice pick: the most natural voices, instant cloning from the first paid plan and dubbing."),
        ("Murf AI", "A voiceover studio that syncs narration with slides and video, with word-level control of pronunciation."),
        ("WellSaid", "Licensed voices, a shared pronunciation library and an approval workflow for teams."),
    ]},
    "presenter": {"guide": "best-ai-video-generators", "tools": [
        ("Synthesia", "Built for training, onboarding and company videos presented by an AI avatar, with a free Basic plan."),
        ("HeyGen", "Our pick for creators: personal avatars and social-ready videos, with a limited free plan."),
        ("Colossyan", "Made for training with quizzes, branching and LMS tracking, with a free Starter plan."),
    ]},
    "faceless": {"guide": "best-ai-video-generators", "tools": [
        ("InVideo AI", "Drafts a full video from one prompt: script, stock footage, voiceover, subtitles and music."),
        ("Pictory", "Turns scripts, articles, slides or podcasts into videos; a 14-day free trial, per Pictory."),
        ("ElevenLabs", "Add a signature AI voice to a faceless channel; our pick for voiceovers."),
    ]},
    "edit": {"guide": "best-ai-tools-for-podcasters", "tools": [
        ("Descript", "Edit audio and video by editing the transcript, with filler-word removal and Studio Sound."),
        ("Riverside", "Studio-quality remote recording with separate tracks for each guest, then editing."),
        ("Async", "Recording, cleanup, editing and hosting under one roof, with a limited free plan."),
    ]},
    "meetings": {"guide": "best-ai-meeting-note-takers", "tools": [
        ("Fathom", "Our best free option: generous free plan with unlimited recordings, per Fathom."),
        ("Fireflies.ai", "Searchable calls and notes pushed into your CRM and project tools; strong for sales teams."),
        ("tl;dv", "Our pick for multilingual teams, with clips of key moments and a free plan."),
        ("Otter.ai", "Live transcription and captions for lectures, interviews and meetings."),
    ]},
    "transcribe": {"guide": "best-ai-transcription-software-for-interviews", "tools": [
        ("Sonix", "Clean, searchable transcripts of uploaded recordings; a free 30-minute trial, no card."),
        ("Happy Scribe", "Our pick for interviews that must be quoted exactly, or recorded in less common languages."),
        ("Fireflies.ai", "A free-forever plan for interviews held on Zoom, Meet or Teams, plus uploads."),
        ("Notta", "Transcription plus translation for multilingual users, with a free monthly allowance."),
    ]},
    "translate": {"guide": "best-ai-video-translation-tools", "tools": [
        ("HeyGen", "Our top translation pick: the new language with matching lip movements."),
        ("ElevenLabs", "The best voice quality for dubbing narrated videos and podcasts."),
        ("Rask AI", "Fine control: correct the transcript, timing and voice before export."),
        ("Synthesia", "Localizes training and company videos; dubbing is on all plans."),
    ]},
    "writing": {"guide": "best-ai-writing-tools", "tools": [
        ("Rytr", "Our small-budget pick: short-form drafts with a free plan of 10,000 characters a month."),
        ("Jasper", "Brand-consistent content for marketing teams."),
        ("Grammarly", "Everyday writing help in emails and documents, wherever you type, with a free plan."),
        ("Copy.ai", "Automates sales and go-to-market content workflows."),
    ]},
    "listen": {"guide": "best-ai-voice-generators", "tools": [
        ("Speechify", "Reads web pages, PDFs and books aloud, with apps on every device and a free version."),
    ]},
}

# Bonus rules: (job or "*", tool, answer key, answer value, points, reason). Written from our tool cards.
BONUSES = [
    ("voiceover", "ElevenLabs", "lang", "multi", 2, "Many languages and dubbing in the same tool."),
    ("voiceover", "ElevenLabs", "budget", "free", 1, "Free plan to test (no commercial licence on Free)."),
    ("voiceover", "Murf AI", "team", "team", 2, "Collaboration features for teams producing training."),
    ("voiceover", "WellSaid", "team", "team", 2, "Approval workflow and shared pronunciations for teams."),
    ("voiceover", "WellSaid", "budget", "free", -3, None),
    ("voiceover", "WellSaid", "volume", "heavy", 1, "Designed for consistent voiceovers at volume."),
    ("voiceover", "WellSaid", "team", "solo", -3, None),
    ("voiceover", "Murf AI", "team", "solo", 0, None),
    ("presenter", "Synthesia", "team", "team", 2, "Workspaces and company features for teams."),
    ("presenter", "Synthesia", "lang", "multi", 2, "Built to publish one message in many languages."),
    ("presenter", "HeyGen", "team", "solo", 2, "Fits a solo creator who wants their own avatar."),
    ("presenter", "Colossyan", "volume", "heavy", 1, None),
    ("faceless", "ElevenLabs", "volume", "heavy", 1, None),
    ("edit", "Async", "budget", "free", 2, "A limited free plan to start."),
    ("edit", "Riverside", "team", "team", 1, "Remote guests on separate tracks."),
    ("meetings", "Fathom", "budget", "free", 3, "Free plan with unlimited recordings, per Fathom."),
    ("meetings", "Fathom", "team", "team", -1, None),
    ("meetings", "Fireflies.ai", "team", "team", 2, "Shares notes with your CRM and project tools."),
    ("meetings", "Fireflies.ai", "volume", "heavy", 1, "Every call searchable in one place."),
    ("meetings", "tl;dv", "lang", "multi", 3, "Our pick for teams meeting in several languages."),
    ("meetings", "Otter.ai", "lang", "multi", -2, None),
    ("transcribe", "Happy Scribe", "lang", "multi", 2, "Strong on less common languages."),
    ("transcribe", "Notta", "lang", "multi", 2, "Transcribes and translates."),
    ("transcribe", "Fireflies.ai", "budget", "free", 2, "Free-forever plan, per Fireflies."),
    ("transcribe", "Notta", "budget", "free", 1, "Free monthly minutes, per Notta."),
    ("translate", "Synthesia", "team", "team", 2, "For training and HR teams localizing courses."),
    ("translate", "HeyGen", "team", "solo", 1, None),
    ("writing", "Rytr", "budget", "free", 2, "Free plan with a monthly character limit."),
    ("writing", "Rytr", "team", "solo", 1, None),
    ("writing", "Jasper", "team", "team", 3, "Brand voice shared across a marketing team."),
    ("writing", "Jasper", "budget", "free", -3, None),
    ("writing", "Copy.ai", "team", "team", 1, None),
    ("writing", "Grammarly", "volume", "light", 1, None),
]
