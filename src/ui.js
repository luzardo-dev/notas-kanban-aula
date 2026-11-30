import { getAdjacentStatus, STATUS_LABELS } from "./domain.js";

function actionButton(label, action, className = "button button--ghost") {
  const button = document.createElement("button");
  button.type = "button";
  button.className = className;
  button.dataset.action = action;
  button.textContent = label;
  return button;
}

export function createNoteCard(note, handlers = {}) {
  const card = document.createElement("article");
  card.className = "note-card";
  card.draggable = true;
  card.dataset.noteId = note.id;
  card.dataset.status = note.status;
  card.tabIndex = 0;
  card.setAttribute("aria-label", `${note.title}. Coluna ${STATUS_LABELS[note.status]}.`);

  const title = document.createElement("h3");
  title.textContent = note.title;
  card.append(title);

  if (note.content) {
    const content = document.createElement("p");
    content.textContent = note.content;
    card.append(content);
  }

  const moveActions = document.createElement("div");
  moveActions.className = "note-card__move";
  moveActions.setAttribute("aria-label", "Mover nota");

  const leftStatus = getAdjacentStatus(note.status, -1);
  const left = actionButton("←", "left", "button button--icon");
  left.title = leftStatus ? `Mover para ${STATUS_LABELS[leftStatus]}` : "Não é possível mover para a esquerda";
  left.setAttribute("aria-label", left.title);
  left.disabled = !leftStatus;
  left.addEventListener("click", () => leftStatus && handlers.onMove?.(note, leftStatus));

  const rightStatus = getAdjacentStatus(note.status, 1);
  const right = actionButton("→", "right", "button button--icon");
  right.title = rightStatus ? `Mover para ${STATUS_LABELS[rightStatus]}` : "Não é possível mover para a direita";
  right.setAttribute("aria-label", right.title);
  right.disabled = !rightStatus;
  right.addEventListener("click", () => rightStatus && handlers.onMove?.(note, rightStatus));

  moveActions.append(left, right);

  const cardActions = document.createElement("div");
  cardActions.className = "note-card__actions";
  const edit = actionButton("Editar", "edit");
  edit.addEventListener("click", () => handlers.onEdit?.(note));
  const remove = actionButton("Excluir", "delete", "button button--danger-ghost");
  remove.addEventListener("click", () => handlers.onDelete?.(note));
  cardActions.append(edit, remove);

  card.append(moveActions, cardActions);
  card.addEventListener("dragstart", (event) => handlers.onDragStart?.(event, note));
  return card;
}
