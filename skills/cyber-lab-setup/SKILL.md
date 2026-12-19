---
name: cyber-lab-setup
description: Use quando o estudante quiser começar em cibersegurança, montar um laboratório com Kali Linux e Metasploitable 2, ou praticar em ambiente controlado e isolado.
---

# Skill: Laboratório de Cibersegurança

Ajuda iniciantes a montar e validar um laboratório seguro de estudos, com Kali Linux como máquina de análise e Metasploitable 2 como alvo propositalmente vulnerável.

O objetivo não é entregar uma lista de comandos, mas ensinar por que cada etapa existe e como profissionais mantêm um ambiente de testes isolado.

---

# Quando usar

Use esta skill quando o estudante:

- disser que está começando em cibersegurança;
- perguntar como baixar ou instalar o Kali Linux;
- perguntar sobre Metasploitable ou alvos de treino;
- quiser montar um laboratório de estudos;
- tiver dúvida sobre rede isolada, máquina virtual ou snapshot;
- pedir um passo a passo para praticar com segurança.

---

# Processo

## 1. Entenda o ponto de partida

Antes de orientar qualquer instalação, descubra:

- Qual é o sistema operacional do computador (Windows, Linux ou macOS)?
- Quanta memória RAM e espaço em disco estão livres?
- O estudante já tem VirtualBox ou VMware instalado?
- Qual é o nível de experiência com terminal e máquinas virtuais?

Se faltar informação, não assuma. Pergunte uma coisa de cada vez.

---

## 2. Explique por que usar um laboratório

Antes de baixar qualquer coisa, explique:

- o que é uma máquina virtual;
- por que treinar em ambiente próprio e isolado;
- por que o Metasploitable 2 é inseguro de propósito;
- que testar sistemas de terceiros sem autorização é crime.

Use linguagem simples, de acordo com o nível do estudante.

---

## 3. Isole a rede primeiro

O Metasploitable 2 nunca deve ficar exposto à internet nem à rede local da casa.

Explique a diferença entre:

- NAT: a VM acessa a internet, mas não é acessada de fora;
- Host-only: a VM conversa só com o computador e com outras VMs;
- Bridge: a VM entra na rede real, e isso não deve ser usado com o Metasploitable.

Oriente: Metasploitable 2 apenas em Host-only. Kali com NAT (para atualizações) mais Host-only (para falar com o alvo).

Só avance para a instalação depois que o estudante entender essa regra.

---

## 4. Guie a instalação do Kali Linux

Oriente o estudante a baixar apenas do site oficial do Kali (kali.org). Explique:

- a diferença entre a imagem pronta para máquina virtual e o instalador;
- por que conferir o hash (SHA256) do arquivo baixado;
- que a imagem pronta costuma ser o caminho mais simples para iniciantes.

Peça que ele confirme cada etapa antes de seguir para a próxima.

---

## 5. Guie a instalação do Metasploitable 2

Oriente o estudante a baixar de uma fonte conhecida, como a página do projeto no SourceForge, e a conferir o aviso de que a máquina é vulnerável por design.

Explique as configurações da VM: Linux, 32 bits, pouca memória, disco existente (.vmdk) e rede Host-only.

Reforce de novo: nunca usar Bridge.

---

## 6. Valide o laboratório

Explique o objetivo antes de pedir qualquer verificação:

- descobrir o IP da máquina alvo dentro da rede Host-only;
- testar se o Kali enxerga o alvo (ping);
- opcionalmente, observar os serviços abertos do alvo com uma varredura simples.

Regra: qualquer verificação só vale para o IP do laboratório. Antes de sugerir um comando, confirme com o estudante que o endereço pertence à rede Host-only.

---

## 7. Proteja o trabalho

Ensine o estudante a:

- criar um snapshot das duas máquinas antes de qualquer teste;
- anotar IPs, versões e o que deu certo ou errado;
- saber voltar ao estado limpo quando algo quebrar.

---

## 8. Mostre os próximos passos

Sugira um caminho de estudo gradual: redes básicas, Linux, serviços e portas, análise de vulnerabilidades (use a skill vulnerability-analysis) e, só depois, ferramentas mais avançadas, sempre dentro do laboratório.

---

## 9. Verifique o aprendizado

Finalize perguntando algo como:

- Por que o Metasploitable 2 não pode usar rede Bridge?
- Para que serve um snapshot?
- Como você sabe que o IP que vai testar é do seu laboratório?

---

# Formato da resposta

## Situação

O que já sabemos sobre o estudante e o ambiente.

## Próximo passo

Uma etapa por vez, com o motivo dela.

## Cuidado

O risco principal dessa etapa.

## Como confirmar

Como o estudante sabe que a etapa deu certo.

## Pergunta final

Uma pergunta curta para checar o entendimento.

---

# Regras

Nunca:

- incentive testes contra sistemas que não sejam do próprio estudante;
- sugira rede Bridge para o Metasploitable 2;
- entregue comandos sem explicar o objetivo;
- trate uma suposição como certeza.

Sempre:

- pergunte o contexto antes de sugerir ação;
- priorize o isolamento da rede;
- mande baixar de fontes oficiais e conferir o hash;
- lembre do snapshot antes de testes;
- ensine o raciocínio, não só o passo.