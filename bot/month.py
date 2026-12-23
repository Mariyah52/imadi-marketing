"""December 2026 content: Maria's own story, teaching carousels and talking reels.

How it works: CALENDAR below names a piece of content for specific date + slot pairs.
For any slot not listed, the bot uses its normal rotation from content.py, so every
scheduled slot still posts. The format of an entry must match the slot's format in
FULL_SCHEDULE (bot/config.py).

Rules followed here:
- Only things Maria said herself. No invented numbers, prices or client names.
- ALICO may be named. The UK client and the scrap collection client stay anonymous.
- Nothing about Maria's husband's death, and nothing about where she lives.
- No faces and no children on screen. Reels use the bot's American English voices.
- In headlines, *words in asterisks* get the brand gradient.
"""

# ------------------------------------------------------------------ POSTS --
POSTS = {
    "comeback": {
        "layout": "statement", "tag": "Maria's story",
        "headline": "I went back to study after *13 years.*",
        "lead": "It was not easy. I did it anyway.",
        "caption": ("Thirteen years after I left school, I went back.\n\n"
                    "In 2024 I took admission in a Bachelor's in Public Administration. It was not easy. I was starting again after a 13-year gap, with a lot of doubt and very little certainty.\n\n"
                    "I studied for two years and finished in December.\n\n"
                    "If you are waiting for the right time to start again, this is your sign. The right time is the time you stand up and show up.\n\n"
                    "I'm Maria Aziz, founder of IMADI Tech."),
    },
    "chosen": {
        "layout": "statement", "tag": "Maria's story",
        "headline": "Chosen from *thousands* of applicants.",
        "lead": "A scholarship for AI, machine learning and deep learning at IBA.",
        "caption": ("After my studies ended, I kept hoping for one thing: a scholarship.\n\n"
                    "That hope led me to the IBA course in AI, machine learning and deep learning. Thousands of students applied, and only a small group was selected. I was one of them.\n\n"
                    "It changed how I see my work. I no longer wanted to just use technology. I wanted to build it for small businesses.\n\n"
                    "That is how IMADI Tech started."),
    },
    "first_bot": {
        "layout": "statement", "tag": "Maria's story",
        "headline": "My first bot took *28 days.*",
        "lead": "Now a bot takes me about 2.",
        "caption": ("My first bot took me 28 days.\n\n"
                    "I had learned Python and every basic I was told to learn, and I still thought, \"This is not for me.\" The fear was real.\n\n"
                    "Then I took a cold shower, got myself together, sat back down and told myself: with Allah's help, I will do it.\n\n"
                    "It worked. Today, a bot takes me about 2 days.\n\n"
                    "You do not need to feel ready. You need to sit back down."),
    },
    "learn_ai": {
        "layout": "statement", "tag": "Learn with AI",
        "headline": "Use AI to *learn,* not only to chat.",
        "lead": "You already have it on your phone.",
        "caption": ("This is the right time to learn AI and grow with it.\n\n"
                    "You already have AI on your phone. Use it to learn, not only to chat. Ask it to teach you a skill, explain a hard idea, review your work, or help you start something of your own.\n\n"
                    "Earlier generations read books and learned from great people, often with far less access than we have. We have the access. So why not grow?\n\n"
                    "Do not treat AI as a threat. Treat it as an opportunity.\n\n"
                    "Pick one skill this week and learn it with AI. Tell us what you picked."),
    },
    "washing_machine": {
        "layout": "statement", "tag": "A simple example",
        "headline": "AI is the *washing machine* of your workday.",
        "lead": "People did not stop washing clothes. They stopped washing everything by hand.",
        "caption": ("When the washing machine was invented, people did not stop washing clothes. They stopped washing everything by hand.\n\n"
                    "A machine can wash 20 clothes in the time you wash 4. It saves your time and your energy.\n\n"
                    "AI is the same. Technology keeps evolving, and we have to evolve with it. Use AI to save time and energy, then spend what you saved on things only you can do.\n\n"
                    "Train your brain, use the tools you have, and achieve what you want."),
    },
    "oxygen": {
        "layout": "statement", "tag": "Maria's story",
        "headline": "My children are my *oxygen.*",
        "lead": "I am a full-time mother and I build AI for real businesses.",
        "caption": ("My children are my oxygen.\n\n"
                    "Three years ago I was a very different Maria. I depended on my husband for everything.\n\n"
                    "Today I am a full-time mother, I work from home, and I build AI automation for real businesses. I earn for my two children and for my husband's parents too. Allah gave me this opportunity, and I do not take it lightly.\n\n"
                    "I am learning something new every day. If I can start again, so can you."),
    },
    "big_dream": {
        "layout": "statement", "tag": "Maria's story",
        "headline": "I dream *very big.*",
        "lead": "And I have been consistent every day.",
        "caption": ("My vision is very big, and I dream big.\n\n"
                    "I want to build my own home. I want to buy a really nice car for my children. I want to travel the world with my two little ones. And I want people to know me as Maria, the founder of IMADI Tech.\n\n"
                    "I have been consistent. Some days were not easy. I made it, and I am not done.\n\n"
                    "Take my story and grow. If you want to resume your education, go ahead and study hard. If you want to learn a skill, go ahead and learn it. We are in the era of AI."),
    },
    "single_mother": {
        "layout": "statement", "tag": "For every mother",
        "headline": "You are doing a *great job.*",
        "lead": "To every widowed, divorced and single mother.",
        "caption": ("To every widowed, divorced and single mother: you are doing a great job.\n\n"
                    "A mother raises her children well, even when she has to do every role alone. I am walking the same path, and I want to do the same for my children.\n\n"
                    "Learn a skill. Study. Start again. This is the era of AI, and we can do it."),
    },
    "life_is_what_you_think": {
        "layout": "statement", "tag": "Mindset",
        "headline": "Life is what you *think and feel.*",
        "lead": "Be grateful, always.",
        "caption": ("Life is what you think and what you feel.\n\n"
                    "If you feel stressed, you will live stressed. If you feel grateful, you will see the opportunities.\n\n"
                    "If you think you can do it, you will. If you think you cannot, you will stay where you are, thinking.\n\n"
                    "Be grateful to Allah, always, in every situation."),
    },
    "just_do_it": {
        "layout": "statement", "tag": "Just do it",
        "headline": "Learn. Earn. *Grow.*",
        "lead": "Do not wait. Just do it.",
        "caption": ("You do not have to follow us. If you feel we can help you in any way, we are here.\n\n"
                    "But please do not stay back. Why not do the things that are meant for you? Learn, earn, grow.\n\n"
                    "AI is creating new opportunities, and some people are building very big businesses with it. Be one of them.\n\n"
                    "Do not wait. Just do it."),
    },
    "come_talk": {
        "layout": "statement", "tag": "Free chat",
        "headline": "Want to learn AI? *Message us.*",
        "lead": "Ask Maria about her story and how she changed. The chat is free.",
        "caption": ("Much of what you need to learn is free on YouTube and Instagram. Do not waste your time waiting. Start today.\n\n"
                    "If you are a woman who wants to learn AI and grow, message us. Ask Maria about her story and how she changed. The one-on-one chat is free."),
    },
}

