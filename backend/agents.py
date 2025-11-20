from dotenv import load_dotenv

from livekit import agents
from livekit.agents import (
    AgentSession,
    JobContext,
    WorkerOptions,
    cli,
    llm
)
from livekit.plugins import openai
from api import Assistant
from prompts import WELCOME_MESSAGE, LOOKUP_VIN_MESSAGE
load_dotenv(".env")

async def entryPoint(ctx: JobContext):

    model = openai.realtime.RealtimeModel(
        voice="shimmer", 
        temperature=0.8,
        modalities=["audio", "text"]
    )

    session = AgentSession(
        llm = model
    )

    await session.start(
        room=ctx.room,
        agent=Assistant()
    )

    await session.generate_reply(
        instructions=WELCOME_MESSAGE
    )

    @session.on("user_speech_committed")
    def on_user_speech_committed(msg : llm.ChatMessage):
        if isinstance(msg.content, list):
            msg.content = "\n".join("[image]" if isinstance(x,llm.ChatImage) else x for x in msg)
        
        if Assistant.has_car():
            handle_query(msg)
        else:
            find_profile(msg)

    
    def find_profile(msg: llm.ChatMessage):
        session.conversation.item.create(
            llm.ChatMessage(
                role="system",
                content=LOOKUP_VIN_MESSAGE(msg)
            )
        )
        session.response.create()

    def handle_query(msg: llm.ChatMessage):
        session.conversation.item.create(
            llm.ChatMessage(
                role="user",
                content=msg.content
            )
        )
        session.response.create()

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entryPoint))