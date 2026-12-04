
import os
import gradio as gr

# NEXVOR logo
LOGO_PATH = "NEXVOR Cybersecurity Shield Poster.png"

# Job offer warning checker
def check_offer(message):
    if not message or not message.strip():
        return "Please enter a job offer message."

    warning_words = [
        "registration fee",
        "processing fee",
        "pay money",
        "guaranteed job",
        "send bank details",
        "pay for training"
    ]

    found = [
        word for word in warning_words
        if word in message.lower()
    ]

    matched = ", ".join(found) if found else "None"

    if len(found) >= 2:
        return (
            "🔴 HIGH RISK — Multiple warning signs found.\n"
            f"Matched words: {matched}\n\n"
            "Please verify the offer independently."
        )

    elif len(found) == 1:
        return (
            "🟠 MEDIUM RISK — A warning sign was found.\n"
            f"Matched words: {matched}\n\n"
            "Please verify the offer independently."
        )

    else:
        return (
            "🟢 NO LISTED WARNING SIGNS — "
            "Verify independently.\n"
            "Matched words: None\n\n"
            "This result does not guarantee that the offer is genuine."
        )


# Page design
css = """
.gradio-container {
    max-width: 900px !important;
    margin: auto !important;
}

#main-title {
    text-align: center;
    color: #16a6d8;
}

#subtitle {
    text-align: center;
}
"""

# Google Search Console verification
google_verification = """
<meta name="google-site-verification"
content="E_bRXMqd3ynZxgKUa5uh8wK7NYxWU5zUuFymFaGhq0M" />
"""

# App layout
with gr.Blocks() as demo:

    if os.path.exists(LOGO_PATH):
        gr.Image(
            value=LOGO_PATH,
            show_label=False,
            height=180,
            interactive=False
        )

    gr.Markdown(
        "# NEXVOR SECURITY",
        elem_id="main-title"
    )

    gr.Markdown(
        "### AI-Based Job Offer Warning Checker",
        elem_id="subtitle"
    )

    gr.Markdown(
        "Enter a job offer message below to check for "
        "common warning signs."
    )

    message_input = gr.Textbox(
        label="Job Offer Message",
        placeholder="Paste your job offer message here...",
        lines=6
    )

    check_button = gr.Button(
        "Check Job Offer",
        variant="primary"
    )

    result_output = gr.Textbox(
        label="Analysis Result",
        lines=5,
        interactive=False
    )

    check_button.click(
        fn=check_offer,
        inputs=message_input,
        outputs=result_output
    )

    gr.Markdown(
        "---\n"
        "NEXVOR SECURITY | Always verify job offers independently."
    )


# Start the app
      "---\n"
        "NEXVOR SECURITY | Always verify job offers independently."
    )


# Start the app
if __name__ == "__main__":
    import os

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        theme=gr.themes.Soft(),
        css=css,
        head='<meta name="google-site-verification" content="E_bRXMqd3ynZxgKUa5uh8wK7NYxWU5zUuFymFaGhq0M">'
    )
