const API = "http://127.0.0.1:8000";

async function submitForm() {
  const fname = document.getElementById("fname").value.trim();
  const lname = document.getElementById("lname").value.trim();
  const email = document.getElementById("email").value.trim();

  if (!fname || !lname || !email) {
    showMessage("Please fill in all fields.", "error");
    return;
  }

  try {
    const response = await fetch(`${API}/users`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ fname, lname, email }),
    });

    const result = await response.json();

    if (!response.ok) {
      showMessage(result.detail || "Something went wrong.", "error");
      return;
    }

    showMessage(`Submitted! Welcome, ${result.name}. Your ID is ${result.id}.`, "success");
    document.getElementById("contact-form").reset();

  } catch (err) {
    showMessage("Could not reach the server. Is it running?", "error");
  }
}


async function loadUsers() {
  try {
    const response = await fetch(`${API}/users`);
    const result = await response.json();

    const container = document.getElementById("users-list");
    if (!container) return;

    if (result.users.length === 0) {
      container.innerHTML = "<p>No contacts yet.</p>";
      return;
    }

    container.innerHTML = result.users
      .map(
        (u) => `
        <div class="user-card">
          <span>${u.fname} ${u.lname} — ${u.email}</span>
          <button onclick="deleteUser(${u.id})">Delete</button>
        </div>`
      )
      .join("");

  } catch (err) {
    console.error("Failed to load users:", err);
  }
}


async function deleteUser(id) {
  if (!confirm("Delete this contact?")) return;

  try {
    const response = await fetch(`${API}/users/${id}`, { method: "DELETE" });
    const result = await response.json();

    if (!response.ok) {
      showMessage(result.detail || "Could not delete.", "error");
      return;
    }

    showMessage(`Contact ${id} deleted.`, "success");
    loadUsers();

  } catch (err) {
    showMessage("Could not reach the server.", "error");
  }
}


function showMessage(text, type) {
  const msg = document.getElementById("message");
  if (!msg) return;
  msg.textContent = text;
  msg.className = type;
  setTimeout(() => (msg.textContent = ""), 4000);
}


window.addEventListener("DOMContentLoaded", loadUsers);