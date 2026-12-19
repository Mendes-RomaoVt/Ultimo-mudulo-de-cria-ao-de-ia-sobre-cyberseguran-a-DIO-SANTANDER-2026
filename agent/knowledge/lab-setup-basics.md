# Fundamentos de Laboratório de Cibersegurança


## Laboratório

Um laboratório é um ambiente próprio e isolado onde se pratica segurança sem afetar sistemas reais.


## Máquina virtual

Uma máquina virtual (VM) é um computador simulado dentro do seu computador. Quem cria e gerencia as VMs é o virtualizador, como o VirtualBox ou o VMware.


## Kali Linux

Distribuição Linux voltada para estudo e testes de segurança. É a máquina de análise do laboratório.

- Site oficial: kali.org
- Imagens prontas para VM costumam usar o usuário kali e a senha kali (confira na página de download).
- Confira sempre o hash SHA256 do arquivo baixado.


## Metasploitable 2

Máquina virtual Linux criada de propósito com falhas, para treino. Ela é insegura por design.

- Nunca conecte à internet.
- Nunca use rede Bridge.
- Usuário e senha padrão: msfadmin / msfadmin.
- Roda sistema de 32 bits antigo, então configure a VM de acordo.


## Tipos de rede em VM

- NAT: a VM acessa a internet, mas ninguém de fora acessa a VM.
- Host-only: a VM só conversa com o seu computador e com outras VMs.
- Bridge: a VM entra na rede real. Não usar com o Metasploitable.

Configuração recomendada:

- Kali: um adaptador NAT e um Host-only.
- Metasploitable 2: apenas Host-only.


## Snapshot

Foto do estado da VM em determinado momento. Permite voltar atrás se algo quebrar.

Crie um snapshot limpo antes de qualquer teste.


## Faixa de rede típica do VirtualBox

A rede Host-only costuma usar a faixa 192.168.56.0/24. Confirme no seu computador, porque pode variar.

Teste só IPs dessa faixa.


## Erros comuns

- Virtualização desativada na BIOS (VT-x ou AMD-V).
- Escolher sistema de 64 bits para o Metasploitable.
- Colocar o Metasploitable em Bridge.
- Esquecer o snapshot.
- Baixar o Kali de site não oficial.
- Não anotar os IPs.

