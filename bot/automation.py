"""Posts and carousels that go with the five automation reels in clips/ready/.
CALENDAR entries here take over those date + slot pairs (see month.lookup)."""

TAGS = "#BusinessAutomation #AIAutomation #EmailAutomation #SmallBusiness #IMADITech"
DM = "Message IMADI Tech on WhatsApp."


def _car(cover, slides, cta, caption):
    return {"tags": TAGS, "caption": caption,
            "slides": [{"layout": "cover", "headline": cover, "lead": "Swipe →", "mascot": "sad"},
                       *({**s, "mascot": "talk"} for s in slides),
                       {"layout": "cta", "headline": cta, "lead": DM, "mascot": "happy"}]}


def _t(headline, lead):
    return {"layout": "text", "headline": headline, "lead": lead}


def _post(layout, tag, headline, caption, **kw):
    return {"layout": layout, "tag": tag, "headline": headline, "caption": caption, "tags": TAGS, "mascot": "happy", **kw}


CAROUSELS = {
    "auto_journey": _car("One enquiry, *no copy-paste*", [
        _t("1. Your website *form*", "A visitor fills in their name, email and what they need."),
        _t("2. Your *Google Sheet*", "The enquiry is added as a new row."),
        _t("3. The *first email*", "The customer gets a reply and you get an alert."),
        _t("4. The *follow-up*", "It goes out on schedule and stops when they reply."),
    ], "Want this *in your business?*",
        "Follow one enquiry from the website form to the sheet, the inbox and the follow-up. Save this for later."),
    "auto_website": _car("A website that *works for you*", [
        _t("A clear *offer*", "Say what you do and who it is for, at the top of the page."),
        _t("A short *form*", "Ask only what you need to answer them."),
        _t("An instant *reply*", "Let the visitor know their message arrived."),
        _t("A saved *record*", "Every enquiry goes into a sheet you can check."),
    ], "Does your website *bring enquiries?*",
        "A good looking website is a start. These four things help it bring you enquiries."),
    "auto_sheet": _car("Stop typing leads *by hand*", [
        {"layout": "list", "headline": "Save for each lead", "items": ["Name and contact", "What they need", "Date and time", "Status"]},
        _t("Let the form *fill the sheet*", "Each new enquiry adds its own row."),
        _t("Skip the *duplicates*", "The same person sending twice is counted once."),
    ], "Want your leads *in one sheet?*",
        "Your leads do not need to be copied by hand. Let each one add itself to a Google Sheet."),
    "auto_email": _car("Emails that *send themselves*", [
        _t("The *first reply*", "Sent as soon as the enquiry arrives."),
        _t("An alert *for you*", "So you know who wrote and what they need."),
        _t("Follow-ups *on schedule*", "For example, after 3 days and again after 7."),
        _t("It *stops* on reply", "Once they answer, the automatic messages end."),
    ], "Which email do you *type every day?*",
        "Email automation in four parts. Which one would save you the most time?"),
    "auto_agent": _car("Which lead should you *call first?*", [
        _t("The agent *reads*", "It looks at what each person wrote."),
        _t("It *sorts*", "Urgent buyers are marked so you see them first."),
        _t("You *decide*", "You still make the call and close the sale."),
    ], "Let your team start with the *right lead.*",
        "An AI agent can read new enquiries and sort them, so you know where to start."),
}

POSTS = {
    "auto_journey": _post("statement", "AI automation", "Your website, sheet and email *can work together.*",
                          "One enquiry can be saved, answered and followed up without copy-paste.",
                          lead="One enquiry. No copy-paste."),
    "auto_website": _post("mythfact", "Myth vs fact", "Website *done?*",
                          "Your website can do more than introduce you. It can collect enquiries and save them.",
                          myth="Once the website looks good, the job is finished.",
                          fact="A useful website also collects enquiries, confirms them and saves them."),
    "auto_sheet": _post("checklist", "Quick check", "Still doing this *by hand?*",
                        "If you ticked even one, that task can be automated.",
                        items=["Copying form messages into a sheet", "Typing the same reply email", "Remembering who to follow up"]),
    "auto_email": _post("statement", "Email automation", "Reply first. *Follow up on time.*",
                        "Set the first reply and the follow-ups once, and let them run on schedule.",
                        lead="And stop automatically when the customer answers."),
    "auto_agent": _post("statement", "AI agents", "Meet the helper that *sorts your leads.*",
                        "An AI agent reads new enquiries and puts the urgent ones in front of you.",
                        lead="It reads and sorts. You decide."),
}

CALENDAR = {
    ("2026-12-24", "morning"): ("carousel", "auto_journey"),
    ("2026-12-25", "morning"): ("post", "auto_journey"),
    ("2026-12-25", "afternoon"): ("carousel", "auto_website"),
    ("2026-12-26", "morning"): ("post", "auto_website"),
    ("2026-12-28", "morning"): ("carousel", "auto_sheet"),
    ("2026-12-28", "evening"): ("post", "auto_sheet"),
    ("2026-12-29", "morning"): ("post", "auto_email"),
    ("2026-12-29", "evening"): ("carousel", "auto_email"),
    ("2026-12-30", "evening"): ("post", "auto_agent"),
    ("2026-12-31", "morning"): ("carousel", "auto_agent"),
}
