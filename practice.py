import streamlit as st
import random

# -------------------------
# Initialize session storage
# -------------------------
if "cards" not in st.session_state:
    st.session_state.cards = []

if "quiz_index" not in st.session_state:
    st.session_state.quiz_index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "quiz_order" not in st.session_state:
    st.session_state.quiz_order = []


# -------------------------
# Functions
# -------------------------
def add_card(question, answer):
    st.session_state.cards.append({
        "question": question,
        "answer": answer
    })


def start_quiz():
    if len(st.session_state.cards) == 0:
        st.warning("No flashcards available!")
        return

    st.session_state.quiz_order = list(range(len(st.session_state.cards)))
    random.shuffle(st.session_state.quiz_order)
    st.session_state.quiz_index = 0
    st.session_state.score = 0


# -------------------------
# UI
# -------------------------
st.title("📚 FlashCard App")

menu = st.sidebar.selectbox("Menu", ["Add Card", "View Cards", "Quiz"])

# -------------------------
# Add Card
# -------------------------
if menu == "Add Card":
    st.subheader("➕ Add a Flashcard")

    q = st.text_input("Question")
    a = st.text_input("Answer")

    if st.button("Add Card"):
        if q and a:
            add_card(q, a)
            st.success("Card added!")
        else:
            st.error("Please enter both question and answer")


# -------------------------
# View Cards
# -------------------------
elif menu == "View Cards":
    st.subheader("📖 Your Flashcards")

    if len(st.session_state.cards) == 0:
        st.info("No cards yet")
    else:
        for i, card in enumerate(st.session_state.cards):
            st.write(f"**Q{i+1}:** {card['question']}")
            st.write(f"**A:** {card['answer']}")
            st.write("---")


# -------------------------
# Quiz Mode
# -------------------------
elif menu == "Quiz":
    st.subheader("🧠 Quiz Mode")

    if len(st.session_state.cards) == 0:
        st.warning("Add flashcards first!")
    else:
        if st.button("Start Quiz"):
            start_quiz()

        if st.session_state.quiz_order:
            index = st.session_state.quiz_index

            if index < len(st.session_state.quiz_order):
                card_idx = st.session_state.quiz_order[index]
                card = st.session_state.cards[card_idx]

                st.write(f"**Q:** {card['question']}")

                user_answer = st.text_input("Your answer", key=index)

                if st.button("Submit Answer"):
                    if user_answer.strip().lower() == card["answer"].strip().lower():
                        st.success("Correct!")
                        st.session_state.score += 1
                    else:
                        st.error(f"Wrong! Correct answer: {card['answer']}")

                    st.session_state.quiz_index += 1
                    st.rerun()

            else:
                st.success(f"Quiz finished! Score: {st.session_state.score}/{len(st.session_state.cards)}")