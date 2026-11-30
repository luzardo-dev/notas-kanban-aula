import "./styles.css";

import {
  createUserWithEmailAndPassword,
  onAuthStateChanged,
  sendPasswordResetEmail,
  signInWithEmailAndPassword,
  signOut,
} from "firebase/auth";
import {
  addDoc,
  collection,
  deleteDoc,
  doc,
  onSnapshot,
  orderBy,
  query,
  serverTimestamp,
  updateDoc,
} from "firebase/firestore";

import { auth, db } from "./firebase.js";
import { groupNotesByStatus, makeNewNote, STATUS_LABELS, validateNoteInput } from "./domain.js";
import { createNoteCard } from "./ui.js";

const elements = {
  authView: document.querySelector("#auth-view"),
  appView: document.querySelector("#app-view"),
  authForm: document.querySelector("#auth-form"),
  authTitle: document.querySelector("#auth-title"),
  authDescription: document.querySelector("#auth-description"),
  authSubmit: document.querySelector("#auth-submit"),
  authToggle: document.querySelector("#auth-toggle"),
  authFeedback: document.querySelector("#auth-feedback"),
  resetPassword: document.querySelector("#reset-password"),
  email: document.querySelector("#email"),
  password: document.querySelector("#password"),
  userEmail: document.querySelector("#user-email"),
  logout: document.querySelector("#logout"),
  noteForm: document.querySelector("#note-form"),
  noteTitle: document.querySelector("#note-title"),
  noteContent: document.querySelector("#note-content"),
  saveNote: document.querySelector("#save-note"),
  cancelEdit: document.querySelector("#cancel-edit"),
  noteFeedback: document.querySelector("#note-feedback"),
  boardFeedback: document.querySelector("#board-feedback"),
  board: document.querySelector("#kanban-board"),
  themeToggle: document.querySelector("#theme-toggle"),
};

let authMode = "login";
let currentUser = null;
let notes = [];
let editingId = null;
let unsubscribeNotes = null;

function setFeedback(element, message, type = "") {
  element.textContent = message;
  element.dataset.type = type;
}

function readableAuthError(error) {
  const messages = {
    "auth/email-already-in-use": "Este e-mail já está cadastrado.",
    "auth/invalid-credential": "E-mail ou senha inválidos.",
    "auth/invalid-email": "Informe um e-mail válido.",
    "auth/missing-password": "Informe a senha.",
    "auth/weak-password": "A senha precisa ter pelo menos 6 caracteres.",
    "auth/too-many-requests": "Muitas tentativas. Aguarde um pouco e tente novamente.",
  };
  return messages[error.code] || "Não foi possível concluir. Tente novamente.";
}

function updateAuthMode() {
  const registering = authMode === "register";
  elements.authTitle.textContent = registering ? "Criar conta" : "Entrar";
  elements.authDescription.textContent = registering
    ? "Cadastre um e-mail e uma senha com pelo menos 6 caracteres."
    : "Use sua conta para acessar suas próprias notas.";
  elements.authSubmit.textContent = registering ? "Criar conta" : "Entrar";
  elements.authToggle.textContent = registering ? "Já tenho uma conta" : "Ainda não tenho conta";
  elements.password.autocomplete = registering ? "new-password" : "current-password";
  elements.resetPassword.hidden = registering;
  setFeedback(elements.authFeedback, "");
}

function resetNoteForm() {
  editingId = null;
  elements.noteForm.reset();
  elements.saveNote.textContent = "Adicionar nota";
  elements.cancelEdit.hidden = true;
  setFeedback(elements.noteFeedback, "");
}

async function moveNote(note, status) {
  if (!currentUser || note.status === status) return;
  try {
    await updateDoc(doc(db, "users", currentUser.uid, "notes", note.id), {
      status,
      order: Date.now(),
      updatedAt: serverTimestamp(),
    });
    setFeedback(elements.noteFeedback, "");
    elements.boardFeedback.textContent = `${note.title} movida para ${STATUS_LABELS[status]}.`;
  } catch {
    setFeedback(elements.noteFeedback, "Não foi possível mover a nota. Verifique a conexão e tente novamente.", "error");
    elements.boardFeedback.textContent = `Falha ao mover ${note.title}.`;
  }
}

function editNote(note) {
  editingId = note.id;
  elements.noteTitle.value = note.title;
  elements.noteContent.value = note.content;
  elements.saveNote.textContent = "Salvar alterações";
  elements.cancelEdit.hidden = false;
  elements.noteTitle.focus();
  setFeedback(elements.noteFeedback, `Editando: ${note.title}`);
}

async function deleteNote(note) {
  if (!currentUser || !window.confirm(`Excluir a nota “${note.title}”?`)) return;
  try {
    await deleteDoc(doc(db, "users", currentUser.uid, "notes", note.id));
    if (editingId === note.id) resetNoteForm();
    setFeedback(elements.noteFeedback, "");
    elements.boardFeedback.textContent = `${note.title} foi excluída.`;
  } catch {
    setFeedback(elements.noteFeedback, "Não foi possível excluir a nota. Verifique a conexão e tente novamente.", "error");
    elements.boardFeedback.textContent = `Falha ao excluir ${note.title}.`;
  }
}

