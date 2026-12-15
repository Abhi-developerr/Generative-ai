
import json
import streamlit as st

from rag import (
    build_index,
    ask_question,
    summarize_video
)


# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="YouTube AI Chatbot",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 YouTube AI Chatbot")

st.caption(
    "Chat with YouTube videos using LangChain and RAG"
)


# 2. INITIALIZE SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "video_id" not in st.session_state:
    st.session_state.video_id = None

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "summary" not in st.session_state:
    st.session_state.summary = None


# 3. SIDEBAR

with st.sidebar:

    st.header("Video Settings")

    url = st.text_input(
        "Enter YouTube URL or video ID"
    )

    transcript_file = st.file_uploader(
        "Optional authorized transcript JSON",
        type=["json"]
    )

    st.caption(
        "Only process videos and transcripts "
        "you are permitted to use."
    )

    if st.button("Process Video"):

        if not url.strip():

            st.warning("Please enter a YouTube URL.")

        else:

            try:

                with st.spinner("Processing transcript..."):

                    transcript = None

                    if transcript_file is not None:

                        transcript = json.loads(
                            transcript_file.getvalue()
                        )

                    video_id, retriever, chunks = build_index(
                        url,
                        transcript=transcript
                    )

                    st.session_state.video_id = video_id

                    st.session_state.retriever = retriever

                    st.session_state.chunks = chunks

                    st.session_state.messages = []

                    st.session_state.summary = None

                st.success("Video processed successfully!")

            except Exception as error:

                st.error(
                    "Video processing failed. "
                    "Check the URL, available captions "
                    "and API configuration."
                )

                st.caption(
                    f"{type(error).__name__}: {error}"
                )


    if st.session_state.video_id:

        st.video(
            "https://www.youtube.com/watch?v="
            + st.session_state.video_id
        )

        st.metric(
            "Indexed chunks",
            len(st.session_state.chunks)
        )


    if st.button("Clear Chat"):

        st.session_state.messages = []


    if st.button(
        "Summarize Video",
        disabled=not bool(st.session_state.chunks)
    ):

        try:

            with st.spinner("Summarizing transcript..."):

                st.session_state.summary = summarize_video(
                    st.session_state.chunks
                )

        except Exception as error:

            st.error("Video summarization failed.")
            st.caption(f"{type(error).__name__}: {error}")


# 4. DISPLAY VIDEO SUMMARY

if st.session_state.summary:

    with st.expander("Video Summary", expanded=True):

        st.write(st.session_state.summary)


# 5. DISPLAY SOURCES

def display_sources(sources):

    if not sources:
        return

    with st.expander("Retrieved Video Sources"):

        for source in sources:

            st.markdown(

                f"[{source['number']}] "
                f"[Watch from {source['timestamp']}]"
                f"({source['url']})"

            )

            st.write(source["text"])

            st.divider()


# 6. DISPLAY PREVIOUS MESSAGES

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        display_sources(
            message.get("sources", [])
        )


# 7. ACCEPT USER QUESTION

question = st.chat_input(

    "Ask anything about the video...",

    disabled=st.session_state.retriever is None

)


# 8. EXECUTE RAG PIPELINE

if question:

    history = list(st.session_state.messages)

    with st.chat_message("user"):

        st.write(question)

    st.session_state.messages.append({

        "role": "user",

        "content": question

    })


    with st.chat_message("assistant"):

        try:

            with st.spinner("Finding relevant information..."):

                answer, sources = ask_question(

                    question,

                    st.session_state.retriever,

                    history

                )

            st.write(answer)

            display_sources(sources)

            st.session_state.messages.append({

                "role": "assistant",

                "content": answer,

                "sources": sources

            })

        except Exception as error:

            st.error(
                "Could not generate an answer. "
                "Please check your API configuration "
                "and try again."
            )
            st.caption(f"{type(error).__name__}: {error}")
