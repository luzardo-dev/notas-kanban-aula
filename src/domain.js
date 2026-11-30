export const NOTE_STATUSES = ["pendente", "desenvolvimento", "concluido"];

export const STATUS_LABELS = Object.freeze({
  pendente: "Pendente",
  desenvolvimento: "Desenvolvimento",
  concluido: "Concluído",
});

export function validateNoteInput({ title = "", content = "" }) {
  const cleanTitle = title.trim();
  const cleanContent = content.trim();

  if (!cleanTitle) {
    return { valid: false, message: "Informe um título para a nota." };
  }
  if (cleanTitle.length > 80) {
    return { valid: false, message: "O título deve ter no máximo 80 caracteres." };
  }
  if (cleanContent.length > 1000) {
    return { valid: false, message: "O conteúdo deve ter no máximo 1000 caracteres." };
  }
  return { valid: true, message: "" };
}

export function makeNewNote({ title, content }, userId, order = Date.now()) {
  return {
    title: title.trim(),
    content: content.trim(),
    status: "pendente",
    order,
    userId,
  };
}

export function groupNotesByStatus(notes) {
  const groups = Object.fromEntries(NOTE_STATUSES.map((status) => [status, []]));

  for (const note of notes) {
    if (NOTE_STATUSES.includes(note.status)) {
      groups[note.status].push(note);
    }
  }
  return groups;
}

export function getAdjacentStatus(currentStatus, direction) {
  const index = NOTE_STATUSES.indexOf(currentStatus);
  const nextIndex = index + direction;

  if (index < 0 || nextIndex < 0 || nextIndex >= NOTE_STATUSES.length) {
    return null;
  }
  return NOTE_STATUSES[nextIndex];
}
