const taskForm = document.getElementById("task-form");
const titleInput = document.getElementById("title");
const descriptionInput = document.getElementById("description");
const taskList = document.getElementById("task-list");
const messageBox = document.getElementById("message");

const API_BASE = "/tasks";

function setMessage(text, type = "success") {
    messageBox.textContent = text;
    messageBox.className = `message ${type}`;

    if (!text) {
        messageBox.className = "message";
    }
}

function resetForm() {
    taskForm.reset();
}

function escapeHtml(unsafeText) {
    return unsafeText
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}

function renderTasks(tasks) {
    if (!tasks.length) {
        taskList.innerHTML = '<li class="task-item">No tasks yet. Add your first one.</li>';
        return;
    }

    taskList.innerHTML = tasks
        .map(
            (task) => `
            <li class="task-item">
                <div class="task-top">
                    <div>
                        <div class="task-title ${task.status === "completed" ? "done" : ""}">${escapeHtml(task.title)}</div>
                        <small>Task ID: ${task.id}</small>
                    </div>
                    <span class="status-badge ${task.status}">${task.status}</span>
                </div>
                <p class="task-desc">${escapeHtml(task.description || "No description")}</p>
                <div class="task-actions">
                    ${task.status === "pending" ? `<button type="button" data-action="complete" data-id="${task.id}">Mark Completed</button>` : ""}
                    <button type="button" class="danger" data-action="delete" data-id="${task.id}">Delete</button>
                </div>
            </li>
        `
        )
        .join("");
}

async function apiRequest(path, options = {}) {
    const response = await fetch(path, {
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {}),
        },
        ...options,
    });

    let data = null;
    const contentType = response.headers.get("content-type") || "";
    if (contentType.includes("application/json")) {
        data = await response.json();
    }

    if (!response.ok) {
        const message = data?.error || `Request failed with status ${response.status}`;
        throw new Error(message);
    }

    return data;
}

async function loadTasks() {
    try {
        const tasks = await apiRequest(API_BASE, { method: "GET" });
        renderTasks(tasks);
    } catch (error) {
        setMessage(error.message, "error");
    }
}

async function createTask(payload) {
    return apiRequest(API_BASE, {
        method: "POST",
        body: JSON.stringify(payload),
    });
}

async function updateTask(taskId, payload) {
    return apiRequest(`${API_BASE}/${taskId}`, {
        method: "PUT",
        body: JSON.stringify(payload),
    });
}

async function deleteTask(taskId) {
    return apiRequest(`${API_BASE}/${taskId}`, { method: "DELETE" });
}

taskForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const title = titleInput.value.trim();
    const description = descriptionInput.value.trim();

    if (!title) {
        setMessage("Title is required", "error");
        return;
    }

    try {
        await createTask({ title, description, status: "pending" });
        setMessage("Task created successfully", "success");

        resetForm();
        await loadTasks();
    } catch (error) {
        setMessage(error.message, "error");
    }
});

taskList.addEventListener("click", async (event) => {
    const action = event.target.dataset.action;
    const taskId = event.target.dataset.id;

    if (!action || !taskId) {
        return;
    }

    try {
        if (action === "delete") {
            await deleteTask(taskId);
            setMessage("Task deleted successfully", "success");
            await loadTasks();
        }

        if (action === "complete") {
            await updateTask(taskId, { status: "completed" });
            setMessage("Task marked as completed", "success");
            await loadTasks();
        }
    } catch (error) {
        setMessage(error.message, "error");
    }
});

loadTasks();
setInterval(loadTasks, 5000);
