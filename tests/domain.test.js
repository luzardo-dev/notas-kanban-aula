import { describe, expect, it } from "vitest";

import {
  NOTE_STATUSES,
  getAdjacentStatus,
  groupNotesByStatus,
  makeNewNote,
  validateNoteInput,
} from "../src/domain.js";

describe("regras das notas", () => {
  it("mantém os três estados do quadro na ordem didática", () => {
    expect(NOTE_STATUSES).toEqual(["pendente", "desenvolvimento", "concluido"]);
  });

  it("exige um título não vazio", () => {
    expect(validateNoteInput({ title: "   ", content: "texto" })).toEqual({
      valid: false,
      message: "Informe um título para a nota.",
    });
  });

  it("limita título e conteúdo", () => {
    expect(validateNoteInput({ title: "a".repeat(81), content: "ok" }).valid).toBe(false);
    expect(validateNoteInput({ title: "ok", content: "a".repeat(1001) }).valid).toBe(false);
  });

  it("normaliza uma nova nota privada do usuário", () => {
    const note = makeNewNote({ title: "  Revisar aula  ", content: "  Firebase  " }, "uid-123", 42);

    expect(note).toEqual({
      title: "Revisar aula",
      content: "Firebase",
      status: "pendente",
      order: 42,
      userId: "uid-123",
    });
  });

  it("agrupa sem perder colunas vazias", () => {
    const grouped = groupNotesByStatus([
      { id: "1", status: "concluido" },
      { id: "2", status: "pendente" },
    ]);

    expect(grouped.pendente).toHaveLength(1);
    expect(grouped.desenvolvimento).toEqual([]);
    expect(grouped.concluido).toHaveLength(1);
  });

  it("ignora estados desconhecidos ao agrupar", () => {
    const grouped = groupNotesByStatus([{ id: "1", status: "invalido" }]);
    expect(Object.values(grouped).flat()).toEqual([]);
  });

  it("calcula o estado anterior e o próximo", () => {
    expect(getAdjacentStatus("desenvolvimento", -1)).toBe("pendente");
    expect(getAdjacentStatus("desenvolvimento", 1)).toBe("concluido");
  });

  it("não ultrapassa as extremidades do quadro", () => {
    expect(getAdjacentStatus("pendente", -1)).toBeNull();
    expect(getAdjacentStatus("concluido", 1)).toBeNull();
  });
});
