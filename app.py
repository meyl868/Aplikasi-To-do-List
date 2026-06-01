# app.py - Aplikasi To-Do List dengan Array

import streamlit as st

st.set_page_config(page_title="To-Do List", layout="wide")
st.title("📋 To-Do List App")

# Inisialisasi session state (array)
if 'todos' not in st.session_state:
    st.session_state.todos = []

# Form untuk menambah tugas
with st.form("add_todo"):
    new_todo = st.text_input("Tugas Baru:")
    
    col1, col2 = st.columns(2)

    with col1:
        priority = st.selectbox(
            "Prioritas",
            ["Rendah", "Sedang", "Tinggi"]
        )

    with col2:
        submitted = st.form_submit_button("➕ Tambah")

    if submitted and new_todo:
        st.session_state.todos.append({
            "task": new_todo,
            "priority": priority,
            "done": False
        })

        st.success(f"Tugas '{new_todo}' ditambahkan!")
        st.rerun()

# Search
search = st.text_input("🔍 Cari Tugas")

# Filter
filter_status = st.selectbox(
    "Filter Tugas",
    ["Semua", "Selesai", "Belum Selesai"]
)

# Filter data
filtered_todos = []

for todo in st.session_state.todos:

    # Search
    if search:
        if search.lower() not in todo["task"].lower():
            continue

    # Filter status
    if filter_status == "Selesai" and not todo["done"]:
        continue

    if filter_status == "Belum Selesai" and todo["done"]:
        continue

    filtered_todos.append(todo)

# Menampilkan daftar tugas
st.subheader("📝 Daftar Tugas")

for i, todo in enumerate(st.session_state.todos):

    # Search
    if search:
        if search.lower() not in todo["task"].lower():
            continue

    # Filter
    if filter_status == "Selesai" and not todo["done"]:
        continue

    if filter_status == "Belum Selesai" and todo["done"]:
        continue

    col1, col2, col3, col4 = st.columns([0.05, 0.5, 0.2, 0.15])

    with col1:
        st.write(f"{i+1}.")

    with col2:
        if todo["done"]:
            st.markdown(f"~~{todo['task']}~~")
        else:
            st.write(todo["task"])

    with col3:
        st.write(f"⭐ {todo['priority']}")

    with col4:

        if st.button("✅", key=f"done_{i}"):
            st.session_state.todos[i]["done"] = not st.session_state.todos[i]["done"]
            st.rerun()

        if st.button("🗑", key=f"del_{i}"):
            st.session_state.todos.pop(i)
            st.rerun()

# Statistik
st.sidebar.header("📊 Statistik")

total_tugas = len(st.session_state.todos)
selesai = sum(
    1 for t in st.session_state.todos
    if t["done"]
)

belum = total_tugas - selesai

st.sidebar.metric("Total Tugas", total_tugas)
st.sidebar.metric("Selesai", selesai)
st.sidebar.metric("Belum Selesai", belum)

# Progress Bar
if total_tugas > 0:
    progress = selesai / total_tugas

    st.sidebar.subheader("🎯 Progress")
    st.sidebar.progress(progress)

    st.sidebar.write(
        f"{progress * 100:.0f}% tugas selesai"
    )