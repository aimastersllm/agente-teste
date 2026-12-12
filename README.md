# agente-teste

Repositório de testes do agente OpenHands da plataforma aimastersllm.

## Fluxo

1. Uma issue descreve a tarefa.
2. O agente (OpenHands com o Qwen3-Coder no Kaggle) cria um branch, implementa, roda os testes e abre um pull request.
3. O workflow [revisao-pr.yml](.github/workflows/revisao-pr.yml) revisa o PR e comenta nele. Se o Kaggle estiver desligado, ligue-o e adicione o rótulo `review-this` ao PR.
4. Um humano lê a revisão e faz o merge.

A `main` é protegida: só recebe mudanças por pull request, e não aceita push forçado nem ser apagada.