# -------------------------------------------------------------- CAROUSELS --
CAROUSELS = {
    "three_messages": {
        "slides": [
            {"layout": "cover", "num": "3", "headline": "messages every business should *automate*", "lead": "Swipe →"},
            {"layout": "text", "headline": "1. \"Is this *available?*\"", "lead": "The most common question. A bot answers it in seconds, any time of day."},
            {"layout": "text", "headline": "2. \"What is the *price?*\"", "lead": "Share price ranges and details automatically, then hand serious buyers to your team."},
            {"layout": "text", "headline": "3. \"Where is my *order?*\"", "lead": "Status updates without anyone typing them by hand."},
            {"layout": "cta", "headline": "Automate these three and *get hours back.*", "lead": "Message IMADI Tech on WhatsApp for a free demo."},
        ],
        "caption": "Three messages every business gets every day. Automate them and you get hours back every week. Save this and send it to a business owner you know.",
    },
    "bot_in_four_steps": {
        "slides": [
            {"layout": "cover", "headline": "How a bot gets built in *4 steps*", "lead": "Good automation starts with listening →"},
            {"layout": "text", "headline": "1. We *listen*", "lead": "For one UK client we held several meetings back to back, just to understand how their claims really worked."},
            {"layout": "text", "headline": "2. We *map the questions*", "lead": "What do customers ask? What does your team answer every day?"},
            {"layout": "text", "headline": "3. We *build and test*", "lead": "The bot runs on the WhatsApp number your customers already use."},
            {"layout": "text", "headline": "4. We *launch and improve*", "lead": "Your team sees every conversation, and we keep refining it."},
            {"layout": "cta", "headline": "Want one *for your business?*", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "How a WhatsApp bot actually gets built, in four steps. Which step would you want to see in detail?",
    },
    "ready_signs": {
        "slides": [
            {"layout": "cover", "num": "5", "headline": "signs your business is ready for a *WhatsApp bot*", "lead": "Swipe →"},
            {"layout": "list", "headline": "You may be ready if…", "items": ["Customers message you after hours", "You answer the same questions every day", "Leads are spread across different phones"]},
            {"layout": "list", "headline": "And also if…", "items": ["Quotes and follow-ups get forgotten", "You cannot see which leads were won or lost"]},
            {"layout": "cta", "headline": "Said yes to a few? *Let's talk.*", "lead": "Message IMADI Tech on WhatsApp for a free demo."},
        ],
        "caption": "Five signs it is time to automate your customer messages. How many apply to you?",
    },
    "cost_factors": {
        "slides": [
            {"layout": "cover", "headline": "What affects the *cost of a bot*", "lead": "No two businesses need the same thing →"},
            {"layout": "list", "headline": "The main factors", "items": ["How many questions it needs to handle", "Whether it connects to a sheet, dashboard or ERP", "Which channels it covers: WhatsApp, Instagram, email"]},
            {"layout": "text", "headline": "The best start is a *small pilot.*", "lead": "Automate one repeated task first, see the result, then grow."},
            {"layout": "cta", "headline": "Tell us what you *need.*", "lead": "Message IMADI Tech on WhatsApp for a free chat."},
        ],
        "caption": "What really decides the cost of a business bot, and why a small pilot is the smartest first step.",
    },
    "new_year": {
        "slides": [
            {"layout": "cover", "num": "5", "headline": "automations to *start the year* with", "lead": "Swipe →"},
            {"layout": "list", "headline": "Start here", "items": ["Instant replies to common questions", "Quotes sent automatically", "Follow-ups when a lead goes quiet"]},
            {"layout": "list", "headline": "Then add", "items": ["One dashboard for every lead", "Reminders for payments and appointments"]},
            {"layout": "cta", "headline": "Start the year *answering every customer.*", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "Five automations worth setting up in the new year. Which one would help your business most?",
    },
    "my_story": {
        "slides": [
            {"layout": "cover", "headline": "Maria's story, in *6 slides*", "lead": "Founder of IMADI Tech →"},
            {"layout": "text", "headline": "2024: back to *study*", "lead": "After a 13-year gap, I took admission in Public Administration."},
            {"layout": "text", "headline": "A scholarship for *AI*", "lead": "I joined the IBA course in AI, machine learning and deep learning."},
            {"layout": "text", "headline": "My first bot took *28 days*", "lead": "I was afraid. I sat back down and did it."},
            {"layout": "text", "headline": "Now a bot takes *about 2 days*", "lead": "I build automation for real businesses, from home, as a full-time mother."},
            {"layout": "cta", "headline": "Want to start *your* story?", "lead": "Message us on WhatsApp. The chat is free."},
        ],
        "caption": "My story in six slides. If I can start again after 13 years, so can you.",
    },
    "five_questions": {
        "slides": [
            {"layout": "cover", "num": "5", "headline": "questions customers ask every day. *Automate them.*", "lead": "Swipe →"},
            {"layout": "list", "headline": "The daily five", "items": ["Is this available?", "What is the price?", "Do you deliver to my area?", "Where is my order?", "What are your timings?"]},
            {"layout": "cta", "headline": "A bot answers *all five in seconds.*", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "If your team types the same five answers every day, a bot can do it for you.",
    },
    "washing_machine": {
        "slides": [
            {"layout": "cover", "headline": "AI is the *washing machine* of your workday", "lead": "Swipe →"},
            {"layout": "text", "headline": "People still *do laundry*", "lead": "They just stopped washing everything by hand."},
            {"layout": "text", "headline": "A machine washes *20 in the time you wash 4*", "lead": "It saves your time and your energy."},
            {"layout": "text", "headline": "AI does the *same for work*", "lead": "Replies, quotes, data entry and follow-ups, done faster."},
            {"layout": "cta", "headline": "Evolve with it. *Start today.*", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "A simple example of why AI is not the enemy: it is a machine that gives you your time back.",
    },
    "alico_story": {
        "slides": [
            {"layout": "cover", "headline": "From *2 hours to 20 minutes*", "lead": "A real client story: ALICO Enterprises →"},
            {"layout": "text", "headline": "The problem", "lead": "The owner spent 2 to 3 hours every day typing data into Excel."},
            {"layout": "text", "headline": "What we built", "lead": "Custom software shaped around his needs. Not a full ERP, and it does not need to be."},
            {"layout": "text", "headline": "The result", "lead": "The daily data entry went from about 2 hours to about 20 minutes."},
            {"layout": "cta", "headline": "Get *your hours* back.", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "Not bigger systems, just getting your hours back. That is the point of automation.",
    },
    "uk_claims_story": {
        "slides": [
            {"layout": "cover", "headline": "Scattered claims, *sorted*", "lead": "A real client story: a UK logistics company →"},
            {"layout": "text", "headline": "The problem", "lead": "Claims were scattered everywhere and slow to sort."},
            {"layout": "text", "headline": "What we did", "lead": "We listened in several online meetings, then built a claims system that puts everything in one place."},
            {"layout": "cta", "headline": "Messy process? *Let's sort it.*", "lead": "Message IMADI Tech on WhatsApp."},
        ],
        "caption": "Good automation starts with listening. This is how we turned scattered claims into one clean system.",
    },
}

# ------------------------------------------------------------------ REELS --
REELS = {
    "bot_at_2am": {
        "scenes": [
            {"headline": "This bot replied to a customer *at 2 a.m.*", "sub": ""},
            {"headline": "Your customers *do not wait* until morning.", "sub": ""},
            {"headline": "It answers questions, takes details and *saves the lead.*", "sub": ""},
            {"headline": "Want one *for your business?*", "sub": "Chat with IMADI Tech on WhatsApp."},
        ],
        "voiceover": ["This bot replied to a customer at two in the morning.",
                      "Your customers do not wait until morning.",
                      "A WhatsApp bot answers their questions, takes their details and saves the lead while you sleep.",
                      "Want one for your business? Message IMADI Tech. The link is in our bio."],
        "caption": "Your customers do not wait until morning. A WhatsApp bot answers while you sleep.",
    },
    "first_bot_28_days": {
        "scenes": [
            {"headline": "My first bot took *28 days.*", "sub": ""},
            {"headline": "I had learned Python and still thought, *\"This is not for me.\"*", "sub": ""},
            {"headline": "I sat back down and *did it.*", "sub": ""},
            {"headline": "Today a bot takes me *about 2 days.*", "sub": ""},
            {"headline": "You do not need to feel ready. *Sit back down.*", "sub": "Maria Aziz, founder of IMADI Tech"},
        ],
        "voiceover": ["My first bot took me twenty-eight days.",
                      "I had learned Python and every basic I was told to learn, and I still thought, this is not for me.",
                      "So I got myself together, sat back down, and did it.",
                      "Today, a bot takes me about two days.",
                      "You do not need to feel ready. You just need to sit back down."],
        "caption": "My first bot took 28 days. Today it takes about 2. You do not need to feel ready.",
    },
    "learn_with_ai": {
        "scenes": [
            {"headline": "You have *AI on your phone.*", "sub": ""},
            {"headline": "Use it to *learn,* not only to chat.", "sub": ""},
            {"headline": "Ask it to *teach you a skill.*", "sub": ""},
            {"headline": "Pick one skill *this week.*", "sub": "Learn. Earn. Grow."},
        ],
        "voiceover": ["You already have AI on your phone.",
                      "Use it to learn, not only to chat.",
                      "Ask it to teach you a skill, explain a hard idea, or review your work.",
                      "Pick one skill this week and learn it with AI. Learn, earn, grow."],
        "caption": "Use AI to learn, not only to chat. Pick one skill this week.",
    },
    "washing_machine": {
        "scenes": [
            {"headline": "When the *washing machine* arrived…", "sub": ""},
            {"headline": "People did not stop washing clothes.", "sub": "They stopped washing everything by hand."},
            {"headline": "It washes *20 in the time you wash 4.*", "sub": ""},
            {"headline": "AI is the same. *Evolve with it.*", "sub": ""},
        ],
        "voiceover": ["When the washing machine was invented, people did not stop washing clothes.",
                      "They just stopped washing everything by hand.",
                      "A machine can wash twenty clothes in the time you wash four.",
                      "AI is the same. It saves your time and your energy. Evolve with it."],
        "caption": "A simple example of why AI is an opportunity, not a threat.",
    },
    "comeback": {
        "scenes": [
            {"headline": "I went back to study after *13 years.*", "sub": ""},
            {"headline": "It was not easy.", "sub": ""},
            {"headline": "Two years later, I *finished.*", "sub": ""},
            {"headline": "If you are waiting for the right time, *this is your sign.*", "sub": "Maria Aziz, founder of IMADI Tech"},
        ],
        "voiceover": ["I went back to study after thirteen years.",
                      "It was not easy.",
                      "Two years later, I finished.",
                      "If you are waiting for the right time to start again, this is your sign."],
        "caption": "Thirteen years later, I went back to study. If you are waiting for the right time, this is your sign.",
    },
    "just_do_it": {
        "scenes": [
            {"headline": "Why stay back?", "sub": ""},
            {"headline": "Why not do the things *meant for you?*", "sub": ""},
            {"headline": "*Learn.* Earn. Grow.", "sub": ""},
            {"headline": "Do not wait. *Just do it.*", "sub": "IMADI Tech"},
        ],
        "voiceover": ["Why stay back?",
                      "Why not do the things that are meant for you?",
                      "Learn. Earn. Grow.",
                      "Do not wait. Just do it."],
        "caption": "Learn. Earn. Grow. Do not wait. Just do it.",
    },
}

# --------------------------------------------------------------- CALENDAR --
# (date, slot) -> (format, key). Slots not listed here use the normal rotation.
CALENDAR = {
    # Week of Dec 4: story starts on Friday, after Maria has reviewed the samples.
    ("2026-12-04", "morning"): ("post", "comeback"),
    ("2026-12-04", "afternoon"): ("carousel", "three_messages"),
    ("2026-12-04", "evening"): ("reel", "bot_at_2am"),
    ("2026-12-05", "morning"): ("post", "chosen"),
    ("2026-12-07", "morning"): ("carousel", "bot_in_four_steps"),
    ("2026-12-07", "afternoon"): ("reel", "first_bot_28_days"),
    ("2026-12-07", "evening"): ("post", "first_bot"),
    ("2026-12-08", "evening"): ("carousel", "five_questions"),
    ("2026-12-09", "morning"): ("reel", "washing_machine"),
    ("2026-12-09", "evening"): ("post", "washing_machine"),
    ("2026-12-10", "morning"): ("carousel", "alico_story"),
    ("2026-12-11", "morning"): ("post", "learn_ai"),
    ("2026-12-11", "afternoon"): ("carousel", "washing_machine"),
    ("2026-12-11", "evening"): ("reel", "learn_with_ai"),
    ("2026-12-12", "morning"): ("post", "oxygen"),
    ("2026-12-14", "morning"): ("carousel", "ready_signs"),
    ("2026-12-14", "afternoon"): ("reel", "comeback"),
    ("2026-12-15", "morning"): ("post", "big_dream"),
    ("2026-12-15", "evening"): ("carousel", "my_story"),
    ("2026-12-16", "morning"): ("reel", "bot_at_2am"),
    ("2026-12-17", "morning"): ("carousel", "uk_claims_story"),
    ("2026-12-18", "morning"): ("post", "single_mother"),
    ("2026-12-18", "afternoon"): ("carousel", "cost_factors"),
    ("2026-12-18", "evening"): ("reel", "just_do_it"),
    ("2026-12-19", "morning"): ("post", "chosen"),
    ("2026-12-21", "afternoon"): ("reel", "first_bot_28_days"),
    ("2026-12-21", "evening"): ("post", "life_is_what_you_think"),
    ("2026-12-22", "evening"): ("carousel", "three_messages"),
    ("2026-12-23", "evening"): ("post", "learn_ai"),
    ("2026-12-24", "morning"): ("carousel", "my_story"),
    ("2026-12-25", "morning"): ("post", "come_talk"),
    ("2026-12-26", "morning"): ("post", "single_mother"),
    ("2026-12-28", "morning"): ("carousel", "five_questions"),
    ("2026-12-28", "evening"): ("post", "just_do_it"),
    ("2026-12-29", "evening"): ("carousel", "washing_machine"),
    ("2026-12-30", "morning"): ("reel", "learn_with_ai"),
    ("2026-12-31", "morning"): ("carousel", "alico_story"),
    ("2026-12-31", "evening"): ("reel", "comeback"),
    ("2027-01-01", "morning"): ("post", "big_dream"),
    ("2027-01-01", "afternoon"): ("carousel", "new_year"),
    ("2027-01-01", "evening"): ("reel", "just_do_it"),
}

_BANK = {"post": POSTS, "carousel": CAROUSELS, "reel": REELS}


# The automation series takes over its slots.
from . import automation
CALENDAR.update(automation.CALENDAR)
POSTS.update(automation.POSTS)
CAROUSELS.update(automation.CAROUSELS)


def lookup(date_iso: str, slot: str, fmt: str):
    """The planned item for this slot, or None to use the normal rotation."""
    entry = CALENDAR.get((date_iso, slot))
    if not entry or entry[0] != fmt:
        return None
    return _BANK[fmt][entry[1]]
