# Roteiro da apresentação — Notas Kanban com Firebase

Duração sugerida: 35 a 50 minutos, com demonstração.

## Slide 1 — Firebase do zero ao deploy

Apresente a proposta: uma aplicação pequena o suficiente para compreender e completa o suficiente para ensinar um ciclo real de desenvolvimento.

## Slide 2 — O produto que vamos construir

Mostre o quadro pronto. Aponte autenticação, formulário, colunas, cartões e ações. Evite explicar o código ainda; primeiro mostre valor.

## Slide 3 — Por que um bloco de notas Kanban?

Compare uma lista comum com um fluxo visual. Pergunte aos alunos onde eles colocariam uma tarefa que acabou de começar.

## Slide 4 — Objetivos de aprendizagem

Explique que o curso cobre front-end, serviço de nuvem, segurança, testes e publicação. Reforce que deploy não é uma etapa separada da qualidade.

## Slide 5 — Arquitetura da solução

Destaque três camadas: navegador, serviços Firebase e produção. Frase principal: esconder um botão não protege um dado.

## Slide 6 — Fluxo do usuário

Percorra a experiência sem termos técnicos. Ao final, ressalte que recarregar não pode apagar o trabalho.

## Slide 7 — Organização do projeto

Mostre por que domínio, UI e conexão Firebase estão separados. Relacione essa separação à facilidade de testar.

## Slide 8 — Criar o projeto no Firebase

Demonstre o Console ou use capturas. O identificador é globalmente único. Analytics não é obrigatório nesta aula.

## Slide 9 — Configuração e variáveis

Explique a função de `.env.local`. Diferencie configuração web de credenciais administrativas. Nunca use uma conta de serviço no navegador.

## Slide 10 — Autenticação

Associe cada função a uma ação visível da interface. Mostre que `onAuthStateChanged` controla a troca de telas.

## Slide 11 — Modelo de dados

Leia o caminho da esquerda para a direita. Mostre dois usuários diferentes e explique que cada UID leva a uma subcoleção diferente.

## Slide 12 — CRUD

Peça aos alunos para relacionar cada verbo à ação da aplicação. Lembre que `onSnapshot` desempenha o papel de leitura contínua.

## Slide 13 — Tempo real

Demonstre duas janelas com a mesma conta. Crie ou mova uma nota e observe a atualização automática.

## Slide 14 — Colunas

Explique a diferença entre rótulo exibido e valor salvo. Mostre que a função de agrupamento preserva até colunas vazias.

## Slide 15 — Drag-and-drop

Percorra os eventos na ordem. Reforce que o movimento só fica definitivo depois do `updateDoc`.

## Slide 16 — Acessibilidade

Tente mover uma nota sem o mouse. A alternativa por setas também ajuda usuários de celular e pessoas com dificuldades motoras.

## Slide 17 — Regras

Este é o slide principal de segurança. Explique que `ownsUserSpace(userId)` exige autenticação e igualdade entre o UID da sessão e o UID do caminho. Em atualização e exclusão, `resource.data.userId == userId` também confere o proprietário já gravado, enquanto `validNote` valida os novos dados.

## Slide 18 — Testes das regras

Apresente as três identidades de teste: proprietário, intruso e visitante. Um teste de sucesso não substitui testes de negação.

## Slide 19 — TDD

Mostre que funções puras produzem testes rápidos. Descreva RED, GREEN e REFACTOR com um exemplo de validação de título.

## Slide 20 — Emuladores

Explique que o aluno pode criar usuários e documentos sem afetar produção. Mostre a Emulator UI.

## Slide 21 — Build e deploy

Execute ou apresente os quatro comandos. Antes do deploy, confirme explicitamente o identificador do projeto.

## Slide 22 — Checklist

Faça uma demonstração curta, orientada pelo resultado. Inclua pelo menos uma evidência de segurança e uma evidência de persistência.

## Slide 23 — Desafios

Peça que cada dupla escolha uma evolução. Antes do código, devem definir campo, regra e teste.

## Slide 24 — Encerramento

Retome o ciclo completo. Convide os alunos a replicar sem copiar mecanicamente e a explicar cada decisão tomada.
