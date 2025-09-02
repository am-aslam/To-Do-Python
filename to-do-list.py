import streamlit as st

st.title("📝 To-Do List App")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add new task
new_task = st.text_input("Add a new task", key="input_task")
if st.button("Add Task") and new_task:
    st.session_state.tasks.append({"task": new_task, "done": False})

# Display tasks with checkboxes
for idx, task in enumerate(st.session_state.tasks):
    checked = st.checkbox(task["task"], value=task["done"], key=idx)
    st.session_state.tasks[idx]["done"] = checked

# Remove completed tasks
if st.button("Remove Completed Tasks"):
    st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
