/** @vitest-environment jsdom */
import { describe, expect, it, vi } from "vitest";

import { createNoteCard } from "../src/ui.js";

describe("cartão acessível da nota", () => {
  it("oferece edição, exclusão, arraste e movimento por botões", () => {
    const handlers = {
      onEdit: vi.fn(),
      onDelete: vi.fn(),
      onMove: vi.fn(),
      onDragStart: vi.fn(),
    };
    const card = createNoteCard(
      { id: "n1", title: "Estudar", content: "Firestore", status: "desenvolvimento" },
      handlers,
    );

    expect(card.draggable).toBe(true);
    expect(card.querySelector("h3").textContent).toBe("Estudar");
    expect(card.querySelector('[data-action="left"]').disabled).toBe(false);
    expect(card.querySelector('[data-action="right"]').disabled).toBe(false);
    expect(card.querySelector('[data-action="edit"]')).not.toBeNull();
    expect(card.querySelector('[data-action="delete"]')).not.toBeNull();
  });

  it("desabilita movimentos impossíveis nas bordas", () => {
    const card = createNoteCard(
      { id: "n1", title: "Nova", content: "", status: "pendente" },
      {},
    );

    expect(card.querySelector('[data-action="left"]').disabled).toBe(true);
    expect(card.querySelector('[data-action="right"]').disabled).toBe(false);
  });
});
