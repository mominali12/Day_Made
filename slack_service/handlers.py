from datetime import datetime

from slack_sdk.web.async_client import AsyncWebClient
from slack_bolt.context import BoltContext
from slack_bolt.context.async_context import AsyncBoltContext, AsyncSayStream, AsyncSetStatus
from slack_bolt import SayStream, SetStatus

from utils.parsing import parse_calendar_command, clean_mention
from agent_service import runner

from langchain_core.messages import AIMessage

# def register_handlers(app):

#     @app.event("message")
#     def log_message_event(body, logger):
#         logger.info(body)

#     @app.event("team_join")
#     def welcome_new_user(event, say):
#         user_id = event["user"]["id"]
#         say(f"Welcome <@{user_id}>!")

#     @app.message("hello")
#     def message_hello(message, say):
#         say(f"Hello <@{message['user']}>!")

#     @app.command("/cal")
#     def calendar_command(ack, respond, command):
#         ack()
#         parsed = parse_calendar_command(command["text"])

#         if not parsed:
#             respond("Couldn't parse date/time/location.")
#             return

#         respond(f"Got it - {parsed}")

#     @app.event("app_mention")
#     def handle_app_mention(
#         client: WebClient,
#         event: dict,
#         context: BoltContext,
#         say_stream: SayStream,
#         set_status: SetStatus,
#         ack
#     ):
#         ack()

#         if event.get("subtype") == "bot_message":
#             return

#         text = clean_mention(event.get("text", ""))
#         if not text:
#             return

#         thread_ts = event.get("thread_ts") or event["ts"]

#         set_status("is thinking...")
#         stream = say_stream(thread_ts=thread_ts)

#         try:
#             agent_response = runner.stream_agent_response(text)
#             print(f"Received agent response stream: {agent_response}")
#             seen_text = set()

#             for chunk in agent_response:
#                 if "messages" not in chunk["data"]:
#                         continue

#                 messages = chunk["data"]["messages"]
#                 print(f"total messages in chunk: {len(messages)}")

#                 for message in messages:
#                     print(f"type of message: {type(message).__name__}, content: {message.content if hasattr(message, 'content') else 'N/A'}")
#                     # Only stream AI responses
#                     if not isinstance(message, AIMessage):
#                         continue

#                     # Skip empty messages
#                     if not message.content:
#                         continue

#                     # Prevent duplicates
#                     if message.content in seen_text:
#                         continue

#                     seen_text.add(message.content)

#                     print(f"{'*'*100}")
#                     print(f"AI Message: {message.content}")
#                     print(f"{'*'*100}")

#                     stream.append(markdown_text=message.content)

#             stream.stop()

#         except Exception as e:
#             client.chat_postMessage(
#                 channel=context.channel_id,
#                 text=f":warning: Error: {e}",
#                 thread_ts=event.get("ts")
#             )

def register_async_handlers(app):

    @app.event("message")
    async def log_message_event(body, logger):
        print(f"\n\n{'x'*100}\nReceived message event: {body}\n{'x'*100}\n\n")
        logger.info(body)

    @app.event("app_mention")
    async def handle_app_mention(
        client: AsyncWebClient,
        event: dict,
        context: AsyncBoltContext,
        say_stream: AsyncSayStream,
        set_status: AsyncSetStatus,
        ack
    ):
        await ack()

        if event.get("subtype") == "bot_message":
            return

        text = clean_mention(event.get("text", ""))
        if not text:
            return

        thread_ts = event.get("thread_ts") or event["ts"]

        await set_status("is thinking...")
        stream = await say_stream(thread_ts=thread_ts)

        try:
            # print(f'\n\n\ndate and time of event: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            text = text + f"\nCurrent time is {current_time}"
            print(f"Invoking async agent with text: {text}")
            agent_response = await runner.stream_async_agent_response(text)
            seen_text = set()

            async for chunk in agent_response:
                # if "messages" not in chunk["data"]:
                #         continue

                # messages = chunk["data"]["messages"]
                data = chunk.get("data", {})
                messages = data.get("messages", [])


                for message in messages:

                    # Only stream AI responses
                    if not isinstance(message, AIMessage):
                        continue

                    # Skip empty messages
                    if not message.content:
                        continue

                    # Prevent duplicates
                    if message.content in seen_text:
                        continue

                    seen_text.add(message.content)

                    print(f"{'*'*100}")
                    print(f"AI Message: {message.content}")
                    print(f"{'*'*100}")

                    await stream.append(markdown_text=message.content)

            if hasattr(stream.stop, "__await__"):
                print(f"dir of stream.stop: {dir(stream.stop)}")
                print("Awaiting stream.stop()")
                await stream.stop()
            else:
                await stream.stop()

        except Exception as e:
            print(f"DEBUG: channel_id={context.channel_id}, thread_ts={event.get('ts')}, error={e}")
            await client.chat_postMessage(
                channel=context.channel_id,
                text=f":warning: Error: {e}",
                thread_ts=event.get("ts")
            )