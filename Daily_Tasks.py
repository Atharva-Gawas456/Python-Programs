import streamlit as st
from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont
import io
import base64
from datetime import datetime
import pandas as pd

# Initialize tasks list in session state
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

def add_task(new_task, priority):
    if new_task:  # Only add if not empty
        st.session_state.tasks.append({
            "name": new_task,
            "priority": priority,
            "completed": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

def toggle_task_completion(index):
    st.session_state.tasks[index]["completed"] = not st.session_state.tasks[index]["completed"]

def remove_completed_tasks():
    st.session_state.tasks = [task for task in st.session_state.tasks if not task["completed"]]
    st.rerun()

def clear_all_tasks():
    st.session_state.tasks = []
    st.rerun()

def generate_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Daily Task Manager", ln=1, align='C')
    pdf.set_font("Arial", '', 10)
    pdf.cell(200, 10, txt=f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=1, align='C')
    pdf.ln(10)
    
    # Column headers
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(10, 10, txt="#", border=1)
    pdf.cell(100, 10, txt="Task", border=1)
    pdf.cell(30, 10, txt="Priority", border=1)
    pdf.cell(20, 10, txt="Status", border=1)
    pdf.cell(30, 10, txt="Created", border=1, ln=1)
    pdf.set_font("Arial", '', 10)
    
    for i, task in enumerate(st.session_state.tasks, 1):
        status = "✓" if task["completed"] else "◻"
        priority_color = {
            "high": (255, 0, 0),    # Red
            "medium": (255, 165, 0), # Orange
            "low": (0, 128, 0)      # Green
        }.get(task["priority"], (0, 0, 0))
        
        # Task number
        pdf.cell(10, 10, txt=str(i), border=1)
        
        # Task name
        pdf.cell(100, 10, txt=task["name"], border=1)
        
        # Priority with color (simulated with text)
        pdf.set_text_color(*priority_color)
        pdf.cell(30, 10, txt=task["priority"].capitalize(), border=1)
        pdf.set_text_color(0, 0, 0)  # Reset to black
        
        # Status
        if task["completed"]:
            pdf.set_text_color(0, 128, 0)  # Green
        else:
            pdf.set_text_color(200, 0, 0)  # Red
        pdf.cell(20, 10, txt=status, border=1)
        pdf.set_text_color(0, 0, 0)  # Reset to black
        
        # Created time
        pdf.cell(30, 10, txt=task["created"], border=1, ln=1)
    
    # Generate the PDF bytes
    return pdf.output()

def generate_image():
    # Create a simple image with tasks
    img = Image.new('RGB', (800, 600), color=(240, 240, 240))
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Header
    draw.text((20, 20), "Daily Task Manager", fill=(0, 0, 0), font=font)
    draw.text((20, 50), f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}", 
              fill=(100, 100, 100), font=font)
    
    y_position = 100
    for i, task in enumerate(st.session_state.tasks, 1):
        status = "✓" if task["completed"] else "◻"
        priority_color = {
            "high": (255, 0, 0),
            "medium": (255, 165, 0),
            "low": (0, 128, 0)
        }.get(task["priority"], (0, 0, 0))
        
        line = f"{i}. {status} {task['name']} ({task['priority']})"
        draw.text((20, y_position), line, fill=priority_color, font=font)
        y_position += 30
    
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    return img_byte_arr.getvalue()

# App layout
st.set_page_config(page_title="Daily Task Manager", layout="centered")
st.title("📝 Daily Task Manager")

# Task input form
with st.form("task_form", clear_on_submit=True):
    col1, col2 = st.columns([3, 1])
    with col1:
        task_input = st.text_input("Add a new task", placeholder="Enter your task here...")
    with col2:
        priority = st.selectbox("Priority", ["low", "medium", "high"], index=1)
    
    submitted = st.form_submit_button("Add Task")
    if submitted and task_input:
        add_task(task_input, priority)
        st.rerun()

# Task list
st.subheader("Your Tasks")
if not st.session_state.tasks:
    st.info("No tasks yet. Add some tasks above!")
else:
    for i, task in enumerate(st.session_state.tasks):
        cols = st.columns([1, 12, 1, 1])
        with cols[0]:  # Checkbox
            completed = st.checkbox(
                "", 
                value=task["completed"],
                key=f"complete_{i}",
                label_visibility="collapsed"
            )
            if completed != task["completed"]:
                toggle_task_completion(i)
        
        with cols[1]:  # Task text
            if task["completed"]:
                st.markdown(f"<s>{task['name']}</s>", unsafe_allow_html=True)
            else:
                st.markdown(task["name"])
        
        with cols[2]:  # Priority badge
            priority_color = {
                "high": "red",
                "medium": "orange",
                "low": "green"
            }.get(task["priority"], "gray")
            st.markdown(f"<span style='color: {priority_color}'>●</span>", unsafe_allow_html=True)
        
        with cols[3]:  # Delete button
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

# Export options
st.subheader("Export Options")
col1, col2 = st.columns(2)
with col1:
    if st.button("📄 Export as PDF"):
        if st.session_state.tasks:
            pdf_bytes = generate_pdf()
            st.download_button(
                label="⬇️ Download PDF",
                data=pdf_bytes,
                file_name=f"tasks_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime='application/pdf'
            )
        else:
            st.warning("No tasks to export!")

with col2:
    if st.button("🖼️ Export as Image"):
        if st.session_state.tasks:
            img_bytes = generate_image()
            st.download_button(
                label="⬇️ Download Image",
                data=img_bytes,
                file_name=f"tasks_{datetime.now().strftime('%Y%m%d')}.png",
                mime='image/png'
            )
        else:
            st.warning("No tasks to export!")

# Task management
st.subheader("Task Management")
if st.button("🧹 Remove Completed Tasks"):
    if any(task["completed"] for task in st.session_state.tasks):
        remove_completed_tasks()
    else:
        st.warning("No completed tasks to remove")

if st.button("🔥 Clear All Tasks"):
    if st.session_state.tasks:
        clear_all_tasks()
    else:
        st.warning("No tasks to clear")
