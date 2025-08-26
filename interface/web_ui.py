import gradio as gr

def launch_ui(orchestrator):
    """Launches a Gradio web UI for chatting with the orchestrator."""

    def chat_fn(message, history=None):
        response = orchestrator.handle(message)
        return response

    with gr.Blocks() as demo:
        chat_interface = gr.ChatInterface(fn=chat_fn)
    
    demo.launch(server_name="0.0.0.0", server_port=7860)
