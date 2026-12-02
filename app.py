import gradio as gr

def check_offer(message):
    warning_words = [
        "urgent payment",
        "limited time offer",
        "no interview required",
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

    if len(found) >= 3:
        return (
            "🔴 HIGH RISK — Multiple warning signs found.\n"
            f"Matched words: {matched}"
        )

    elif len(found) >= 1:
        return (
            "🟠 MEDIUM RISK — Warning signs found.\n"
            f"Matched words: {matched}"
        )

    else:
        return (
            "🟢 NO LISTED WARNING SIGNS — Verify independently.\n"
            f"Matched words: {matched}"
        )


css = """
.gradio-container {
    background: linear-gradient(135deg, #071126, #151044);
    color: white;
}
#main-title {
    text-align: center;
    color: #55d9ff;
}
#subtitle {
    text-align: center;
    color: #c5d5f5;
}
#check-btn {
    background: #087cf0;
    color: white;
    border: none;
}
"""

with gr.Blocks() as demo:
    css=css,
    theme=gr.themes.Soft()
) as demo:

    gr.Image(
        value="NEXVOR Cybersecurity Shield Poster.png",  
        show_label=False,
        container=False,
        height=260
    )

    gr.Markdown(
        "# 🛡️ NEXVOR SECURITY",
        elem_id="main-title"
    )

    gr.Markdown(
        "### Detect • Protect • Empower",
        elem_id="subtitle"
    )

    gr.Markdown("## Job Scam Detection System")
    gr.Markdown("""
### About NEXVOR
NEXVOR SECURITY helps users identify
potentially suspicious job offers.

Our goal is to promote safer job searching
through technology and awareness.
""")

    message = gr.Textbox(
        lines=5,
        label="Enter Job Offer Message",
        placeholder="Paste the job offer message here..."
    )

    check_btn = gr.Button(
        "CHECK JOB OFFER",
        elem_id="check-btn"
    )

    result = gr.Textbox(
        label="NEXVOR Security Result"
    )

    check_btn.click(
        fn=check_offer,
        inputs=message,
        outputs=result
    )

    gr.Markdown("---")
    gr.Markdown("### ⚠️ Disclaimer")

    gr.Markdown(
        "NEXVOR is a keyword-based job offer screening prototype. "
        "It may not detect every scam. Always verify job offers "
        "through official company sources. A low-risk result does "
        "not guarantee that a job offer is genuine."
    )

    gr.Markdown(
        "© 2026 NEXVOR SECURITY | Detect • Protect • Empower"
    )

import os
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860)),
    css=css,
    theme=gr.themes.Soft(),
    head='<meta name="google-site-verification" content="E_bRXMqd3ynZxgKUa5uh8wK7NYxWU5zUuFymFaGhq0M" />'
)
     
    
