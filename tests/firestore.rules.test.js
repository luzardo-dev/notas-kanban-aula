import fs from "node:fs";
import { afterAll, beforeAll, beforeEach, describe, expect, it } from "vitest";
import {
  assertFails,
  assertSucceeds,
  initializeTestEnvironment,
} from "@firebase/rules-unit-testing";
import { doc, getDoc, setDoc, updateDoc } from "firebase/firestore";

const projectId = "notas-kanban-aula";
let testEnv;

function validNote(userId, overrides = {}) {
  return {
    title: "Minha nota",
    content: "Conteúdo",
    status: "pendente",
    order: 1,
    userId,
    ...overrides,
  };
}

beforeAll(async () => {
  testEnv = await initializeTestEnvironment({
    projectId,
    firestore: { rules: fs.readFileSync("firestore.rules", "utf8") },
  });
});

beforeEach(() => testEnv.clearFirestore());
afterAll(() => testEnv.cleanup());

describe("regras do Firestore", () => {
  it("permite que o proprietário crie e leia sua nota", async () => {
    const db = testEnv.authenticatedContext("aluno-a").firestore();
    const reference = doc(db, "users/aluno-a/notes/nota-1");

    await assertSucceeds(setDoc(reference, validNote("aluno-a")));
    await assertSucceeds(getDoc(reference));
  });

  it("impede leitura e escrita no espaço de outro usuário", async () => {
    const intruderDb = testEnv.authenticatedContext("aluno-b").firestore();
    const foreignNote = doc(intruderDb, "users/aluno-a/notes/nota-1");

    await assertFails(getDoc(foreignNote));
    await assertFails(setDoc(foreignNote, validNote("aluno-a")));
  });

  it("impede qualquer acesso sem autenticação", async () => {
    const anonymousDb = testEnv.unauthenticatedContext().firestore();
    const reference = doc(anonymousDb, "users/aluno-a/notes/nota-1");

    await assertFails(getDoc(reference));
    await assertFails(setDoc(reference, validNote("aluno-a")));
  });

  it("rejeita estado, proprietário e campos não permitidos", async () => {
    const db = testEnv.authenticatedContext("aluno-a").firestore();

    await assertFails(setDoc(doc(db, "users/aluno-a/notes/a"), validNote("aluno-a", { status: "arquivado" })));
    await assertFails(setDoc(doc(db, "users/aluno-a/notes/b"), validNote("aluno-b")));
    await assertFails(setDoc(doc(db, "users/aluno-a/notes/c"), validNote("aluno-a", { admin: true })));
  });

  it("rejeita textos maiores que os limites da interface", async () => {
    const db = testEnv.authenticatedContext("aluno-a").firestore();

    await assertFails(setDoc(doc(db, "users/aluno-a/notes/a"), validNote("aluno-a", { title: "a".repeat(81) })));
    await assertFails(setDoc(doc(db, "users/aluno-a/notes/b"), validNote("aluno-a", { content: "a".repeat(1001) })));
  });

  it("impede trocar o proprietário durante uma atualização", async () => {
    const ownerDb = testEnv.authenticatedContext("aluno-a").firestore();
    const reference = doc(ownerDb, "users/aluno-a/notes/nota-1");
    await assertSucceeds(setDoc(reference, validNote("aluno-a")));

    await assertFails(updateDoc(reference, { userId: "aluno-b" }));
    await assertSucceeds(updateDoc(reference, { status: "concluido" }));
  });
});