function renderBoard() {
  const grouped = groupNotesByStatus(notes);

  for (const [status, statusNotes] of Object.entries(grouped)) {
    const list = document.querySelector(`[data-list="${status}"]`);
    const counter = document.querySelector(`[data-counter="${status}"]`);
    list.replaceChildren();
    counter.textContent = String(statusNotes.length);

    if (!statusNotes.length) {
      const empty = document.createElement("p");
      empty.className = "empty-column";
      empty.textContent = "Arraste uma nota para cá.";
      list.append(empty);
      continue;
    }

    for (const note of statusNotes) {
      list.append(
        createNoteCard(note, {
          onEdit: editNote,
          onDelete: deleteNote,
          onMove: moveNote,
          onDragStart(event, draggedNote) {
            event.dataTransfer.effectAllowed = "move";
            event.dataTransfer.setData("text/plain", draggedNote.id);
          },
        }),
      );
    }
  }
}

function subscribeToNotes(user) {
  unsubscribeNotes?.();
  const notesQuery = query(collection(db, "users", user.uid, "notes"), orderBy("order", "asc"));
  unsubscribeNotes = onSnapshot(
    notesQuery,
    (snapshot) => {
      notes = snapshot.docs.map((noteDocument) => ({ id: noteDocument.id, ...noteDocument.data() }));
      renderBoard();
    },
    () => setFeedback(elements.noteFeedback, "Não foi possível carregar as notas.", "error"),
  );
}

for (const column of document.querySelectorAll(".kanban-column")) {
  column.addEventListener("dragover", (event) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = "move";
    column.classList.add("is-drag-over");
  });
  column.addEventListener("dragleave", () => column.classList.remove("is-drag-over"));
  column.addEventListener("drop", async (event) => {
    event.preventDefault();
    column.classList.remove("is-drag-over");
    const note = notes.find(({ id }) => id === event.dataTransfer.getData("text/plain"));
    if (note) await moveNote(note, column.dataset.status);
  });
}

elements.authForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  setFeedback(elements.authFeedback, "Aguarde…");
  elements.authSubmit.disabled = true;
  try {
    const action = authMode === "register" ? createUserWithEmailAndPassword : signInWithEmailAndPassword;
    await action(auth, elements.email.value.trim(), elements.password.value);
    elements.authForm.reset();
  } catch (error) {
    setFeedback(elements.authFeedback, readableAuthError(error), "error");
  } finally {
    elements.authSubmit.disabled = false;
  }
});

elements.authToggle.addEventListener("click", () => {
  authMode = authMode === "login" ? "register" : "login";
  updateAuthMode();
});

elements.resetPassword.addEventListener("click", async () => {
  const email = elements.email.value.trim();
  if (!email) {
    setFeedback(elements.authFeedback, "Informe seu e-mail antes de solicitar a recuperação.", "error");
    elements.email.focus();
    return;
  }
  try {
    await sendPasswordResetEmail(auth, email);
    setFeedback(elements.authFeedback, "Enviamos as instruções de recuperação para o seu e-mail.", "success");
  } catch (error) {
    setFeedback(elements.authFeedback, readableAuthError(error), "error");
  }
});

elements.logout.addEventListener("click", async () => {
  elements.logout.disabled = true;
  try {
    await signOut(auth);
  } catch {
    setFeedback(elements.noteFeedback, "Não foi possível sair. Verifique a conexão e tente novamente.", "error");
  } finally {
    elements.logout.disabled = false;
  }
});
elements.cancelEdit.addEventListener("click", resetNoteForm);

elements.noteForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!currentUser) return;

  const input = { title: elements.noteTitle.value, content: elements.noteContent.value };
  const validation = validateNoteInput(input);
  if (!validation.valid) {
    setFeedback(elements.noteFeedback, validation.message, "error");
    return;
  }

  elements.saveNote.disabled = true;
  try {
    if (editingId) {
      await updateDoc(doc(db, "users", currentUser.uid, "notes", editingId), {
        title: input.title.trim(),
        content: input.content.trim(),
        updatedAt: serverTimestamp(),
      });
      elements.boardFeedback.textContent = "Nota atualizada.";
    } else {
      await addDoc(collection(db, "users", currentUser.uid, "notes"), {
        ...makeNewNote(input, currentUser.uid),
        createdAt: serverTimestamp(),
        updatedAt: serverTimestamp(),
      });
      elements.boardFeedback.textContent = "Nota adicionada à coluna Pendente.";
    }
    resetNoteForm();
    elements.noteTitle.focus();
  } catch {
    setFeedback(elements.noteFeedback, "Não foi possível salvar a nota.", "error");
  } finally {
    elements.saveNote.disabled = false;
  }
});

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  elements.themeToggle.textContent = theme === "dark" ? "☀️ Tema" : "🌙 Tema";
  elements.themeToggle.setAttribute("aria-label", `Ativar tema ${theme === "dark" ? "claro" : "escuro"}`);
}

const savedTheme = localStorage.getItem("notas-kanban-theme");
applyTheme(savedTheme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
elements.themeToggle.addEventListener("click", () => {
  const theme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem("notas-kanban-theme", theme);
  applyTheme(theme);
});

onAuthStateChanged(auth, (user) => {
  currentUser = user;
  elements.authView.hidden = Boolean(user);
  elements.appView.hidden = !user;

  if (user) {
    setFeedback(elements.authFeedback, "");
    elements.userEmail.textContent = user.email;
    subscribeToNotes(user);
  } else {
    unsubscribeNotes?.();
    unsubscribeNotes = null;
    notes = [];
    renderBoard();
    resetNoteForm();
    authMode = "login";
    elements.authForm.reset();
    updateAuthMode();
  }
});
