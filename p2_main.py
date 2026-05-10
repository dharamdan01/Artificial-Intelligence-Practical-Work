import chainlit as cl

@cl.on_message
async def main(message: cl.Message):
    response = f"Dharam Dan | Received: {message.content}"
    await cl.Message(content=response).send()
