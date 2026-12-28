import streamlit as st
import numpy as np

# -----------------------------
# Page Settings
# -----------------------------
st.set_page_config(
    page_title="Tic Tac Toe",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Tic Tac Toe")
st.write("### NumPy + Streamlit")

# -----------------------------
# Create Board
# -----------------------------
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)

if "current" not in st.session_state:
    st.session_state.current = 1

if "winner" not in st.session_state:
    st.session_state.winner = None


# -----------------------------
# Check Winner
# -----------------------------
def check_winner(b):

    # Rows
    if 3 in np.sum(b, axis=1):
        return "X"

    if -3 in np.sum(b, axis=1):
        return "O"

    # Columns
    if 3 in np.sum(b, axis=0):
        return "X"

    if -3 in np.sum(b, axis=0):
        return "O"

    # Diagonal
    if np.trace(b) == 3:
        return "X"

    if np.trace(b) == -3:
        return "O"

    # Opposite diagonal
    if np.trace(np.fliplr(b)) == 3:
        return "X"

    if np.trace(np.fliplr(b)) == -3:
        return "O"

    # Draw
    if not 0 in b:
        return "Draw"

    return None


# -----------------------------
# Current Player
# -----------------------------
if st.session_state.current == 1:
    player = "X"
else:
    player = "O"


# -----------------------------
# Display Board
# -----------------------------
st.subheader(f"Player {player}'s Turn")

for r in range(3):

    cols = st.columns(3)

    for c in range(3):

        value = st.session_state.board[r, c]

        if value == 1:
            text = "❌"
        elif value == -1:
            text = "⭕"
        else:
            text = "⬜"

        if cols[c].button(
            text,
            key=f"cell_{r}_{c}",
            use_container_width=True
        ):

            # Cell already occupied
            if value != 0:
                st.warning("⚠️ This cell is already taken!")

            else:
                # Put player's value
                st.session_state.board[r, c] = st.session_state.current

                # Check result
                result = check_winner(st.session_state.board)

                if result is not None:
                    st.session_state.winner = result
                else:
                    # Change player
                    if st.session_state.current == 1:
                        st.session_state.current = -1
                    else:
                        st.session_state.current = 1

                st.rerun()


# -----------------------------
# Result
# -----------------------------
if st.session_state.winner == "X":

    st.success("🎉 Player X Wins!")

elif st.session_state.winner == "O":

    st.success("🎉 Player O Wins!")

elif st.session_state.winner == "Draw":

    st.info("🤝 Ohoo! It's a Draw!")


# -----------------------------
# Reset Game
# -----------------------------
if st.button("🔄 New Game", use_container_width=True):

    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None

    st.rerun()
